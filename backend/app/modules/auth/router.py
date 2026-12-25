from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.modules.auth.registration import HospitalUnavailable, Registration, register

router = APIRouter(prefix="/auth", tags=["staff"])


@router.post("/register", status_code=202)
def request_membership(request: Registration, db: Session = Depends(get_session)):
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
