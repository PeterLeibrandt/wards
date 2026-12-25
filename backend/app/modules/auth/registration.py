from typing import Literal
from uuid import UUID

from argon2 import PasswordHasher
from pydantic import BaseModel, ConfigDict, EmailStr, Field, SecretStr, field_validator
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.foundation.models import Hospital, HospitalMembership, User

hasher = PasswordHasher()


class Account(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1, max_length=160)
    email: EmailStr
    password: SecretStr = Field(min_length=15, max_length=128)

    @field_validator("name")
    @classmethod
    def clean_name(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Name required")
        return value.strip()

    def new_user(self) -> User:
        return User(name=self.name, email=self.email.lower(),
                    password_hash=hasher.hash(self.password.get_secret_value()))


class Registration(Account):
    hospital_id: UUID
    role: Literal["medical_intern", "medical_officer", "registrar", "consultant", "nurse"]


class HospitalUnavailable(Exception):
    pass


def register(db: Session, request: Registration) -> None:
    with db.begin():
        hospital = db.get(Hospital, request.hospital_id)
        if not hospital or not hospital.is_active:
            raise HospitalUnavailable
        user = request.new_user()
        db.add(user)
        db.flush()
        db.add(HospitalMembership(hospital_id=hospital.id, user_id=user.id,
                                  role=request.role, status="pending", is_admin=False))


def bootstrap(db: Session, account: Account) -> UUID:
    with db.begin():
        if db.get_bind().dialect.name == "postgresql":
            from sqlalchemy import text
            db.execute(text("LOCK TABLE hospitals, users IN SHARE ROW EXCLUSIVE MODE"))
        if db.scalar(select(Hospital.id).limit(1)) or db.scalar(select(User.id).limit(1)):
            raise ValueError("Bootstrap requires an empty installation.")
        hospital = Hospital(name="Demo Orthopaedic Hospital")
        user = account.new_user()
        db.add_all([hospital, user])
        db.flush()
        db.add(HospitalMembership(hospital_id=hospital.id, user_id=user.id,
                                  role="doctor", status="approved", is_admin=True))
        return hospital.id
