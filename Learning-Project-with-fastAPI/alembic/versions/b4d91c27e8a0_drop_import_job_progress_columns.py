"""drop import job progress columns

Revision ID: b4d91c27e8a0
Revises: a8c3e1f04b21
Create Date: 2026-12-24 17:35:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "b4d91c27e8a0"
down_revision: Union[str, Sequence[str], None] = "a8c3e1f04b21"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_column("import_jobs", "processed_rows")
    op.drop_column("import_jobs", "total_rows")


def downgrade() -> None:
    op.add_column(
        "import_jobs",
        sa.Column("total_rows", sa.Integer(), nullable=False, server_default="0"),
    )
    op.add_column(
        "import_jobs",
        sa.Column("processed_rows", sa.Integer(), nullable=False, server_default="0"),
    )
