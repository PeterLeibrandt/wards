from datetime import date, datetime, timedelta, timezone
from typing import Literal
from uuid import uuid4

from fastapi import HTTPException
from pydantic import AwareDatetime, Field, model_validator

from .models import Admission, TheatreEntry
from .schemas import Name, Text, Version

SAST = timezone(timedelta(hours=2))


class Book(Version):
    procedure: Text
    scheduled_date: date
    urgency: Literal["Elective", "Emergency"]
    surgeon: Name | None = None
    consultant: Name | None = None


class Reschedule(Version):
    action: Literal["reschedule"]
    scheduled_date: date


class Defer(Version):
    action: Literal["postpone", "cancel"]
    reason: Name
    explanation: Text | None = None

    @model_validator(mode="after")
    def require_explanation(self):
        if self.reason == "Other" and not self.explanation:
            raise ValueError("Specify the reason")
        return self


class Complete(Version):
    action: Literal["complete"]
    surgeon: Name
    started_at: AwareDatetime
    finished_at: AwareDatetime
    performed: Text
    assistant: Name | None = None
    consultant: Name | None = None
    room: Name | None = None
    anaesthesia: Name | None = None
    asa: Literal["I", "II", "III", "IV", "V"] | None = None
    antibiotic: Name | None = None
    blood_loss_ml: int | None = Field(None, ge=0)
    complication: Text | None = None
    supplier: Name | None = None
    implant: Text | None = None
    operative_note: Text | None = None


def latest(entries):
    # Input ordered by descending admission version, including repeat procedures.
    result = {}
    for row in entries:
        result.setdefault(row.booking_id, row)
    return list(result.values())


def current(unit, admission_id):
    return latest(unit.db.scalars(unit.rows(TheatreEntry).where(
        TheatreEntry.admission_id == admission_id).order_by(TheatreEntry.version.desc())))


def stage(admission, bookings):
    if admission.ended_at:
        return "Discharged"
    if any(b.status == "Booked" for b in bookings):
        return "Booked for theatre"
    if admission.plan.get("awaiting_operation") or any(b.status == "Postponed" for b in bookings):
        return "Awaiting procedure"
    if any(b.status == "Done" for b in bookings):
        return "Post-op"
    return "Under care"


def serialize(row, staff, full):
    item = dict(id=row.booking_id, version=row.version, status=row.status, procedure=row.procedure,
                scheduled_date=row.scheduled_date, urgency=row.urgency, surgeon=row.surgeon)
    if row.status == "Postponed":
        item["delay_reason"] = row.details.get("explanation") or row.details.get("reason")
    if full:
        item.update(consultant=row.consultant, details=row.details, recorded_by=staff[row.actor_id],
                    recorded_at=row.created_at)
    return item


def record(unit, admission_id, body, booking_id=None):
    a = unit.get(Admission, admission_id, lock=True)
    if a.ended_at or a.version != body.version:
        raise HTTPException(409, "Admission closed or changed. Refresh the patient card.")
    start = a.started_at if a.started_at.tzinfo else a.started_at.replace(tzinfo=timezone.utc)
    decisions = current(unit, admission_id)
    if isinstance(body, Book):
        if any(b.status in ("Booked", "Postponed") and b.procedure.casefold() == body.procedure.casefold()
               for b in decisions):
            raise HTTPException(409, "This procedure already has an open booking. Update it instead.")
        fields = body.model_dump(exclude={"version"})
        booking_id = uuid4()
        status, details = "Booked", {}
    else:
        previous = next((b for b in decisions if b.booking_id == booking_id), None)
        if not previous:
            raise HTTPException(404, "Booking unavailable")
        if previous.status in ("Done", "Cancelled"):
            raise HTTPException(409, "This decision is final. Create a new booking.")
        fields = {key: getattr(previous, key) for key in
                  ("procedure", "scheduled_date", "surgeon", "consultant", "urgency")}
        details = body.model_dump(mode="json", exclude={"version", "action"}, exclude_none=True)
        if isinstance(body, Reschedule):
            fields["scheduled_date"] = body.scheduled_date
            status = "Booked"
        elif isinstance(body, Defer):
            if body.action == "postpone" and previous.status != "Booked":
                raise HTTPException(409, "Already postponed")
            status = "Postponed" if body.action == "postpone" else "Cancelled"
        else:
            if previous.status != "Booked":
                raise HTTPException(409, "Rebook the postponed procedure first.")
            if not start <= body.started_at < body.finished_at <= datetime.now(timezone.utc):
                raise HTTPException(422, "Check actual start and finish against admission time and current time.")
            fields.update(surgeon=body.surgeon, consultant=body.consultant or previous.consultant)
            status = "Done"
    if fields["scheduled_date"] < start.astimezone(SAST).date():
        raise HTTPException(422, "Theatre date precedes admission.")
    if status == "Booked" and a.plan.get("awaiting_operation"):
        details["prior_plan"] = {key: a.plan.get(key) for key in ("procedure", "proposed_date", "delay_reason")}
        a.plan = {**a.plan, "awaiting_operation": False, "proposed_date": None, "delay_reason": None}
    a.version += 1
    row = unit.add(TheatreEntry, actor_id=unit.member.id, admission_id=a.id, booking_id=booking_id,
                   version=a.version, status=status, details=details, **fields)
    unit.audit("theatre_" + status.lower(), a, row.id)
    return booking_id
