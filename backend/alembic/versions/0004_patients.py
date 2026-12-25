"""Hospital file numbers, demographics and patient access history."""
from alembic import op
import sqlalchemy as sa

revision = "0004_patients"
down_revision = "0003_membership_reviews"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "patients",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("hospital_id", sa.Uuid(), sa.ForeignKey("hospitals.id"), nullable=False),
        sa.Column("file_number", sa.String(40), nullable=False),
        sa.Column("identity_status", sa.String(12), nullable=False),
        sa.Column("first_name", sa.String(160)),
        sa.Column("surname", sa.String(160)),
        sa.Column("national_id", sa.String(13)),
        sa.Column("passport_number", sa.String(64)),
        sa.Column("date_of_birth", sa.Date()),
        sa.Column("estimated_age", sa.Integer()),
        sa.Column("sex", sa.String(16)),
        sa.Column("contact_number", sa.String(40)),
        sa.Column("address", sa.String(500)),
        sa.Column("kin_name", sa.String(160)),
        sa.Column("kin_contact", sa.String(40)),
        sa.Column("version", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint("hospital_id", "file_number", name="uq_patient_file"),
        sa.UniqueConstraint("hospital_id", "id", name="uq_patient_hospital_id"),
        sa.CheckConstraint("identity_status IN ('known', 'unknown')"),
        sa.CheckConstraint("estimated_age BETWEEN 0 AND 130"),
        sa.CheckConstraint("date_of_birth IS NULL OR estimated_age IS NULL"),
    )
    op.create_index("ix_patient_national_id", "patients", ["hospital_id", "national_id"])
    op.create_table(
        "patient_events",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("hospital_id", sa.Uuid(), nullable=False),
        sa.Column("patient_id", sa.Uuid()),
        sa.Column("actor_id", sa.Uuid(), nullable=False),
        sa.Column("action", sa.String(32), nullable=False),
        sa.Column("version", sa.Integer()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["hospital_id", "patient_id"], ["patients.hospital_id", "patients.id"]),
        sa.ForeignKeyConstraint(["hospital_id", "actor_id"],
                                ["hospital_memberships.hospital_id", "hospital_memberships.id"]),
    )
    op.execute("""
        CREATE FUNCTION prevent_patient_event_changes() RETURNS trigger LANGUAGE plpgsql AS $$
        BEGIN
            RAISE EXCEPTION 'Patient events are append-only';
        END; $$
    """)
    op.execute("""
        CREATE TRIGGER immutable_patient_events BEFORE UPDATE OR DELETE OR TRUNCATE ON patient_events
        FOR EACH STATEMENT EXECUTE FUNCTION prevent_patient_event_changes()
    """)


def downgrade():
    op.drop_table("patient_events")
    op.execute("DROP FUNCTION prevent_patient_event_changes()")
    op.drop_table("patients")
