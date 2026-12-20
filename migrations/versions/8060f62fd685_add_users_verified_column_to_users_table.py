"""Add users.verified column to users table

Revision ID: 8060f62fd685
Revises: ccc9662b6dcd
Create Date: 2026-12-20 12:22:04.791816

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8060f62fd685'
down_revision: Union[str, Sequence[str], None] = 'ccc9662b6dcd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "users",
        sa.Column(
            "verified", 
            sa.Boolean, 
            nullable=True, 
            default=False
            )
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column(
        "users",
        "verified"
    )
