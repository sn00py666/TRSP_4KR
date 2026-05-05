"""add description to product

Revision ID: 9_1_add_description
Revises: 9_1_initial
Create Date: 2026-05-05
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "9_1_add_description"
down_revision: Union[str, None] = "9_1_initial"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "product",
        sa.Column(
            "description",
            sa.String(length=500),
            nullable=False,
            server_default="Описание отсутствует",
        ),
    )


def downgrade() -> None:
    op.drop_column("product", "description")
