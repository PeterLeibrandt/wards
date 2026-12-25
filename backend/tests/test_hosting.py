import unittest
from unittest.mock import patch

from argon2.exceptions import VerifyMismatchError
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool
from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

from app.core.config import Settings
from app.core.ratelimit import RateLimiter, TooManyAttempts, limiter
from app.db.base import Base
from app.db.session import get_session
from app.main import app
from app.modules.auth import bootstrap as cli
from app.modules.auth.registration import Account, bootstrap
from app.modules.foundation.models import User

ROOT = "/api/v1/auth/"
HEADERS = {"X-Wards-Request": "1"}
PASSWORD = "fictional staff password"
EXTERNAL = "postgresql://demo:pw@db.example.com/wards"


class LimiterTests(unittest.TestCase):
    def test_window_expires_and_blocked_attempts_do_not_extend_it(self):
        limits = RateLimiter()
        with patch("app.core.ratelimit.monotonic") as clock:
            for stamp in (0, 10):
                clock.return_value = stamp
                limits.attempt((("a",), 2, 60))
            clock.return_value = 59
            with self.assertRaises(TooManyAttempts) as blocked:
                limits.attempt((("a",), 2, 60), (("b",), 1, 60))
            self.assertEqual(blocked.exception.retry_after, 1)
            limits.attempt((("b",), 1, 60))  # The blocked call did not count here.
            clock.return_value = 60
            limits.attempt((("a",), 2, 60))


class HostingTests(unittest.TestCase):
    def setUp(self):
        limiter.reset()
        self.addCleanup(limiter.reset)
        self.engine = create_engine("sqlite://", poolclass=StaticPool,
                                    connect_args={"check_same_thread": False})
        self.addCleanup(self.engine.dispose)
        Base.metadata.create_all(self.engine)
        self.db = Session(self.engine)
        self.addCleanup(self.db.close)
        app.dependency_overrides[get_session] = lambda: self.db
        self.addCleanup(app.dependency_overrides.pop, get_session)
        self.client = TestClient(app, headers=HEADERS)
        self.addCleanup(self.client.close)

    def admin(self):
        return bootstrap(self.db, Account(name="Demo", email="demo@example.org", password=PASSWORD))

    def login(self, password="wrong", email="demo@example.org", client=None, **headers):
        return (client or self.client).post(ROOT + "login", headers=headers,
                                            json={"email": email, "password": password})

    def behind_proxy(self):
        settings = Settings(_env_file=None, client_ip_header="cf-connecting-ip")
        patcher = patch("app.core.ratelimit.get_settings", return_value=settings)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_guessing_is_blocked_even_with_the_right_password(self):
        self.admin()
        for _ in range(5):
            self.assertEqual(self.login().status_code, 401)
        blocked = self.login(PASSWORD, email="DEMO@example.org")
        self.assertEqual(blocked.status_code, 429)
        self.assertGreater(int(blocked.headers["retry-after"]), 0)

    def test_success_clears_failures(self):
        self.admin()
        for _ in range(3):
            for _ in range(4):
                self.assertEqual(self.login().status_code, 401)
            self.assertEqual(self.login(PASSWORD).status_code, 200)

    def test_one_visitor_trying_many_accounts(self):
        with patch("app.modules.auth.sessions.hasher") as hasher:  # Skips slow password hashing.
            hasher.verify.side_effect = VerifyMismatchError
            codes = [self.login(email=f"user{n}@example.org").status_code for n in range(31)]
        self.assertEqual(codes, [401] * 30 + [429])

    def test_visitors_are_separate_and_forwarded_for_cannot_reset_limit(self):
        self.admin()
        self.behind_proxy()
        for n in range(5):
            self.login(**{"CF-Connecting-IP": "203.0.113.1", "X-Forwarded-For": f"198.51.100.{n}"})
        again = {"CF-Connecting-IP": "203.0.113.1", "X-Forwarded-For": "198.51.100.99"}
        self.assertEqual(self.login(PASSWORD, **again).status_code, 429)
        self.assertEqual(self.login(PASSWORD, **{"CF-Connecting-IP": "203.0.113.2"}).status_code, 200)

    def test_registration_limit(self):
        body = dict(name="Demo", email="new@example.org", password=PASSWORD, role="nurse",
                    hospital_id="00000000-0000-0000-0000-000000000000")
        codes = [self.client.post(ROOT + "register", json=body).status_code for _ in range(11)]
        self.assertEqual(codes, [404] * 10 + [429])

    def test_https_proxy_sign_in(self):
        self.admin()
        proxied = ProxyHeadersMiddleware(app, trusted_hosts="*")
        with TestClient(proxied, base_url="http://wards.example.com", headers=HEADERS) as client:
            forwarded = {"X-Forwarded-Proto": "https", "Origin": "https://wards.example.com"}
            result = self.login(PASSWORD, client=client, **forwarded)
            self.assertEqual(result.status_code, 200)
            self.assertIn("secure", result.headers["set-cookie"].lower())
            forwarded["Origin"] = "https://other.example"
            self.assertEqual(self.login(PASSWORD, client=client, **forwarded).status_code, 403)

    def test_provider_database_urls(self):
        for scheme in ("postgres", "postgresql", "postgresql+psycopg"):
            settings = Settings(_env_file=None, database_url=f"{scheme}://u:p@db/wards")
            self.assertEqual(settings.database_url.get_secret_value(), "postgresql+psycopg://u:p@db/wards")

    def test_hosted_url_checks(self):
        self.assertEqual(cli.hosted_url(EXTERNAL).query["sslmode"], "require")
        self.assertEqual(cli.hosted_url(EXTERNAL + "?sslmode=disable").query["sslmode"], "require")
        for bad in ("", "nonsense", "mysql://u:p@db.example.com/x", "postgresql://u:p@localhost/wards_dev",
                    "postgresql://u:p@dpg-internal/wards"):
            with self.subTest(bad), self.assertRaises(SystemExit):
                cli.hosted_url(bad)

    def run_hosted(self, *answers):
        with patch.object(cli, "getpass", side_effect=[EXTERNAL, PASSWORD, PASSWORD]), \
                patch("builtins.input", side_effect=answers), patch("builtins.print"), \
                patch.object(cli, "create_engine", return_value=self.engine):
            cli.main(["--hosted"])

    def test_hosted_bootstrap_confirms_and_runs_once(self):
        with self.assertRaises(SystemExit):
            self.run_hosted("wrong name")
        self.assertEqual(self.db.scalar(select(func.count()).select_from(User)), 0)
        self.db.rollback()
        self.run_hosted("wards", "owner@example.org")
        self.assertEqual(self.db.scalar(select(User.email)), "owner@example.org")
        self.db.rollback()
        with self.assertRaises(SystemExit):
            self.run_hosted("wards", "second@example.org")
