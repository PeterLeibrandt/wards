from alembic import context

from app.core.config import get_settings
from app.db.base import Base
from app.modules.foundation import models  # import registers models
from app.modules.auth.models import StaffSession  # register session metadata
from app.modules.patients.models import Patient, PatientEvent
from app.modules.admissions import models as admission_models

target_metadata = Base.metadata


def get_url():
    settings = get_settings()
    if settings.database_url is None:
        raise RuntimeError("Set DATABASE_URL in backend/.env before running migrations.")
    return settings.database_url.get_secret_value()


def run_migrations_offline():
    context.configure(url=get_url(), target_metadata=target_metadata, literal_binds=True, dialect_opts={"paramstyle": "named"}, compare_type=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    from app.db.session import get_engine

    with get_engine().connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata, compare_type=True)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
