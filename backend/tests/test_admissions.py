import unittest
from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.core.ratelimit import limiter
from app.db.base import Base
from app.db.session import get_session
from app.main import app
from app.modules.auth.registration import Account, bootstrap
from app.modules.foundation.models import HospitalMembership

HEADERS = {"X-Wards-Request": "1"}


class UnitTests(unittest.TestCase):
    def test_multiple_procedures_share_one_card(self):
        aid = self.post(self.history, self.data)["id"]
        path = f"/admissions/{aid}/theatre"
        base = dict(scheduled_date="2099-01-01", urgency="Elective")
        first = self.post(path, dict(**base, version=1, procedure="Demo A"), 201)["id"]
        second = self.post(path, dict(**base, version=2, procedure="Demo B"), 201)["id"]
        self.post(path + "/" + first, dict(version=3, action="postpone", reason="Equipment unavailable"))
        cards = self.read()["admissions"]
        self.assertEqual(len(cards), 1)
        self.assertEqual(cards[0]["stage"], "Booked for theatre")
        self.assertEqual(cards[0]["bookings"][0]["delay_reason"], "Equipment unavailable")
        self.post(path + "/" + second, dict(version=4, action="cancel", reason="Time constraint"))
        self.assertEqual(self.read()["admissions"][0]["stage"], "Awaiting procedure")
        self.post(path + "/" + first, dict(version=5, action="cancel", reason="Time constraint"))
        self.assertEqual(self.read()["admissions"][0]["stage"], "Under care")

    def test_theatre_journey(self):
        from datetime import datetime, timedelta, timezone
        stamp = datetime.now(timezone.utc)
        data = self.data | {"started_at": (stamp-timedelta(days=2)).isoformat()}
        aid = self.post(self.history, data)["id"]
        root = "/admissions/" + aid
        path = root + "/theatre"
        def board():
            return self.read()["admissions"][0]
        self.assertEqual(board()["stage"], "Awaiting procedure")
        body = dict(version=1, procedure="Demo procedure", scheduled_date=stamp.date().isoformat(),
                    urgency="Emergency")
        self.assertEqual(self.client.post(self.root+path, json=body, headers={"X-Wards-Request":""}).status_code,403)
        booking = self.post(path, body, 201)["id"]
        url = path + "/" + booking
        self.assertEqual(board()["stage"], "Booked for theatre")
        self.assertFalse(board()["plan"]["awaiting_operation"])
        self.post(path, body, 409)
        self.post(path, body | dict(version=2), 409)
        self.post(root+"/close", dict(version=2), 409)
        self.post(url, dict(version=2,action="postpone",reason="Other"),422)
        self.post(url, dict(version=2,action="postpone",reason="Equipment unavailable"))
        self.assertEqual(board()["stage"], "Awaiting procedure")
        self.post(url, dict(version=3,action="reschedule",scheduled_date=body["scheduled_date"]))
        self.post(url, dict(version=4,action="cancel",reason="Other",explanation="Demo reason"))
        self.assertEqual(board()["stage"], "Under care")
        self.post(url, dict(version=5,action="reschedule",scheduled_date=body["scheduled_date"]),409)
        second = self.post(path, body | dict(version=5), 201)["id"]
        done = dict(version=6,action="complete",surgeon="Demo",performed="Demo procedure",
                    started_at=(stamp-timedelta(hours=2)).isoformat(),finished_at=stamp.isoformat(),
                    implant="Demo item", supplier="Fictional", asa="II", blood_loss_ml=0)
        self.post(path+"/"+second,done | dict(finished_at=done["started_at"]),422)
        self.post(path+"/"+second,done)
        self.assertEqual(board()["stage"], "Post-op")
        self.post(path+"/"+second,done | dict(version=7),409)
        self.assertNotIn("details",board()["bookings"][0])
        self.post(root+"/close",dict(version=7))
        self.post(path,body | dict(version=8),409)
        history = self.read(self.history)["admissions"][0]
        self.assertEqual(history["stage"],"Discharged")
        self.assertEqual(len(history["theatre_history"]),6)
        self.assertEqual(history["bookings"][0]["details"]["blood_loss_ml"],0)

    def test_structured_diagnosis(self):
        aid = self.post(self.history,self.data)["id"]
        path = "/admissions/"+aid+"/injuries"
        injury = dict(category="Fracture", bone="Femur", position="Shaft", side="Left",
                      fracture_type="Open", gustilo="IIIA", classification="Demo")
        self.post(path,dict(version=1,injury=injury))
        row = next(i for i in self.read()["admissions"][0]["injuries"] if i["bone"]=="Femur")
        url = self.root+path+"/"+row["id"]
        self.assertEqual(self.client.put(url,json=dict(version=2,injury=injury|dict(fracture_type="Closed"))).status_code,422)
        self.client.put(url,json=dict(version=2,injury=injury|dict(position="Distal"))).raise_for_status()
        self.assertIn("Distal",[i["position"] for i in self.read()["admissions"][0]["injuries"]])

    def test_theatre_access(self):
        aid = self.post(self.history,self.data)["id"]
        path = f"/admissions/{aid}/theatre"
        body = dict(version=1,procedure="Test",scheduled_date="2099-01-01",urgency="Elective")
        self.assertEqual(self.client.post(f"/api/v1/hospitals/{uuid4()}"+path,json=body).status_code,403)
        self.post(f"/admissions/{uuid4()}/theatre",body,404)
        with self.db.begin():
            member = self.db.scalar(select(HospitalMembership))
            member.is_admin,member.role=False,"nurse"
        self.post(path,body,403)
        self.client.cookies.clear()
        self.post(path,body,401)

    def setUp(self):
        limiter.reset()
        engine = create_engine("sqlite://", poolclass=StaticPool,
                               connect_args={"check_same_thread": False})
        event.listen(engine, "connect", lambda c, _: c.execute("PRAGMA foreign_keys=ON"))
        self.addCleanup(engine.dispose)
        Base.metadata.create_all(engine)
        self.db = Session(engine)
        self.addCleanup(self.db.close)
        app.dependency_overrides[get_session] = lambda: self.db
        self.addCleanup(app.dependency_overrides.pop, get_session)
        self.client = TestClient(app, headers=HEADERS)
        self.addCleanup(self.client.close)
        self.creds = dict(email="admin@example.org", password="demo staff password")
        self.hid = bootstrap(self.db, Account(name="First", **self.creds))
        self.root = f"/api/v1/hospitals/{self.hid}"
        self.client.post("/api/v1/auth/login", json=self.creds).raise_for_status()
        self.setup_patient()

    def setup_patient(self):
        patient = self.post("/patients", {"file_number":"26/123", "identity_status":"unknown"})["patient"]
        self.history = "/patients/" + patient["id"] + "/admissions"
        self.data = dict(source="Elective", injuries=[dict(category="Fracture", side="Left"),
                         dict(category="Other", diagnosis="Fictional")],
                         plan=dict(reason="Surgical management", awaiting_operation=True,
                                   proposed_date="2027-02-02", delay_reason="Example"),
                         placement=dict(location="Other ward", details="Demo ward",
                                        primary_discipline="Other team"))

    def post(self, path, body=None, expected=200):
        r = self.client.post(self.root + path, json=body)
        self.assertEqual(r.status_code, 201 if path == "/patients" else expected, r.text)
        return r.json()

    def read(self, path="/ward-board"):
        r = self.client.get(self.root + path)
        self.assertEqual(r.status_code, 200, r.text)
        return r.json()

    def test_shared_care(self):
        ward = self.post("/wards", {"name":"Test ward"})["id"]
        cubicle = self.post(f"/wards/{ward}/cubicles", {"name":"Cubicle A"})["id"]
        call = self.post("/calls")["id"]
        self.post("/calls", expected=409)
        creds = self.creds | {"email":"second@example.org"}
        with self.db.begin():
            doctor = Account(name="Second", **creds).new_user()
            self.db.add(doctor)
            self.db.flush()
            self.db.add(HospitalMembership(user_id=doctor.id, hospital_id=self.hid,
                                           role="doctor", status="approved"))
        first = self.client
        with TestClient(app, headers=HEADERS) as other:
            self.client = other
            other.post("/api/v1/auth/login", json=creds).raise_for_status()
            self.post("/wards", {"name":"Not allowed"}, 403)
            self.post("/calls/"+call+"/close", expected=403)
            aid = self.post(self.history, self.data)["id"]
            self.client = first
        path = "/admissions/" + aid
        a = self.read("/calls/"+call)["admissions"][0]
        self.assertEqual((a["doctor"], a["source"], a["call_id"]), ("Second","Elective",call))
        self.post("/calls/"+call+"/close")
        self.post(self.history, self.data, 409)
        self.post(path+"/moves", dict(version=1, placement=dict(location="Cubicle",
                  cubicle_id=cubicle, primary_discipline="Orthopaedics")))
        moved = self.read()["admissions"][0]
        self.assertEqual(moved["started_at"], a["started_at"])
        self.assertEqual(moved["stays"][0]["started_at"], moved["stays"][1]["ended_at"])
        self.assertEqual(moved["stays"][0]["cubicle_id"], cubicle)
        self.post(path+"/close", dict(version=1), 409)
        self.post(path+"/notes", dict(version=2, kind="Consultation", body="Demo"))
        self.post(path+"/plan", dict(version=3, plan=dict(reason="Conservative management")))
        self.post(path+"/close", dict(version=4))
        self.assertFalse(self.read()["admissions"])
        self.post(path+"/notes", dict(version=5, kind="Progress", body="Demo"), 409)
        injury = a["injuries"][0]["id"]
        self.post(path+"/injuries/"+injury+"/study", dict(version=5, classification="Example", outcome="Demo"))
        closed = self.read(self.history)["admissions"][0]
        self.assertEqual(closed["notes"][0]["author"], "First")
        self.assertEqual(closed["injuries"][0]["outcome"], "Demo")
        self.assertEqual(closed["ended_at"], closed["stays"][0]["ended_at"])
        self.post(self.history, self.data)
        self.assertIsNone(self.read()["admissions"][0]["call_id"])

    def test_sources_and_placement(self):
        for source in ("Other hospital", "Internal"):
            self.post(self.history, self.data | dict(source=source), 422)
        self.post(self.history, self.data | dict(source="Other hospital",site_id=str(uuid4())), 404)
        self.post(self.history, self.data | dict(plan=dict(reason="Other")), 422)
        site = self.post("/outreach-sites", {"name":"Example referral site"})["id"]
        for source in (dict(source="Other hospital", site_id=site), dict(source="Internal",department="Demo"),
                       dict(source="Casualty"), dict(source="Orthopaedic OPD")):
            aid = self.post(self.history, self.data | source)["id"]
            path = "/admissions/" + aid
            self.post(path+"/moves", dict(version=1, placement=dict(location="Cubicle",
                      cubicle_id=str(uuid4()), primary_discipline="Demo")), 404)
            self.assertIsNone(self.read()["admissions"][0]["stays"][0]["ended_at"])
            self.post(path+"/close", dict(version=1))

    def test_permissions(self):
        other = f"/api/v1/hospitals/{uuid4()}"
        self.assertEqual(self.client.get(other+"/ward-board").status_code, 403)
        self.assertEqual(self.client.post(self.root+self.history, headers={"X-Wards-Request":""},
                                          json=self.data).status_code, 403)
        with self.db.begin():
            m = self.db.scalar(select(HospitalMembership))
            m.role, m.is_admin = "nurse", False
        self.post(self.history, self.data, 403)
        self.assertEqual(self.client.get(self.root+"/ward-board").status_code, 403)
        self.client.cookies.clear()
        self.assertEqual(self.client.get(self.root+"/ward-board").status_code, 401)
