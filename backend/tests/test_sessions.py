import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, update
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.core.ratelimit import limiter
from app.db.base import Base
from app.db.session import get_session
from app.main import app
from app.modules.auth.registration import Account, bootstrap
from app.modules.auth.router import COOKIE
from app.modules.foundation.models import HospitalMembership, User

ROOT = "/api/v1/auth/"
HEADERS = {"X-Wards-Request": "1"}


class SessionTests(unittest.TestCase):
    def setUp(self):
        limiter.reset()
        engine = create_engine("sqlite://", poolclass=StaticPool,
                               connect_args={"check_same_thread": False})
        self.addCleanup(engine.dispose)
        Base.metadata.create_all(engine)
        self.db = Session(engine)
        self.addCleanup(self.db.close)
        app.dependency_overrides[get_session] = lambda: self.db
        self.addCleanup(app.dependency_overrides.pop, get_session)
        self.client = TestClient(app, headers=HEADERS)
        self.addCleanup(self.client.close)
        self.credentials = dict(email="Demo@example.org", password="fictional staff password")
        bootstrap(self.db, Account(name="Demo", **self.credentials))
        self.clock = patch("app.modules.auth.sessions.now").start()
        self.addCleanup(patch.stopall)
        self.start = datetime(2026, 12, 25, tzinfo=timezone.utc)
        self.clock.return_value = self.start

    def login(self):
        result = self.client.post(ROOT + "login", json=self.credentials)
        self.assertEqual(result.status_code, 200)
        return result

    def test_cookie_and_logout_replay(self):
        result = self.login()
        cookie = result.headers["set-cookie"].lower()
        for field in ("httponly", "samesite=strict", "path=/api"):
            self.assertIn(field, cookie)
        for field in ("expires=", "max-age="):
            self.assertNotIn(field, cookie)
        token = self.client.cookies[COOKIE]
        self.assertTrue(result.json()["memberships"][0]["is_admin"])
        self.assertEqual(self.client.post(ROOT + "logout").status_code, 204)
        self.assertNotIn(COOKIE, self.client.cookies)
        self.client.cookies.set(COOKIE, token)
        self.assertEqual(self.client.get(ROOT + "me").status_code, 401)

    def test_independent_devices(self):
        self.login()
        with TestClient(app, headers=HEADERS) as other:
            self.assertEqual(other.post(ROOT + "login", json=self.credentials).status_code, 200)
            self.client.post(ROOT + "logout")
            self.assertEqual(other.get(ROOT + "me").status_code, 200)

    def test_idle_boundary_and_refresh(self):
        self.login()
        for minute, expected in [(14, 200), (28, 200), (43, 401)]:
            self.clock.return_value = self.start + timedelta(minutes=minute)
            self.assertEqual(self.client.get(ROOT + "me").status_code, expected)

    def test_absolute_expiry(self):
        self.login()
        for minute in range(10, 720, 10):
            self.clock.return_value = self.start + timedelta(minutes=minute)
            self.assertEqual(self.client.get(ROOT + "me").status_code, 200)
        self.clock.return_value = self.start + timedelta(hours=12)
        self.assertEqual(self.client.get(ROOT + "me").status_code, 401)

    def test_membership_and_account_rechecked(self):
        self.login()
        for status in ("pending", "suspended"):
            with self.db.begin():
                self.db.execute(update(HospitalMembership).values(status=status))
            self.assertEqual(self.client.get(ROOT + "me").json()["memberships"], [])
        with self.db.begin():
            self.db.execute(update(User).values(is_active=False))
        self.assertEqual(self.client.get(ROOT + "me").status_code, 401)
        self.assertEqual(self.client.post(ROOT + "login", json=self.credentials).status_code, 401)

    def test_credentials_and_csrf(self):
        self.assertEqual(self.client.get(ROOT + "me").status_code, 401)
        bad = self.credentials | {"password": "wrong"}
        self.assertEqual(self.client.post(ROOT + "login", json=bad).status_code, 401)
        self.login()
        for headers in ({"Origin": "https://other.example"}, {"X-Wards-Request": ""}):
            self.assertEqual(self.client.post(ROOT + "logout", headers=headers).status_code, 403)
        self.assertEqual(self.client.get(ROOT + "me").status_code, 200)
