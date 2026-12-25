from datetime import date, datetime
from uuid import UUID, uuid4

from sqlalchemy import (JSON, CheckConstraint, DateTime, ForeignKey, ForeignKeyConstraint,
                        Index, String, UniqueConstraint, Uuid, func, text)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


def scoped(key, table):
    return ForeignKeyConstraint(["hospital_id", key], [table + ".hospital_id", table + ".id"])


def unique_id():
    return UniqueConstraint("hospital_id", "id")


def active(name, *keys):
    predicate = text("ended_at IS NULL")
    return Index(name, "hospital_id", *keys, unique=True,
                 postgresql_where=predicate, sqlite_where=predicate)


class Local:
    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    hospital_id: Mapped[UUID] = mapped_column(ForeignKey("hospitals.id"))


class Ward(Local, Base):
    __tablename__ = "wards"
    __table_args__ = (unique_id(), UniqueConstraint("hospital_id", "name"))
    name: Mapped[str] = mapped_column(String(120))


class Cubicle(Local, Base):
    __tablename__ = "cubicles"
    __table_args__ = (unique_id(), scoped("ward_id", "wards"), UniqueConstraint("ward_id", "name"))
    ward_id: Mapped[UUID]
    name: Mapped[str] = mapped_column(String(120))


class OutreachSite(Local, Base):
    __tablename__ = "outreach_sites"
    __table_args__ = (unique_id(), UniqueConstraint("hospital_id", "name"))
    name: Mapped[str] = mapped_column(String(120))


class Period:
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    ended_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class DutyCall(Local, Period, Base):
    __tablename__ = "duty_calls"
    __table_args__ = (unique_id(), scoped("doctor_id", "hospital_memberships"),
                      active("uq_open_call"), CheckConstraint("ended_at >= started_at"))
    doctor_id: Mapped[UUID]


class Admission(Local, Period, Base):
    __tablename__ = "admissions"
    __table_args__ = (unique_id(), scoped("patient_id", "patients"),
                      scoped("admitted_by", "hospital_memberships"), scoped("site_id", "outreach_sites"),
                      active("uq_open_admission", "patient_id"), CheckConstraint("ended_at >= started_at"))
    patient_id: Mapped[UUID]
    admitted_by: Mapped[UUID]
    source: Mapped[str] = mapped_column(String(40))
    site_id: Mapped[UUID | None]
    department: Mapped[str | None] = mapped_column(String(160))
    referring_doctor: Mapped[str | None] = mapped_column(String(160))
    referral_reason: Mapped[str | None]
    injury_date: Mapped[date | None]
    mechanism: Mapped[str | None]
    plan: Mapped[dict] = mapped_column(JSON)
    version: Mapped[int] = mapped_column(default=1)


class CallEntry(Local, Base):
    __tablename__ = "call_entries"
    __table_args__ = (scoped("admission_id", "admissions"), scoped("call_id", "duty_calls"),
                      UniqueConstraint("admission_id"))
    call_id: Mapped[UUID]
    admission_id: Mapped[UUID]
    admitted_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))


class Injury(Local, Base):
    __tablename__ = "admission_injuries"
    __table_args__ = (scoped("admission_id", "admissions"),)
    admission_id: Mapped[UUID]
    category: Mapped[str]
    side: Mapped[str]
    fracture_type: Mapped[str | None]
    region: Mapped[str | None]
    diagnosis: Mapped[str | None]
    classification: Mapped[str | None]
    outcome: Mapped[str | None]
    bone: Mapped[str | None]
    position: Mapped[str | None]
    gustilo: Mapped[str | None]


class Stay(Local, Period, Base):
    __tablename__ = "ward_stays"
    __table_args__ = (scoped("admission_id", "admissions"), scoped("cubicle_id", "cubicles"),
                      active("uq_current_stay", "admission_id"), CheckConstraint("ended_at >= started_at"),
                      CheckConstraint("(location = 'Cubicle') = (cubicle_id IS NOT NULL)"))
    admission_id: Mapped[UUID]
    location: Mapped[str]
    cubicle_id: Mapped[UUID | None]
    details: Mapped[str | None]
    primary_discipline: Mapped[str]


class Note(Local, Base):
    __tablename__ = "inpatient_notes"
    __table_args__ = (scoped("admission_id", "admissions"), scoped("author_id", "hospital_memberships"),
                      CheckConstraint("kind IN ('Consultation','Progress')"))
    admission_id: Mapped[UUID]
    author_id: Mapped[UUID]
    kind: Mapped[str]
    body: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Event(Local, Base):
    __tablename__ = "admission_events"
    __table_args__ = (scoped("admission_id", "admissions"), scoped("actor_id", "hospital_memberships"))
    admission_id: Mapped[UUID | None]
    actor_id: Mapped[UUID]
    action: Mapped[str]
    subject_id: Mapped[UUID | None]
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class TheatreEntry(Local, Base):
    """One immutable snapshot per booking decision. Admission versions order the log."""
    __tablename__ = "theatre_entries"
    __table_args__ = (scoped("admission_id", "admissions"), scoped("actor_id", "hospital_memberships"),
                      UniqueConstraint("admission_id", "version"),
                      CheckConstraint("status IN ('Booked','Postponed','Cancelled','Done')"),
                      Index("ix_theatre_booking", "hospital_id", "booking_id", "version"))
    admission_id: Mapped[UUID]
    booking_id: Mapped[UUID]
    actor_id: Mapped[UUID]
    version: Mapped[int]
    status: Mapped[str]
    procedure: Mapped[str]
    scheduled_date: Mapped[date]
    urgency: Mapped[str]
    surgeon: Mapped[str | None]
    consultant: Mapped[str | None]
    details: Mapped[dict] = mapped_column(JSON)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
