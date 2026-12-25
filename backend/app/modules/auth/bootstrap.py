from getpass import getpass

from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.db.session import get_engine
from app.modules.auth.registration import Account, bootstrap


def main():
    engine = get_engine()
    if engine.url.host not in {"localhost", "127.0.0.1", "::1"} or engine.url.database != "wards_dev":
        raise SystemExit("Only local wards_dev is supported.")
    password = getpass("Demo admin password (15-128 characters): ")
    if password != getpass("Confirm password: "):
        raise SystemExit("Passwords differ.")
    try:
        account = Account(name="Demo Administrator", email="admin@example.org", password=password)
    except ValidationError:
        raise SystemExit("Use a password of 15-128 characters.") from None
    with Session(engine) as db:
        try:
            hospital_id = bootstrap(db, account)
        except ValueError as error:
            raise SystemExit(str(error)) from None
    print(f"Created {account.email} for Demo Orthopaedic Hospital ({hospital_id}).")


if __name__ == "__main__":
    main()
