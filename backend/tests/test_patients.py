import unittest
from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.core.ratelimit import limiter
from app.db.base import Base
from app.db.session import get_session
from app.main import app
from app.modules.auth.registration import Account, bootstrap
from app.modules.foundation.models import Hospital, HospitalMembership
from app.modules.patients.models import PatientEvent


class PatientTests(unittest.TestCase):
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
        self.client = TestClient(app, headers={"X-Wards-Request": "1"})
        self.addCleanup(self.client.close)
        creds = dict(email="doctor@example.org", password="fictional test password")
        hid = bootstrap(self.db, Account(name="Fictional doctor", **creds))
        self.path = f"/api/v1/hospitals/{hid}/patients"
        with self.db.begin():
            m = self.db.scalar(select(HospitalMembership))
            m.is_admin = False
            self.mid = m.id
        self.client.post("/api/v1/auth/login", json=creds).raise_for_status()
        self.unknown = dict(file_number="26/00012", identity_status="unknown")
        self.known = dict(identity_status="known", first_name="Jamie", surname="Demo",
                          national_id="0000000000000", date_of_birth="1995-01-02")

    def create(self, **values):
        result = self.client.post(self.path, json=self.unknown | values)
        self.assertEqual(result.status_code, 201, result.text)
        return result.json()["patient"]

    def test_identify_and_search(self):
        patient = self.create(estimated_age=31)
        self.assertIsNone(patient["first_name"])
        path = self.path + "/" + patient["id"]
        body = self.known | {"version": 1}
        saved = self.client.put(path, json=body).json()["patient"]
        self.assertEqual(saved["file_number"], "26/00012")
        self.assertEqual(saved["id"], patient["id"])
        self.assertEqual(saved["version"], 2)
        self.assertEqual(self.client.put(path, json=body).status_code, 409)
        self.assertEqual(self.client.get(path).json()["patient"], saved)
        for query in ("26/00012", "0000000000000", "dem", "DEMO jam"):
            result = self.client.post(self.path+"/search", json={"query": query}).json()
            self.assertEqual(result["results"][0]["id"], patient["id"])
            self.assertNotIn("national_id", result["results"][0])
        events = self.db.scalars(select(PatientEvent.action)).all()
        self.assertCountEqual(events, ["registered", "identified", "viewed"] + ["search"] * 4)

    def test_validation_and_duplicates(self):
        for body in ({"identity_status":"unknown"}, self.unknown | {"file_number":"26/"},
                     self.unknown | {"estimated_age":30, "date_of_birth":"1995-01-02"},
                     self.unknown | {"first_name":"Demo"}):
            self.assertEqual(self.client.post(self.path, json=body).status_code, 422)
        self.create(**self.known)
        self.assertEqual(self.client.post(self.path, json=self.unknown).status_code, 409)
        for change in ({"national_id":None}, {"surname":"Example"}):
            body = self.known | {"file_number":"27/46755"} | change
            warning = self.client.post(self.path, json=body)
            self.assertEqual(warning.status_code, 409)
            self.assertIn("matches", warning.json()["detail"])
        self.create(**body, reviewed_matches=True)

    def test_authorization(self):
        path = self.path + "/" + self.create()["id"]
        edit = self.known | {"version": 1}
        self.assertEqual(self.client.put(path, json=edit, headers={"X-Wards-Request":""}).status_code, 403)
        for role, status in [("nurse","approved"), ("doctor","pending"), ("doctor","suspended")]:
            with self.db.begin():
                m = self.db.get(HospitalMembership, self.mid)
                m.role, m.status = role, status
            self.assertEqual(self.client.get(path).status_code, 403)
            self.assertEqual(self.client.post(self.path, json=self.unknown).status_code, 403)
            self.assertEqual(self.client.put(path, json=edit).status_code, 403)
            self.assertEqual(self.client.post(self.path+"/search", json={"query":"Demo"}).status_code, 403)
        self.client.cookies.clear()
        self.assertEqual(self.client.get(path).status_code, 401)

    def test_hospital_boundary(self):
        card = self.create(**self.known)
        other = uuid4()
        path = f"/api/v1/hospitals/{other}/patients"
        self.assertEqual(self.client.post(path, json=self.unknown).status_code, 403)
        with self.db.begin():
            user_id = self.db.get(HospitalMembership, self.mid).user_id
            self.db.add(Hospital(id=other, name="Other demo"))
            self.db.flush()
            self.db.add(HospitalMembership(hospital_id=other, user_id=user_id,
                                           role="doctor", status="approved"))
        target = path + "/" + card["id"]
        self.assertEqual(self.client.get(target).status_code, 404)
        self.assertEqual(self.client.put(target, json=self.known | {"version":1}).status_code, 404)
        self.assertEqual(self.client.post(path+"/search", json={"query":"Demo"}).json()["results"], [])
        self.assertEqual(self.client.post(path, json=self.unknown).status_code, 201)
