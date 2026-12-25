from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, String, UniqueConstraint, Uuid, func, text
from sqlalchemy import ForeignKeyConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

# Every grade has the same clinical access. "doctor" is kept for accounts created before grades.
DOCTOR_ROLES = ("doctor", "medical_intern", "medical_officer", "registrar", "consultant")
DOCTOR_ROLES_SQL = ", ".join(f"'{role}'" for role in DOCTOR_ROLES)


class Hospital(Base):
    __tablename__ = "hospitals"

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    timezone: Mapped[str] = mapped_column(String(64), default="Africa/Johannesburg", server_default="Africa/Johannesburg")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, server_default=text("true"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    email: Mapped[str] = mapped_column(String(320), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, server_default=text("true"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class HospitalMembership(Base):
    __tablename__ = "hospital_memberships"
    __table_args__ = (
        UniqueConstraint("hospital_id", "user_id", name="uq_membership_hospital_user"),
        UniqueConstraint("hospital_id", "id", name="uq_membership_hospital_id"),
        CheckConstraint(f"role IN ({DOCTOR_ROLES_SQL}, 'nurse')", name="ck_membership_role"),
        CheckConstraint("status IN ('pending', 'approved', 'suspended', 'rejected')", name="ck_membership_status"),
        CheckConstraint(f"NOT is_admin OR role IN ({DOCTOR_ROLES_SQL})", name="ck_membership_admin_is_doctor"),
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    hospital_id: Mapped[UUID] = mapped_column(ForeignKey("hospitals.id", ondelete="RESTRICT"), nullable=False)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"), nullable=False)
    role: Mapped[str] = mapped_column(String(20), nullable=False)
    is_admin: Mapped[bool] = mapped_column(Boolean, default=False, server_default=text("false"))
    status: Mapped[str] = mapped_column(String(20), default="pending", server_default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class MembershipReview(Base):
    __tablename__ = "membership_reviews"
    __table_args__ = (
        CheckConstraint("decision IN ('approved','rejected')"),
        CheckConstraint("membership_id <> reviewer_id"),
        ForeignKeyConstraint(["hospital_id", "membership_id"],
                             ["hospital_memberships.hospital_id", "hospital_memberships.id"]),
        ForeignKeyConstraint(["hospital_id", "reviewer_id"],
                             ["hospital_memberships.hospital_id", "hospital_memberships.id"]),
    )

    membership_id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    hospital_id: Mapped[UUID] = mapped_column(Uuid)
    reviewer_id: Mapped[UUID] = mapped_column(Uuid)
    decision: Mapped[str] = mapped_column(String(20))
    role: Mapped[str] = mapped_column(String(20))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
