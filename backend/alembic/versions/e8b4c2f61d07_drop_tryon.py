"""drop tryon_renders and the try-on model settings

Revision ID: e8b4c2f61d07
Revises: d5f1a9b73e20
Create Date: 2026-12-15 12:00:00.000000

The virtual try-on moved to its own repository, so its render table and the owner's model
settings (`setting.tryon_gender`, `setting.tryon_skin_tone`) go. Renders were a cache: dropping
them loses no wardrobe data. Downgrade recreates both empty, with the original defaults.
"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
import sqlmodel

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "e8b4c2f61d07"
down_revision: str | None = "d5f1a9b73e20"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    with op.batch_alter_table("setting", schema=None) as batch_op:
        batch_op.drop_column("tryon_skin_tone")
        batch_op.drop_column("tryon_gender")
    op.drop_index("idx_tryon_renders_status", table_name="tryon_renders")
    op.drop_table("tryon_renders")


def downgrade() -> None:
    op.create_table(
        "tryon_renders",
        sa.Column("id", sqlmodel.sql.sqltypes.AutoString(), nullable=False),
        sa.Column("cache_key", sqlmodel.sql.sqltypes.AutoString(), nullable=False),
        sa.Column("mannequin_id", sqlmodel.sql.sqltypes.AutoString(), nullable=False),
        sa.Column("garment_ids", sa.JSON(), nullable=False),
        sa.Column("skipped_garment_ids", sa.JSON(), nullable=False),
        sa.Column("unsupported_garment_ids", sa.JSON(), nullable=False),
        sa.Column("outfit_id", sqlmodel.sql.sqltypes.AutoString(), nullable=True),
        sa.Column(
            "status",
            sa.Enum(
                "pending",
                "claimed",
                "running",
                "done",
                "failed",
                name="jobstatus",
                native_enum=False,
                create_constraint=False,
            ),
            nullable=False,
        ),
        sa.Column("step", sqlmodel.sql.sqltypes.AutoString(), nullable=True),
        sa.Column("progress", sa.Integer(), nullable=False),
        sa.Column("attempts", sa.Integer(), nullable=False),
        sa.Column("error", sqlmodel.sql.sqltypes.AutoString(), nullable=True),
        sa.Column("claimed_by", sqlmodel.sql.sqltypes.AutoString(), nullable=True),
        sa.Column("claimed_at", sa.DateTime(), nullable=True),
        sa.Column("started_at", sa.DateTime(), nullable=True),
        sa.Column("finished_at", sa.DateTime(), nullable=True),
        sa.Column("img_path", sqlmodel.sql.sqltypes.AutoString(), nullable=True),
        sa.Column("params", sa.JSON(), nullable=False),
        sa.Column("duration_ms", sa.Integer(), nullable=True),
        sa.Column("peak_vram_mb", sa.Integer(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("last_accessed_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("cache_key", name="uq_tryon_renders_cache_key"),
    )
    op.create_index("idx_tryon_renders_status", "tryon_renders", ["status"], unique=False)
    with op.batch_alter_table("setting", schema=None) as batch_op:
        batch_op.add_column(
            sa.Column(
                "tryon_gender",
                sqlmodel.sql.sqltypes.AutoString(),
                server_default="woman",
                nullable=False,
            )
        )
        batch_op.add_column(
            sa.Column("tryon_skin_tone", sa.Integer(), server_default="3", nullable=False)
        )
