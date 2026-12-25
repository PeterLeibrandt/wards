from contextlib import contextmanager
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.modules.auth import access, sessions
from app.modules.auth.router import COOKIE, browser_guard
from app.modules.patients import service

router = APIRouter(prefix="/hospitals/{hospital_id}/patients", tags=["patients"],
                   dependencies=[Depends(browser_guard)])


@contextmanager
def doctor(request: Request, hospital_id: UUID, db: Session):
    try:
        token = request.cookies.get(COOKIE, "")
        with access.authorized(db, token, hospital_id, access.Permission.DOCTOR) as context:
            yield context
    except sessions.AuthenticationFailed:
        raise HTTPException(401, "Sign in required") from None
    except access.Forbidden:
        raise HTTPException(403, "Approved doctor membership required") from None
    except IntegrityError as error:
        constraint = getattr(getattr(error.orig, "diag", None), "constraint_name", None)
        if constraint == "uq_patient_file" or "patients.hospital_id, patients.file_number" in str(error.orig):
            raise HTTPException(409, "File number already registered. Search for the existing card.") from None
        raise


@router.post("/search")
def search(request: Request, hospital_id: UUID, body: service.Search, db: Session = Depends(get_session)):
    with doctor(request, hospital_id, db) as (member, account):
        return {"account": account, **service.search(db, member, body.query)}


@router.post("", status_code=201)
def register(request: Request, hospital_id: UUID, body: service.Create, db: Session = Depends(get_session)):
    with doctor(request, hospital_id, db) as (member, account):
        return {"account": account, "patient": service.save(db, member, body)}


@router.get("/{patient_id}")
def read(request: Request, hospital_id: UUID, patient_id: UUID, db: Session = Depends(get_session)):
    with doctor(request, hospital_id, db) as (member, account):
        patient = service.find(db, member, patient_id)
        service.record(db, member, "viewed", patient)
        return {"account": account, "patient": service.card(patient)}


@router.put("/{patient_id}")
def edit(request: Request, hospital_id: UUID, patient_id: UUID, body: service.Edit,
         db: Session = Depends(get_session)):
    with doctor(request, hospital_id, db) as (member, account):
        return {"account": account, "patient": service.save(db, member, body, patient_id)}
