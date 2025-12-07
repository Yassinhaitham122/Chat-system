from typing import Optional, List
from sqlmodel import SQLModel
from app.schemas.user import UserRead
# ============================
# Schemas
# ============================
class ConversationBase(SQLModel):
    pass  # لا حاجة لحقل إضافي هنا، الحقول الفعلية في ConversationCreate/Read

class ConversationCreate(ConversationBase):
    user1_id: int  # المستخدم الأول
    user2_id: int  # المستخدم الثاني

class ConversationRead(ConversationBase):
    id: int
    user1_id: int
    user2_id: int
    # لو حابب تضيف بيانات المستخدمين
    user1: Optional[UserRead] = None
    user2: Optional[UserRead] = None

class ConversationUpdate(SQLModel):
    user1_id: Optional[int] = None
    user2_id: Optional[int] = None
