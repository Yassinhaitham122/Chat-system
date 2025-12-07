"""rename password to password_hash

Revision ID: 2edb92c661cd
Revises: a1c49d1da8c4
Create Date: 2025-11-30 11:16:20.925325

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'rename_password_column'
down_revision = 'a1c49d1da8c4'
branch_labels = None
depends_on = None

def upgrade() -> None:
   pass

def downgrade():
    pass