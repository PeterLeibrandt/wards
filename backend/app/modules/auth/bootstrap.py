"""Create the first administrator in an empty database.

Local:   python -m app.modules.auth.bootstrap
Hosted:  python -m app.modules.auth.bootstrap --hosted
"""
import argparse
from getpass import getpass

from pydantic import SecretStr, ValidationError
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.exc import ArgumentError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.config import Settings
from app.db.session import get_engine
from app.modules.auth.registration import Account, bootstrap

LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}
DEMO_EMAIL = "admin@example.org"


def hosted_url(value: str):
    """Validate a pasted database URL and force an encrypted connection."""
    try:
        url = make_url(Settings.use_psycopg(SecretStr(value.strip())).get_secret_value())
    except (ArgumentError, ValueError):
        raise SystemExit("That is not a valid database URL.") from None
    if url.drivername != "postgresql+psycopg" or not url.host or not url.database:
        raise SystemExit("Use the full PostgreSQL URL from your hosting provider.")
    if url.host in LOCAL_HOSTS:
        raise SystemExit("That is a local database. Run this without --hosted.")
    if "." not in url.host:
        raise SystemExit("That is the internal URL. Use the external database URL.")
    if url.query.get("sslmode") not in {"verify-ca", "verify-full"}:
        url = url.update_query_dict({"sslmode": "require"})
    return url


def hosted_target():
    # Prompted rather than passed as an argument, so it stays out of shell history.
    url = hosted_url(getpass("External database URL (hidden): "))
    print(f"Target: database {url.database} on {url.host}")
    if input("Type the database name to continue: ").strip() != url.database:
        raise SystemExit("Cancelled. Nothing changed.")
    email = input(f"Administrator email [{DEMO_EMAIL}]: ").strip() or DEMO_EMAIL
    return create_engine(url, connect_args={"connect_timeout": 15}), email


def local_target():
    engine = get_engine()
    if engine.url.host not in LOCAL_HOSTS or engine.url.database != "wards_dev":
        raise SystemExit("Only local wards_dev is supported. For a hosted database use --hosted.")
    return engine, DEMO_EMAIL


def main(argv=None):
    parser = argparse.ArgumentParser(description="Create the first administrator in an empty database.")
    parser.add_argument("--hosted", action="store_true", help="prompt for a hosted database URL")
    engine, email = hosted_target() if parser.parse_args(argv).hosted else local_target()
    password = getpass("Demo admin password (15-128 characters): ")
    if password != getpass("Confirm password: "):
        raise SystemExit("Passwords differ.")
    try:
        account = Account(name="Demo Administrator", email=email, password=password)
    except ValidationError:
        raise SystemExit("Use a valid email and a password of 15-128 characters.") from None
    try:
        with Session(engine) as db:
            hospital_id = bootstrap(db, account)
    except ValueError as error:
        raise SystemExit(str(error)) from None
    except SQLAlchemyError as error:
        # Driver messages can include connection details.
        raise SystemExit(f"Database error ({type(error).__name__}). Check the URL and that "
                         "migrations have run.") from None
    print(f"Created {account.email} for Demo Orthopaedic Hospital ({hospital_id}).")


if __name__ == "__main__":
    main()
