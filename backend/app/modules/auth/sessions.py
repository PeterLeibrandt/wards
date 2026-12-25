from datetime import datetime, timedelta, timezone
from hashlib import sha256
from secrets import token_urlsafe

from argon2.exceptions import InvalidHashError, VerificationError
from pydantic import BaseModel, ConfigDict, EmailStr, Field, SecretStr
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.modules.auth.models import StaffSession
from app.modules.auth.registration import hasher
from app.modules.foundation.models import Hospital, HospitalMembership, User

IDLE_LIMIT = timedelta(minutes=15)
MAX_AGE = timedelta(hours=12)
DUMMY_HASH = hasher.hash(token_urlsafe(32))


class Login(BaseModel):
    model_config = ConfigDict(extra="forbid")
    email: EmailStr
    password: SecretStr = Field(min_length=1, max_length=128)


class AuthenticationFailed(Exception):
    pass


def now():
    return datetime.now(timezone.utc)


def digest(token: str) -> str:
    return sha256(token.encode()).hexdigest()


def revoke(db: Session, token: str):
    if token:
        db.execute(update(StaffSession).where(
            StaffSession.token_hash == digest(token), StaffSession.revoked_at.is_(None)
        ).values(revoked_at=now()))


def profile(db: Session, user: User, created: datetime, seen: datetime):
    memberships = db.execute(
        select(Hospital.id.label("hospital_id"), Hospital.name, HospitalMembership.role,
               HospitalMembership.is_admin)
        .join(HospitalMembership, Hospital.id == HospitalMembership.hospital_id)
        .where(HospitalMembership.user_id == user.id, HospitalMembership.status == "approved",
               Hospital.is_active.is_(True))
        .order_by(Hospital.name)
    ).mappings().all()
    requests = db.execute(
        select(Hospital.id.label("hospital_id"), Hospital.name, HospitalMembership.role,
               HospitalMembership.status)
        .join(HospitalMembership, Hospital.id == HospitalMembership.hospital_id)
        .where(HospitalMembership.user_id == user.id, HospitalMembership.status != "approved",
               Hospital.is_active.is_(True))
        .order_by(Hospital.name)
    ).mappings().all()
    remaining = min(IDLE_LIMIT, created + MAX_AGE - seen)
    return {"id": user.id, "name": user.name, "email": user.email,
            "memberships": [dict(row) for row in memberships],
            "requests": [dict(row) for row in requests],
            "expires_in": int(remaining.total_seconds())}


def login(db: Session, credentials: Login, previous: str):
    with db.begin():
        user = db.scalar(select(User).where(User.email == credentials.email.lower()))
        try:
            hasher.verify(user.password_hash if user else DUMMY_HASH,
                          credentials.password.get_secret_value())
        except (VerificationError, InvalidHashError):
            raise AuthenticationFailed from None
        if not user or not user.is_active:
            raise AuthenticationFailed
        revoke(db, previous)
        token = token_urlsafe(32)
        stamp = now()
        db.add(StaffSession(token_hash=digest(token), user_id=user.id,
                            created_at=stamp, last_seen_at=stamp))
        return token, profile(db, user, stamp, stamp)


def authenticate(db: Session, token: str):
    if not token:
        raise AuthenticationFailed
    entry = db.get(StaffSession, digest(token), with_for_update=True)
    if not entry or entry.revoked_at:
        raise AuthenticationFailed
    stamp = now()
    # SQLite test databases return naive UTC values.
    created = entry.created_at.replace(tzinfo=timezone.utc)
    last_seen = entry.last_seen_at.replace(tzinfo=timezone.utc)
    if stamp >= min(created + MAX_AGE, last_seen + IDLE_LIMIT):
        raise AuthenticationFailed
    user = db.get(User, entry.user_id)
    if not user or not user.is_active:
        raise AuthenticationFailed
    entry.last_seen_at = stamp
    return user, created, stamp


def current_profile(db: Session, token: str):
    with db.begin():
        return profile(db, *authenticate(db, token))
