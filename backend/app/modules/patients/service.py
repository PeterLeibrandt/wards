from datetime import date, datetime, timedelta, timezone
from typing import Literal
from uuid import UUID

from fastapi import HTTPException
from pydantic import BaseModel, ConfigDict, Field, model_validator
from sqlalchemy import and_, func, or_, select
from sqlalchemy.orm import Session

from app.modules.patients.models import Patient, PatientEvent


class Data(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Demographics(Data):
    identity_status: Literal["known", "unknown"]
    first_name: str | None = Field(None, min_length=1, max_length=160)
    surname: str | None = Field(None, min_length=1, max_length=160)
    national_id: str | None = Field(None, pattern=r"^[0-9]{13}$")
    passport_number: str | None = Field(None, min_length=1, max_length=64)
    date_of_birth: date | None = None
    estimated_age: int | None = Field(None, ge=0, le=130)
    sex: Literal["female", "male", "other"] | None = None
    contact_number: str | None = Field(None, max_length=40)
    address: str | None = Field(None, max_length=500)
    kin_name: str | None = Field(None, max_length=160)
    kin_contact: str | None = Field(None, max_length=40)
    reviewed_matches: bool = False

    @model_validator(mode="after")
    def validate_identity(self):
        if self.identity_status == "known" and not (self.first_name or self.surname):
            raise ValueError("Enter a name or select unknown")
        if self.identity_status == "unknown" and any(
            (self.first_name, self.surname, self.national_id, self.passport_number)
        ):
            raise ValueError("Change identity status before adding identifiers")
        if self.date_of_birth and (self.estimated_age is not None or
                                   self.date_of_birth > datetime.now(timezone(timedelta(hours=2))).date()):
            raise ValueError("Invalid date of birth or conflicting age")
        return self


class Create(Demographics):
    file_number: str = Field(pattern=r"^[0-9]{2}/[0-9]+$", max_length=40)


class Edit(Demographics):
    version: int = Field(ge=1)


class Search(Data):
    query: str = Field(min_length=1, max_length=320)


def summary(p):
    return dict(id=p.id, file_number=p.file_number, first_name=p.first_name,
                surname=p.surname, identity_status=p.identity_status, date_of_birth=p.date_of_birth)


def card(p):
    return {**summary(p), "version": p.version,
            **{key: getattr(p, key) for key in Demographics.model_fields if key != "reviewed_matches"}}


def record(db, member, action, patient=None):
    db.add(PatientEvent(hospital_id=member.hospital_id, actor_id=member.id, action=action,
                        patient_id=patient.id if patient else None,
                        version=patient.version if patient else None))


def search(db, member, query):
    # Match all name tokens in either order. Treat SQL wildcard characters literally.
    name = func.coalesce(Patient.first_name, "") + " " + func.coalesce(Patient.surname, "")
    terms = query.split()
    if len(terms) > 12:
        raise HTTPException(422, "Use a shorter search")
    matches = or_(Patient.file_number == query, Patient.national_id == query,
                  and_(*(name.icontains(word, autoescape=True) for word in terms)))
    rows = db.scalars(select(Patient).where(Patient.hospital_id == member.hospital_id, matches)
                      .order_by(Patient.surname, Patient.first_name, Patient.id).limit(51)).all()
    record(db, member, "search")
    return {"results": [summary(row) for row in rows[:50]], "more": len(rows) > 50}


def find(db, member, patient_id, lock=False):
    stmt = select(Patient).where(Patient.hospital_id == member.hospital_id, Patient.id == patient_id)
    patient = db.scalar(stmt.with_for_update() if lock else stmt)
    if not patient:
        raise HTTPException(404, "Patient unavailable")
    return patient


def save(db: Session, member, data: Create | Edit, patient_id: UUID | None = None):
    scoped = select(Patient).where(Patient.hospital_id == member.hospital_id)
    if patient_id is None:
        if db.scalar(scoped.where(Patient.file_number == data.file_number)):
            raise HTTPException(409, "File number already registered. Search for the existing card.")
        patient = Patient(hospital_id=member.hospital_id, file_number=data.file_number, version=1)
        action = "registered"
    else:
        patient = find(db, member, patient_id, lock=True)
        if patient.version != data.version:
            raise HTTPException(409, "Card changed. Reopen it before editing.")
        scoped = scoped.where(Patient.id != patient_id)
        action = "identified" if (patient.identity_status == "unknown" and
                                  data.identity_status == "known") else "updated"
        patient.version += 1

    checks = []
    if data.national_id:
        checks.append(Patient.national_id == data.national_id)
    if data.first_name and data.surname and data.date_of_birth:
        checks.append(and_(func.lower(Patient.first_name) == data.first_name.lower(),
                           func.lower(Patient.surname) == data.surname.lower(),
                           Patient.date_of_birth == data.date_of_birth))
    if checks and not data.reviewed_matches:
        possible = db.scalars(scoped.where(or_(*checks)).limit(5)).all()
        if possible:
            raise HTTPException(409, {"matches": [
                {"file_number": row.file_number, "first_name": row.first_name, "surname": row.surname}
                for row in possible
            ]}, headers={"Cache-Control": "no-store"})
    for key, value in data.model_dump(exclude={"version", "file_number", "reviewed_matches"}).items():
        setattr(patient, key, value)
    db.add(patient)
    db.flush()
    record(db, member, action, patient)
    return card(patient)
