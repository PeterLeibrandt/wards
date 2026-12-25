import unittest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.core.ratelimit import limiter
from app.db.base import Base
from app.db.session import get_session
from app.main import app
from app.modules.auth.registration import Account, bootstrap, hasher
from app.modules.foundation.models import Hospital, HospitalMembership, User


class RegistrationTests(unittest.TestCase):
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
        self.client = TestClient(app)
        self.addCleanup(self.client.close)
        self.account = dict(name="Demo Staff", email="Staff@example.org",
                            password="fictional test password")

    def hospital(self, active=True):
        hospital = Hospital(name="Demo", is_active=active)
        with self.db.begin():
            self.db.add(hospital)
            self.db.flush()
            self.account.update(hospital_id=str(hospital.id), role="nurse")

    def submit(self, **changes):
        return self.client.post("/api/v1/auth/register", json=self.account | changes)

    def test_first_admin_only_once(self):
        account = Account(**self.account)
        hospital_id = bootstrap(self.db, account)
        with self.assertRaises(ValueError):
            bootstrap(self.db, account)
        member = self.db.scalars(select(HospitalMembership)).one()
        self.assertEqual((member.hospital_id, member.role, member.status, member.is_admin),
                         (hospital_id, "doctor", "approved", True))

    def test_pending_and_duplicate_cannot_replace_account(self):
        self.hospital()
        first = self.submit()
        self.assertEqual(first.status_code, 202)
        duplicate = self.submit(email="staff@example.org", role="consultant",
                                password="different test password")
        self.assertEqual(duplicate.status_code, 202)
        self.assertEqual(first.json(), duplicate.json())
        user = self.db.scalars(select(User)).one()
        self.assertEqual(user.email, "staff@example.org")
        self.assertTrue(user.password_hash.startswith("$argon2id$"))
        self.assertTrue(hasher.verify(user.password_hash, self.account["password"]))
        member = self.db.scalars(select(HospitalMembership)).one()
        self.assertEqual((member.role, member.status, member.is_admin), ("nurse", "pending", False))

    def test_no_self_approval_or_password_echo(self):
        self.hospital()
        for changes in (dict(is_admin=True), dict(status="approved"), dict(role="admin"), dict(role="doctor"),
                        dict(password="too-short")):
            response = self.submit(**changes)
            self.assertEqual(response.status_code, 422)
            self.assertNotIn(changes.get("password", self.account["password"]), response.text)
        self.assertIsNone(self.db.scalar(select(User)))

    def test_inactive_hospital(self):
        self.hospital(active=False)
        self.assertEqual(self.submit().status_code, 404)
        self.assertIsNone(self.db.scalar(select(User)))
