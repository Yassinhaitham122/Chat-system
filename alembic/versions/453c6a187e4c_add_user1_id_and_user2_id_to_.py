"""add user1_id and user2_id to conversations

Revision ID: 453c6a187e4c
Revises: rename_password_column
Create Date: 2025-12-05 09:45:22.908976
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '453c6a187e4c'
down_revision: Union[str, Sequence[str], None] = 'rename_password_column'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    # أضف الأعمدة الجديدة كـ nullable
    op.add_column('conversations', sa.Column('user1_id', sa.Integer(), nullable=True))
    op.add_column('conversations', sa.Column('user2_id', sa.Integer(), nullable=True))

    # (اختياري) عبّي الصفوف القديمة إذا عندك مستخدمين محددين موجودين
    # تأكد أن الـ ids موجودة في جدول users
    op.execute("""
        UPDATE conversations
        SET user1_id = sub.min_id, user2_id = sub.max_id
        FROM (
            SELECT MIN(id) AS min_id, MAX(id) AS max_id FROM users
        ) AS sub
        WHERE user1_id IS NULL OR user2_id IS NULL
    """)

    # بعد ما الصفوف مفيهاش null، خلي الأعمدة NOT NULL
    op.alter_column('conversations', 'user1_id', nullable=False)
    op.alter_column('conversations', 'user2_id', nullable=False)

    # أنشئ الـ foreign keys
    op.create_foreign_key(None, 'conversations', 'users', ['user1_id'], ['id'])
    op.create_foreign_key(None, 'conversations', 'users', ['user2_id'], ['id'])

    # إزالة الأعمدة القديمة
    op.drop_column('conversations', 'user_id')
    op.drop_column('conversations', 'title')



def downgrade() -> None:
    # إعادة الأعمدة القديمة
    op.add_column('conversations', sa.Column('user_id', sa.INTEGER(), autoincrement=False, nullable=False))
    op.add_column('conversations', sa.Column('title', sa.VARCHAR(), autoincrement=False, nullable=True))

    # إزالة الأعمدة الجديدة مع الـ foreign keys
    op.drop_constraint(None, 'conversations', type_='foreignkey')
    op.drop_constraint(None, 'conversations', type_='foreignkey')
    op.drop_column('conversations', 'user1_id')
    op.drop_column('conversations', 'user2_id')

    # إعادة default للحقول الأخرى
    op.alter_column('messages', 'role',
                    existing_type=sa.VARCHAR(),
                    server_default=sa.text("'user'::character varying"),
                    existing_nullable=False)
    op.alter_column('users', 'is_admin',
                    existing_type=sa.BOOLEAN(),
                    server_default=sa.text('false'),
                    existing_nullable=False)
