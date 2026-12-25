from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Body, Depends, HTTPException, Request
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.modules.auth.router import browser_guard
from app.modules.patients.router import doctor
from . import schemas, theatre
from .models import Cubicle, OutreachSite, Ward
from .service import Unit

router = APIRouter(prefix="/hospitals/{hospital_id}", tags=["unit operations"],
                   dependencies=[Depends(browser_guard)])


def authorized_unit(request: Request, hospital_id: UUID, db: Session = Depends(get_session)):
    try:
        with doctor(request, hospital_id, db) as (member, account):
            yield Unit(db, member), account
    except IntegrityError as exc:
        if getattr(exc.orig, "sqlstate", None) == "23505" or "UNIQUE constraint" in str(exc.orig):
            raise HTTPException(409, "Duplicate entry. Refresh and check the current record.") from None
        raise


Context = Annotated[tuple[Unit, dict], Depends(authorized_unit, scope="function")]


@router.get("/ward-board")
def board(context: Context):
    unit, account = context
    return {"account": account, **unit.read()}


@router.get("/patients/{patient_id}/admissions")
def history(context: Context, patient_id: UUID):
    unit, account = context
    return {"account": account, **unit.read(patient_id=patient_id)}


@router.get("/calls/{call_id}")
def call_log(context: Context, call_id: UUID):
    unit, account = context
    return {"account": account, **unit.read(call_id=call_id)}


@router.get("/wards")
def settings(context: Context):
    unit, account = context
    return {"account": account, **unit.settings()}


@router.post("/wards")
def new_ward(context: Context, body: schemas.Named):
    unit, account = context
    return {"account": account, "id": unit.configure(Ward, body.name)}


@router.post("/wards/{ward_id}/cubicles")
def new_cubicle(context: Context, ward_id: UUID, body: schemas.Named):
    unit, account = context
    return {"account": account, "id": unit.configure(Cubicle, body.name, ward_id)}


@router.post("/outreach-sites")
def new_site(context: Context, body: schemas.Named):
    unit, account = context
    return {"account": account, "id": unit.configure(OutreachSite, body.name)}


@router.post("/calls")
def open_call(context: Context):
    unit, account = context
    return {"account": account, "id": unit.change_call()}


@router.post("/calls/{call_id}/close")
def close_call(context: Context, call_id: UUID):
    unit, account = context
    return {"account": account, "id": unit.change_call(call_id)}


@router.post("/patients/{patient_id}/admissions")
def admit(context: Context, patient_id: UUID, body: schemas.Admit):
    unit, account = context
    return {"account": account, "id": unit.admit(patient_id, body)}


@router.post("/admissions/{admission_id}/moves")
def move(context: Context, admission_id: UUID, body: schemas.Move):
    unit, account = context
    return {"account": account, "id": unit.change(admission_id, body, "move")}


@router.post("/admissions/{admission_id}/close")
def discharge(context: Context, admission_id: UUID, body: schemas.Version):
    unit, account = context
    return {"account": account, "id": unit.change(admission_id, body, "discharge")}


@router.post("/admissions/{admission_id}/notes")
def note(context: Context, admission_id: UUID, body: schemas.NewNote):
    unit, account = context
    return {"account": account, "id": unit.change(admission_id, body, "note")}


@router.post("/admissions/{admission_id}/plan")
def plan(context: Context, admission_id: UUID, body: schemas.ChangePlan):
    unit, account = context
    return {"account": account, "id": unit.change(admission_id, body, "plan")}


@router.post("/admissions/{admission_id}/injuries/{injury_id}/study")
def study(context: Context, admission_id: UUID, injury_id: UUID, body: schemas.Research):
    unit, account = context
    return {"account": account, "id": unit.change(admission_id, body, "study", injury_id)}


@router.post("/admissions/{admission_id}/injuries")
def add_diagnosis(context: Context, admission_id: UUID, body: schemas.InjuryChange):
    unit, account = context
    return {"account": account, "id": unit.change(admission_id, body, "diagnosis")}


@router.put("/admissions/{admission_id}/injuries/{injury_id}")
def edit_diagnosis(context: Context, admission_id: UUID, injury_id: UUID, body: schemas.InjuryChange):
    unit, account = context
    return {"account": account, "id": unit.change(admission_id, body, "diagnosis", injury_id)}


@router.post("/admissions/{admission_id}/theatre", status_code=201)
def book(context: Context, admission_id: UUID, body: theatre.Book):
    unit, account = context
    return {"account": account, "id": theatre.record(unit, admission_id, body)}


@router.post("/admissions/{admission_id}/theatre/{booking_id}")
def decide(context: Context, admission_id: UUID, booking_id: UUID,
           body: Annotated[theatre.Reschedule | theatre.Defer | theatre.Complete, Body(discriminator="action")]):
    unit, account = context
    return {"account": account, "id": theatre.record(unit, admission_id, body, booking_id)}

