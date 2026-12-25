from datetime import date, datetime
from uuid import UUID, uuid4

from sqlalchemy import (CheckConstraint, DateTime, ForeignKey, ForeignKeyConstraint,
                        Index, String, UniqueConstraint, Uuid, func)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Patient(Base):
    __tablename__ = "patients"
    __table_args__ = (
        UniqueConstraint("hospital_id", "file_number", name="uq_patient_file"),
        UniqueConstraint("hospital_id", "id", name="uq_patient_hospital_id"),
        Index("ix_patient_national_id", "hospital_id", "national_id"),
        CheckConstraint("identity_status IN ('known', 'unknown')"),
        CheckConstraint("estimated_age BETWEEN 0 AND 130"),
        CheckConstraint("date_of_birth IS NULL OR estimated_age IS NULL"),
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    hospital_id: Mapped[UUID] = mapped_column(ForeignKey("hospitals.id"))
    file_number: Mapped[str] = mapped_column(String(40))
    identity_status: Mapped[str] = mapped_column(String(12))
    first_name: Mapped[str | None] = mapped_column(String(160))
    surname: Mapped[str | None] = mapped_column(String(160))
    national_id: Mapped[str | None] = mapped_column(String(13))
    passport_number: Mapped[str | None] = mapped_column(String(64))
    date_of_birth: Mapped[date | None]
    estimated_age: Mapped[int | None]
    sex: Mapped[str | None] = mapped_column(String(16))
    contact_number: Mapped[str | None] = mapped_column(String(40))
    address: Mapped[str | None] = mapped_column(String(500))
    kin_name: Mapped[str | None] = mapped_column(String(160))
    kin_contact: Mapped[str | None] = mapped_column(String(40))
    version: Mapped[int] = mapped_column(default=1)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class PatientEvent(Base):
    __tablename__ = "patient_events"
    __table_args__ = (
        ForeignKeyConstraint(["hospital_id", "patient_id"], ["patients.hospital_id", "patients.id"]),
        ForeignKeyConstraint(["hospital_id", "actor_id"],
                             ["hospital_memberships.hospital_id", "hospital_memberships.id"]),
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    hospital_id: Mapped[UUID] = mapped_column(Uuid)
    patient_id: Mapped[UUID | None] = mapped_column(Uuid)
    actor_id: Mapped[UUID] = mapped_column(Uuid)
    action: Mapped[str] = mapped_column(String(32))
    version: Mapped[int | None]
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
