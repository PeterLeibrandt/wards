from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from app.core.config import get_settings
from app.modules.auth.router import reviews, router as auth_router
from app.modules.patients.router import router as patient_router
from app.modules.admissions.router import router as admissions_router

router = APIRouter(prefix="/api/v1")
router.include_router(auth_router)
router.include_router(reviews)
router.include_router(patient_router)
router.include_router(admissions_router)


@router.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "wards-api"}


@router.get("/ready", tags=["system"], responses={503: {"description": "Database unavailable"}})
def ready():
    # A liveness check should work even before local PostgreSQL is configured.
    if get_settings().database_url is None:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "not_ready", "database": "not_configured"},
        )
    try:
        from sqlalchemy.exc import SQLAlchemyError
        from app.db.session import check_database

        try:
            check_database()
        except (SQLAlchemyError, RuntimeError, ValueError):
            return JSONResponse(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                content={"status": "not_ready", "database": "unavailable"},
            )
    except ImportError:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "not_ready", "database": "driver_unavailable"},
        )
    return {"status": "ready", "database": "connected"}
