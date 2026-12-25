"""Doctor grades for staff memberships.

Revision ID: 0006_doctor_grades
Revises: 0005_admissions
"""
from alembic import op

revision = "0006_doctor_grades"
down_revision = "0005_admissions"
branch_labels = None
depends_on = None

GRADES = "'medical_intern', 'medical_officer', 'registrar', 'consultant'"


def replace_checks(doctors):
    op.drop_constraint("ck_membership_role", "hospital_memberships", type_="check")
    op.drop_constraint("ck_membership_admin_is_doctor", "hospital_memberships", type_="check")
    op.create_check_constraint("ck_membership_role", "hospital_memberships",
                               f"role IN ({doctors}, 'nurse')")
    op.create_check_constraint("ck_membership_admin_is_doctor", "hospital_memberships",
                               f"NOT is_admin OR role IN ({doctors})")


def upgrade():
    replace_checks(f"'doctor', {GRADES}")


def downgrade():
    # Grades cannot be represented in the earlier schema.
    op.execute(f"UPDATE hospital_memberships SET role = 'doctor' WHERE role IN ({GRADES})")
    replace_checks("'doctor'")
