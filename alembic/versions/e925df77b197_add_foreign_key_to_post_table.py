"""add_foreign_key_to_post_table

Revision ID: e925df77b197
Revises: 33265ff28fee
Create Date: 2025-11-23 16:01:07.362184

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e925df77b197'
down_revision: Union[str, Sequence[str], None] = '33265ff28fee'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('owner_id', sa.Integer(),nullable=False))
    op.create_foreign_key('posts_owner_id_fkey', source_table='posts', referent_table='users', local_cols=['owner_id'], remote_cols=['id'], ondelete='CASCADE')
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'owner_id')
    op.drop_constraint('posts_owner_id_fkey', table_name='posts')
    pass
