"""Structured fracture details and theatre history."""
from alembic import op
import sqlalchemy as sa

revision = "0007_theatre"
down_revision = "0006_doctor_grades"
branch_labels = None
depends_on = None


def upgrade():
    for field in ("bone", "position", "gustilo"):
        op.add_column("admission_injuries", sa.Column(field, sa.String()))
    op.create_table(
        "theatre_entries",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("hospital_id", sa.Uuid(), sa.ForeignKey("hospitals.id"), nullable=False),
        sa.Column("admission_id", sa.Uuid(), nullable=False),
        sa.Column("actor_id", sa.Uuid(), nullable=False),
        sa.Column("booking_id", sa.Uuid(), nullable=False),
        sa.Column("version", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("procedure", sa.String(), nullable=False),
        sa.Column("scheduled_date", sa.Date(), nullable=False),
        sa.Column("urgency", sa.String(), nullable=False),
        sa.Column("surgeon", sa.String()),
        sa.Column("consultant", sa.String()),
        sa.Column("details", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.ForeignKeyConstraint(["hospital_id", "admission_id"], ["admissions.hospital_id", "admissions.id"]),
        sa.ForeignKeyConstraint(["hospital_id", "actor_id"],
                                ["hospital_memberships.hospital_id", "hospital_memberships.id"]),
        sa.UniqueConstraint("admission_id", "version"),
        sa.CheckConstraint("status IN ('Booked','Postponed','Cancelled','Done')"),
    )
    op.create_index("ix_theatre_booking", "theatre_entries", ["hospital_id", "booking_id", "version"])
    op.execute("""
        CREATE FUNCTION prevent_theatre_changes() RETURNS trigger LANGUAGE plpgsql AS $$
        BEGIN
            RAISE EXCEPTION 'Theatre history is append-only';
        END; $$
    """)
    op.execute("""
        CREATE TRIGGER immutable_theatre BEFORE UPDATE OR DELETE OR TRUNCATE ON theatre_entries
        FOR EACH STATEMENT EXECUTE FUNCTION prevent_theatre_changes()
    """)


def downgrade():
    op.drop_table("theatre_entries")
    op.execute("DROP FUNCTION prevent_theatre_changes()")
    for field in ("gustilo", "position", "bone"):
        op.drop_column("admission_injuries", field)
