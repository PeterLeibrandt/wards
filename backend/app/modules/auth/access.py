"""Hospital permissions are resolved from live database rows on every request."""
from contextlib import contextmanager
from enum import Enum
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.auth import sessions
from app.modules.foundation.models import DOCTOR_ROLES, Hospital, HospitalMembership, MembershipReview, User


class Permission(Enum):
    STAFF = "staff"
    DOCTOR = "doctor"
    REVIEW = "review"


class Forbidden(Exception):
    pass


class UnknownRequest(Exception):
    pass


class AlreadyReviewed(Exception):
    pass


@contextmanager
def authorized(db: Session, token: str, hospital_id: UUID, permission: Permission):
    with db.begin():
        user, created, stamp = sessions.authenticate(db, token)
        member = db.scalar(
            select(HospitalMembership)
            .join(Hospital, Hospital.id == HospitalMembership.hospital_id)
            .join(User, User.id == HospitalMembership.user_id)
            .where(HospitalMembership.hospital_id == hospital_id,
                   HospitalMembership.user_id == user.id, HospitalMembership.status == "approved",
                   Hospital.is_active.is_(True), User.is_active.is_(True))
            .with_for_update(read=True)
        )
        if not member:
            raise Forbidden
        allowed = {Permission.STAFF}
        if member.role in DOCTOR_ROLES:
            allowed.add(Permission.DOCTOR)
            if member.is_admin:
                allowed.add(Permission.REVIEW)
        if permission not in allowed:
            raise Forbidden
        yield member, sessions.profile(db, user, created, stamp)


def queue(db: Session, hospital_id: UUID):
    rows = db.execute(
        select(HospitalMembership.id, HospitalMembership.role, HospitalMembership.created_at,
               User.name, User.email)
        .join(User, User.id == HospitalMembership.user_id)
        .where(HospitalMembership.hospital_id == hospital_id,
               HospitalMembership.status == "pending", User.is_active.is_(True))
        .order_by(HospitalMembership.created_at, HospitalMembership.id)
    ).mappings()
    return [dict(row) for row in rows]


def review(db: Session, reviewer: HospitalMembership, membership_id: UUID, decision: str):
    target = db.scalar(
        select(HospitalMembership)
        .join(User, User.id == HospitalMembership.user_id)
        .where(HospitalMembership.hospital_id == reviewer.hospital_id,
               HospitalMembership.id == membership_id, User.is_active.is_(True))
        .with_for_update()
    )
    if not target:
        raise UnknownRequest
    if target.user_id == reviewer.user_id or target.is_admin:
        raise Forbidden
    if target.status != "pending":
        raise AlreadyReviewed
    target.status = decision
    db.add(MembershipReview(hospital_id=target.hospital_id, membership_id=target.id,
                            reviewer_id=reviewer.id, role=target.role, decision=decision))
    db.flush()
