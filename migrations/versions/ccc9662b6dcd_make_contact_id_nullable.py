"""make contact_id nullable

Revision ID: ccc9662b6dcd
Revises: 9e3030c8b06e
Create Date: 2026-12-19 20:23:02.846849

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ccc9662b6dcd'
down_revision: Union[str, Sequence[str], None] = '9e3030c8b06e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.alter_column(
        "users",
        "contact_id",
        existing_type=sa.Integer(),
        nullable=True
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.alter_column(
        "users",
        "contact_id",
        existing_type=sa.Integer(),
        nullable=False
    )
