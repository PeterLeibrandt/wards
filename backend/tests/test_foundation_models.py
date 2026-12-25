import unittest

from sqlalchemy import create_engine, event
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.base import Base
from app.modules.foundation.models import Hospital, HospitalMembership, User


class FoundationConstraints(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine("sqlite:///:memory:")

        @event.listens_for(self.engine, "connect")
        def enable_foreign_keys(connection, _record):
            connection.execute("PRAGMA foreign_keys=ON")

        Base.metadata.create_all(self.engine)
        self.session = Session(self.engine)
        self.hospital = Hospital(name="Fictional hospital")
        self.user = User(name="Fictional staff", email="demo@example.invalid", password_hash="unusable-test-value")
        self.session.add_all([self.hospital, self.user])
        self.session.commit()

    def tearDown(self):
        self.session.close()
        self.engine.dispose()

    def create_membership(self, role="doctor", is_admin=False):
        return HospitalMembership(hospital_id=self.hospital.id, user_id=self.user.id, role=role, is_admin=is_admin)

    def test_hospital_membership_unique(self):
        self.session.add(self.create_membership())
        self.session.commit()
        self.session.add(self.create_membership())
        with self.assertRaises(IntegrityError):
            self.session.commit()
        self.session.rollback()

    def test_admin_must_be_doctor(self):
        self.session.add(self.create_membership(role="nurse", is_admin=True))
        with self.assertRaises(IntegrityError):
            self.session.commit()
        self.session.rollback()

    def test_membership_starts_pending(self):
        membership = self.create_membership()
        self.session.add(membership)
        self.session.commit()
        self.assertEqual(membership.status, "pending")


if __name__ == "__main__":
    unittest.main()
