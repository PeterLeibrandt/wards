from datetime import datetime, timezone

from fastapi import HTTPException
from sqlalchemy import func, or_, select

from app.modules.foundation.models import HospitalMembership, User
from app.modules.patients.service import find, summary
from app.modules.patients.models import Patient
from . import theatre
from .models import TheatreEntry
from .models import Admission, CallEntry, Cubicle, DutyCall, Event, Injury, Note, OutreachSite, Stay, Ward


def now():
    return datetime.now(timezone.utc)


def utc(value):
    return value.astimezone(timezone.utc) if value.tzinfo else value.replace(tzinfo=timezone.utc)


class Unit:
    def __init__(self, db, member):
        self.db = db
        self.member = member
        self.hid = member.hospital_id

    def rows(self, model):
        return select(model).where(model.hospital_id == self.hid)

    def get(self, model, key, lock=False):
        stmt = self.rows(model).where(model.id == key)
        row = self.db.scalar(stmt.with_for_update() if lock else stmt)
        if not row:
            raise HTTPException(404, "Record unavailable at this hospital")
        return row

    def add(self, model, **values):
        row = model(hospital_id=self.hid, **values)
        self.db.add(row)
        self.db.flush()
        return row

    def audit(self, action, admission=None, subject=None):
        self.add(Event, actor_id=self.member.id, action=action,
                 admission_id=admission.id if admission else None, subject_id=subject)

    def configure(self, model, name, ward_id=None):
        if not self.member.is_admin:
            raise HTTPException(403, "Hospital administrator required")
        check = self.rows(model).where(func.lower(model.name) == name.lower())
        if ward_id:
            self.get(Ward, ward_id)
            check = check.where(Cubicle.ward_id == ward_id)
        if self.db.scalar(check):
            raise HTTPException(409, "This name is already configured")
        item = self.add(model, name=name, **({"ward_id": ward_id} if ward_id else {}))
        self.audit("create_" + model.__tablename__, subject=item.id)
        return item.id

    def staff(self):
        return dict(self.db.execute(select(HospitalMembership.id, User.name)
                    .join(User, User.id == HospitalMembership.user_id)
                    .where(HospitalMembership.hospital_id == self.hid)).all())

    def settings(self):
        def options(model):
            return [dict(id=row.id, name=row.name, **({"ward_id": row.ward_id} if model is Cubicle else {}))
                    for row in self.db.scalars(self.rows(model).order_by(model.name))]
        return dict(wards=options(Ward), cubicles=options(Cubicle), sites=options(OutreachSite))

    def lock_call_window(self):
        # A transaction-scoped lock also covers the gap when there is no call row.
        if self.db.get_bind().dialect.name == "postgresql":
            self.db.execute(select(func.pg_advisory_xact_lock(self.hid.int >> 65)))

    def change_call(self, close_id=None):
        self.lock_call_window()
        current = self.db.scalar(self.rows(DutyCall).where(DutyCall.ended_at.is_(None)))
        if close_id:
            if not current or current.id != close_id:
                raise HTTPException(409, "Call changed. Refresh the board.")
            if current.doctor_id != self.member.id and not self.member.is_admin:
                raise HTTPException(403, "Only the on-call doctor or an administrator can close a call")
            current.ended_at = now()
            self.audit("close_call", subject=current.id)
        else:
            if current:
                raise HTTPException(409, "A call is already open")
            current = self.add(DutyCall, doctor_id=self.member.id, started_at=now())
            self.audit("open_call", subject=current.id)
        return current.id

    def place(self, admission, data, stamp):
        if data.cubicle_id:
            self.get(Cubicle, data.cubicle_id)
        return self.add(Stay, admission_id=admission.id, started_at=stamp, **data.model_dump())

    def admit(self, patient_id, data):
        # Serialize changes to the call window with attribution, even when no call exists.
        self.lock_call_window()
        find(self.db, self.member, patient_id, lock=True)
        stamp = utc(data.started_at) if data.started_at else now()
        if stamp > now():
            raise HTTPException(422, "Admission cannot be in the future")
        conflict = self.rows(Admission).where(Admission.patient_id == patient_id,
                    or_(Admission.ended_at.is_(None), Admission.ended_at > stamp))
        if self.db.scalar(conflict):
            raise HTTPException(409, "Admission overlaps an existing stay. Refresh the card.")
        if data.site_id:
            self.get(OutreachSite, data.site_id)
        fields = data.model_dump(exclude={"started_at", "injuries", "plan", "placement"})
        admission = self.add(Admission, admitted_by=self.member.id, patient_id=patient_id,
                             started_at=stamp, plan=data.plan.model_dump(mode="json"), **fields)
        for injury in data.injuries:
            self.add(Injury, admission_id=admission.id, **injury.model_dump())
        self.place(admission, data.placement, stamp)
        duty = self.db.scalar(self.rows(DutyCall).where(DutyCall.started_at <= stamp,
                              or_(DutyCall.ended_at.is_(None), DutyCall.ended_at > stamp)))
        if duty:
            self.add(CallEntry, call_id=duty.id, admission_id=admission.id, admitted_at=stamp)
        self.audit("admitted", admission)
        return admission.id

    def change(self, key, body, action, injury_id=None):
        a = self.get(Admission, key, lock=True)
        if a.version != body.version:
            raise HTTPException(409, "Another doctor updated this admission. Refresh before continuing.")
        if a.ended_at and action != "study":
            raise HTTPException(409, "Admission already closed")
        subject = None
        if action in ("move", "discharge"):
            if action == "discharge" and any(b.status in ("Booked", "Postponed")
                                              for b in theatre.current(self, key)):
                raise HTTPException(409, "Complete or cancel outstanding theatre bookings before discharge.")
            current = self.db.scalar(self.rows(Stay).where(Stay.admission_id == key,
                                     Stay.ended_at.is_(None)).with_for_update())
            if not current:
                raise HTTPException(409, "No current placement")
            stamp = now()
            current.ended_at = stamp
            self.db.flush()
            if action == "move":
                subject = self.place(a, body.placement, stamp).id
            else:
                a.ended_at = stamp
        elif action == "diagnosis":
            fields = body.injury.model_dump()
            if injury_id is None:
                subject = self.add(Injury, admission_id=key, **fields).id
            else:
                injury = self.get(Injury, injury_id)
                if injury.admission_id != key:
                    raise HTTPException(404, "Diagnosis unavailable")
                for field, value in fields.items():
                    setattr(injury, field, value)
                subject = injury.id
        elif action == "study":
            injury = self.get(Injury, injury_id)
            if injury.admission_id != key:
                raise HTTPException(404, "Diagnosis unavailable")
            injury.classification, injury.outcome = body.classification, body.outcome
            subject = injury.id
        elif action == "plan":
            if body.plan.awaiting_operation and any(b.status in ("Booked", "Postponed")
                                                     for b in theatre.current(self, key)):
                raise HTTPException(409, "Manage the open procedure in Theatre before adding an awaiting flag.")
            a.plan = body.plan.model_dump(mode="json")
        elif action == "note":
            subject = self.add(Note, admission_id=key, author_id=self.member.id,
                               kind=body.kind, body=body.body).id
        else:
            raise ValueError("Unsupported admission operation")
        a.version += 1
        self.audit(action, a, subject)
        return key


    def read(self, patient_id=None, call_id=None):
        query = self.rows(Admission).order_by(Admission.started_at.desc())
        if patient_id:
            find(self.db, self.member, patient_id)
            query = query.where(Admission.patient_id == patient_id)
            self.audit("view_history", subject=patient_id)
        elif call_id:
            self.get(DutyCall, call_id)
            query = query.join(CallEntry, CallEntry.admission_id == Admission.id).where(
                CallEntry.hospital_id == self.hid, CallEntry.call_id == call_id)
            self.audit("view_call", subject=call_id)
        else:
            query = query.where(Admission.ended_at.is_(None))
            self.audit("view_board")
        staff = self.staff()
        calls = self.db.scalars(self.rows(DutyCall).order_by(DutyCall.started_at.desc()).limit(100))
        call_list = [dict(id=c.id, doctor=staff[c.doctor_id], started_at=c.started_at, ended_at=c.ended_at,
                          can_close=self.member.is_admin or self.member.id == c.doctor_id) for c in calls]
        entries = {}
        by_admission = {}
        stamp = now()
        for a, patient in self.db.execute(query.add_columns(Patient).join(
                Patient, Patient.id == Admission.patient_id).where(Patient.hospital_id == self.hid)):
            by_admission[a.id] = a
            entries[a.id] = dict(
                id=a.id, patient=summary(patient), doctor=staff[a.admitted_by], source=a.source,
                department=a.department, site_id=a.site_id, started_at=a.started_at, ended_at=a.ended_at,
                minutes=int((utc(a.ended_at or stamp)-utc(a.started_at)).total_seconds() // 60),
                version=a.version, plan=a.plan, injuries=[], stays=[], notes=[], call_id=None)
            if patient_id:
                entries[a.id].update(referring_doctor=a.referring_doctor, referral_reason=a.referral_reason,
                                     injury_date=a.injury_date, mechanism=a.mechanism)

        def children(model, order):
            return self.db.scalars(self.rows(model).where(model.admission_id.in_(list(entries))).order_by(order))

        if entries:
            logs = {key: [] for key in entries}
            for row in children(TheatreEntry, TheatreEntry.version.desc()):
                logs[row.admission_id].append(row)
            for key, history in logs.items():
                bookings = theatre.latest(history)
                entries[key]["stage"] = theatre.stage(by_admission[key], bookings)
                entries[key]["bookings"] = [theatre.serialize(b, staff, bool(patient_id)) for b in bookings]
                if patient_id:
                    entries[key]["theatre_history"] = [theatre.serialize(b, staff, True) for b in history]
            for link in children(CallEntry, CallEntry.admitted_at):
                entries[link.admission_id]["call_id"] = link.call_id
            for injury in children(Injury, Injury.id):
                entries[injury.admission_id]["injuries"].append(dict(
                    id=injury.id, category=injury.category, region=injury.region, side=injury.side,
                    fracture_type=injury.fracture_type, diagnosis=injury.diagnosis,
                    bone=injury.bone, position=injury.position, gustilo=injury.gustilo,
                    classification=injury.classification, outcome=injury.outcome))
            for stay in children(Stay, Stay.started_at.desc()):
                entries[stay.admission_id]["stays"].append(dict(
                    location=stay.location, cubicle_id=stay.cubicle_id, details=stay.details,
                    primary_discipline=stay.primary_discipline, started_at=stay.started_at, ended_at=stay.ended_at))
            if patient_id:
                for note in children(Note, Note.created_at.desc()):
                    entries[note.admission_id]["notes"].append(dict(
                        author=staff[note.author_id], kind=note.kind, body=note.body, created_at=note.created_at))
        return dict(admissions=list(entries.values()), calls=call_list, **self.settings())
