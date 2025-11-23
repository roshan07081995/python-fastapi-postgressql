"""add content column to posts table

Revision ID: 96a12a351226
Revises: 9028b87ea2bf
Create Date: 2025-11-23 13:20:54.789418

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '96a12a351226'
down_revision: Union[str, Sequence[str], None] = '9028b87ea2bf'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
