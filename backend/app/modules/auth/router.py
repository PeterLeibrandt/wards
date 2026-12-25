from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict
from sqlalchemy import select
from app.modules.foundation.models import Hospital
from app.modules.auth import access
from fastapi import APIRouter, Depends, HTTPException, Request, Response
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.ratelimit import TooManyAttempts, client_address, limiter
from app.db.session import get_session
from app.modules.auth import sessions
from app.modules.auth.registration import HospitalUnavailable, Registration, register

COOKIE = "wards_session"
MINUTE = 60


def limit(*rules):
    try:
        limiter.attempt(*rules)
    except TooManyAttempts as error:
        raise HTTPException(429, "Too many attempts. Try again later.",
                            headers={"Retry-After": str(error.retry_after)}) from None


def browser_guard(request: Request, response: Response):
    response.headers["Cache-Control"] = "no-store"
    # Local development only. Reject cross-origin browser requests, including
    # requests from other ports on the same host. No cross-origin CORS grants.
    origin = request.headers.get("origin")
    if origin and origin != str(request.base_url).rstrip("/"):
        raise HTTPException(403, "Cross-origin request denied")
    if request.headers.get("sec-fetch-site") in {"cross-site", "same-site"}:
        raise HTTPException(403, "Same-origin request required")
    if request.method in {"POST", "PUT", "PATCH", "DELETE"} and not request.url.path.endswith("/register"):
        if request.headers.get("X-Wards-Request") != "1":
            raise HTTPException(403, "Missing request header")


router = APIRouter(prefix="/auth", tags=["staff"], dependencies=[Depends(browser_guard)])
reviews = APIRouter(prefix="/hospitals/{hospital_id}/requests", tags=["membership review"],
                    dependencies=[Depends(browser_guard)])


@router.get("/hospitals")
def registration_options(db: Session = Depends(get_session)):
    with db.begin():
        rows = db.execute(select(Hospital.id, Hospital.name).where(Hospital.is_active.is_(True))
                          .order_by(Hospital.name)).mappings()
        return [dict(row) for row in rows]


class Decision(BaseModel):
    model_config = ConfigDict(extra="forbid")
    decision: Literal["approved", "rejected"]


def review_queue(request: Request, hospital_id: UUID, db: Session,
                 membership_id: UUID | None = None, body: Decision | None = None):
    try:
        token = request.cookies.get(COOKIE, "")
        with access.authorized(db, token, hospital_id, access.Permission.REVIEW) as (member, account):
            if membership_id is not None and body is not None:
                access.review(db, member, membership_id, body.decision)
            return {"account": account, "pending": access.queue(db, hospital_id)}
    except sessions.AuthenticationFailed:
        raise HTTPException(401, "Sign in required") from None
    except access.Forbidden:
        raise HTTPException(403, "Hospital administrator required") from None
    except access.UnknownRequest:
        raise HTTPException(404, "Request unavailable") from None
    except access.AlreadyReviewed:
        raise HTTPException(409, "Request already reviewed") from None


@reviews.get("")
def pending(request: Request, hospital_id: UUID, db: Session = Depends(get_session)):
    return review_queue(request, hospital_id, db)


@reviews.post("/{membership_id}")
def decide(request: Request, hospital_id: UUID, membership_id: UUID, body: Decision,
           db: Session = Depends(get_session)):
    return review_queue(request, hospital_id, db, membership_id, body)


@router.post("/login")
def login(credentials: sessions.Login, request: Request, response: Response,
          db: Session = Depends(get_session)):
    address, email = client_address(request), credentials.email.lower()
    pair, visitor, target = ("login", address, email), ("login-ip", address), ("login-email", email)
    # Counted before the password check so parallel guesses cannot slip through.
    # The account-wide limit is high so that it is hard to lock out the real owner.
    limit((pair, 5, 15 * MINUTE), (visitor, 30, 15 * MINUTE), (target, 100, 15 * MINUTE))
    try:
        token, account = sessions.login(db, credentials, request.cookies.get(COOKIE, ""))
    except sessions.AuthenticationFailed:
        raise HTTPException(401, "Invalid email or password") from None
    limiter.clear(pair)
    limiter.refund(visitor, target)
    response.set_cookie(COOKIE, token, httponly=True, samesite="strict",
                        secure=request.url.scheme == "https", path="/api")
    return account


@router.get("/me")
def me(request: Request, db: Session = Depends(get_session)):
    try:
        return sessions.current_profile(db, request.cookies.get(COOKIE, ""))
    except sessions.AuthenticationFailed:
        raise HTTPException(401, "Sign in required") from None


@router.post("/logout", status_code=204)
def logout(request: Request, response: Response, db: Session = Depends(get_session)):
    with db.begin():
        sessions.revoke(db, request.cookies.get(COOKIE, ""))
    response.delete_cookie(COOKIE, path="/api", httponly=True, samesite="strict",
                           secure=request.url.scheme == "https")


@router.post("/register", status_code=202)
def request_membership(request: Registration, http: Request, db: Session = Depends(get_session)):
    limit((("register", client_address(http)), 10, 60 * MINUTE))
    try:
        register(db, request)
    except HospitalUnavailable:
        raise HTTPException(404, "Hospital unavailable") from None
    except IntegrityError as error:
        # Never attach a membership to an existing account without authentication.
        # Return the same response for duplicate emails to avoid revealing accounts.
        if (getattr(error.orig, "sqlstate", None) != "23505"
                and str(error.orig) != "UNIQUE constraint failed: users.email"):
            raise
    return {"message": "New registrations require hospital administrator approval."}
