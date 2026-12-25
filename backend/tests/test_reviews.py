import unittest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select, update
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.core.ratelimit import limiter
from app.db.base import Base
from app.db.session import get_session
from app.main import app
from app.modules.auth import access
from app.modules.auth.registration import Account, bootstrap
from app.modules.auth.router import COOKIE
from app.modules.foundation.models import Hospital, HospitalMembership, MembershipReview

AUTH = "/api/v1/auth/"
HEADERS = {"X-Wards-Request": "1"}


class ReviewTests(unittest.TestCase):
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
        self.admin = TestClient(app, headers=HEADERS)
        self.staff = TestClient(app, headers=HEADERS)
        self.addCleanup(self.admin.close)
        self.addCleanup(self.staff.close)
        credentials = dict(email="admin@example.org", password="fictional password")
        self.hid = bootstrap(self.db, Account(name="Admin", **credentials))
        with self.db.begin():
            other = Hospital(name="Second hospital")
            self.db.add_all([other, Hospital(name="Closed", is_active=False)])
            self.db.flush()
            self.other = other.id
        self.path = f"/api/v1/hospitals/{self.hid}/requests"
        self.assertEqual(self.admin.post(AUTH+"login", json=credentials).status_code, 200)

    def register(self, role="nurse", email="staff@example.org", hospital=None):
        credentials = dict(email=email, password="fictional password")
        body = dict(**credentials, name="Applicant", role=role, hospital_id=str(hospital or self.hid))
        self.assertEqual(self.staff.post(AUTH+"register", json=body).status_code, 202)
        return self.staff.post(AUTH+"login", json=credentials).json()

    def target(self):
        return self.path + "/" + self.admin.get(self.path).json()["pending"][0]["id"]

    def test_nurse_approval_and_replay(self):
        self.assertEqual(len(self.staff.get(AUTH+"hospitals").json()), 2)
        self.assertEqual(self.staff.get(self.path).status_code, 401)
        self.assertEqual(self.register()["requests"][0]["status"], "pending")
        target = self.target()
        approve = {"decision": "approved"}
        self.assertEqual(self.staff.post(target, json=approve).status_code, 403)
        self.assertEqual(self.admin.post(target, json=approve, headers={"X-Wards-Request": ""}).status_code, 403)
        self.assertEqual(self.admin.post(target, json=approve | {"is_admin": True}).status_code, 422)
        self.assertEqual(self.admin.post(target, json=approve).json()["pending"], [])
        self.assertEqual(self.admin.post(target, json={"decision": "rejected"}).status_code, 409)
        self.assertEqual(self.staff.get(AUTH+"me").json()["memberships"][0]["role"], "nurse")
        self.assertEqual(self.staff.get(self.path).status_code, 403)
        token = self.staff.cookies[COOKIE]
        with access.authorized(self.db, token, self.hid, access.Permission.STAFF):
            pass
        with self.assertRaises(access.Forbidden):
            with access.authorized(self.db, token, self.hid, access.Permission.DOCTOR):
                self.fail()
        review = self.db.scalars(select(MembershipReview)).one()
        self.assertEqual(review.decision, "approved")
        self.assertNotEqual(review.membership_id, review.reviewer_id)

    def test_every_grade_has_doctor_access(self):
        for role in ("medical_intern", "medical_officer", "registrar", "consultant"):
            with self.subTest(role=role):
                self.register(role, email=role + "@example.org")
                self.assertEqual(self.admin.post(self.target(), json={"decision":"approved"}).status_code, 200)
                member = self.staff.get(AUTH+"me").json()["memberships"][0]
                self.assertEqual((member["role"], member["is_admin"]), (role, False))
                patients = f"/api/v1/hospitals/{self.hid}/patients/search"
                self.assertEqual(self.staff.post(patients, json={"query":"Demo"}).status_code, 200)
                self.assertEqual(self.staff.get(self.path).status_code, 403)

    def test_doctor_is_not_admin(self):
        self.register("medical_officer")
        self.assertEqual(self.admin.post(self.target(), json={"decision":"approved"}).status_code, 200)
        with access.authorized(self.db, self.staff.cookies[COOKIE], self.hid, access.Permission.DOCTOR):
            pass
        self.assertEqual(self.staff.get(self.path).status_code, 403)
        with self.db.begin():
            self.db.execute(update(HospitalMembership).where(HospitalMembership.is_admin.is_(True))
                            .values(status="suspended"))
        self.assertEqual(self.admin.get(self.path).status_code, 403)

    def test_rejection(self):
        self.register()
        self.assertEqual(self.admin.post(self.target(), json={"decision":"rejected"}).status_code, 200)
        account = self.staff.get(AUTH+"me").json()
        self.assertEqual(account["memberships"], [])
        self.assertEqual(account["requests"][0]["status"], "rejected")
        self.assertEqual(self.staff.get(self.path).status_code, 403)

    def test_cross_hospital_and_inactive(self):
        self.register(hospital=self.other)
        other = self.path.replace(str(self.hid), str(self.other))
        self.assertEqual(self.admin.get(other).status_code, 403)
        self.assertEqual(self.admin.get(self.path).json()["pending"], [])
        with self.db.begin():
            target = self.db.scalar(select(HospitalMembership.id).where(
                HospitalMembership.hospital_id == self.other))
        for path, expected in [(other, 403), (self.path, 404)]:
            result = self.admin.post(f"{path}/{target}", json={"decision":"approved"})
            self.assertEqual(result.status_code, expected)
        with self.db.begin():
            self.db.get(Hospital, self.hid).is_active = False
        self.assertEqual(self.admin.get(self.path).status_code, 403)
        self.assertIsNone(self.db.scalar(select(MembershipReview)))
