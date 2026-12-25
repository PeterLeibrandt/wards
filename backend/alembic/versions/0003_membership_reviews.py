"""Separate rejected applications from suspensions and record decisions."""
from alembic import op
import sqlalchemy as sa

revision = "0003_membership_reviews"
down_revision = "0002_staff_sessions"
branch_labels = None
depends_on = None


def change_status(values):
    op.drop_constraint("ck_membership_status", "hospital_memberships", type_="check")
    op.create_check_constraint("ck_membership_status", "hospital_memberships", values)


def upgrade():
    change_status("status IN ('pending','approved','suspended','rejected')")
    op.create_table(
        "membership_reviews",
        sa.Column("membership_id", sa.Uuid(), primary_key=True),
        sa.Column("hospital_id", sa.Uuid(), nullable=False),
        sa.Column("reviewer_id", sa.Uuid(), nullable=False),
        sa.Column("decision", sa.String(20), nullable=False),
        sa.Column("role", sa.String(20), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("decision IN ('approved','rejected')"),
        sa.CheckConstraint("membership_id <> reviewer_id"),
        *[sa.ForeignKeyConstraint(["hospital_id", key], ["hospital_memberships.hospital_id",
                                                         "hospital_memberships.id"])
          for key in ("membership_id", "reviewer_id")],
    )
    op.execute("""
        CREATE FUNCTION prevent_review_changes() RETURNS trigger LANGUAGE plpgsql AS $$
        BEGIN
            RAISE EXCEPTION 'Membership reviews are append-only';
        END; $$
    """)
    op.execute("""
        CREATE TRIGGER immutable_reviews BEFORE UPDATE OR DELETE OR TRUNCATE ON membership_reviews
        FOR EACH STATEMENT EXECUTE FUNCTION prevent_review_changes()
    """)


def downgrade():
    # Restoring this check fails safely if rejected memberships exist.
    change_status("status IN ('pending','approved','suspended')")
    op.drop_table("membership_reviews")
    op.execute("DROP FUNCTION prevent_review_changes()")
