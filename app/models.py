from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional
from datetime import datetime

# ============================
# User model
# ============================
class User(SQLModel, table=True):
    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    username: str
    email: str
    password_hash: str
    is_admin: bool = Field(default=False)

    # علاقات المحادثات
    conversations1: List["Conversation"] = Relationship(
        back_populates="user1",
        sa_relationship_kwargs={"foreign_keys": "[Conversation.user1_id]"}
    )
    conversations2: List["Conversation"] = Relationship(
        back_populates="user2",
        sa_relationship_kwargs={"foreign_keys": "[Conversation.user2_id]"}
    )

    # علاقات الحظر
    blocked_users: List["UserBlockLink"] = Relationship(
        back_populates="blocker",
        sa_relationship_kwargs={
            "cascade": "all, delete",
            "foreign_keys": "[UserBlockLink.blocker_id]"
        }
    )

    blocked_by: List["UserBlockLink"] = Relationship(
        back_populates="blocked",
        sa_relationship_kwargs={
            "cascade": "all, delete",
            "foreign_keys": "[UserBlockLink.blocked_id]"
        }
    )

# ============================
# Conversation model
# ============================
class Conversation(SQLModel, table=True):
    __tablename__ = "conversations"

    id: Optional[int] = Field(default=None, primary_key=True)
    user1_id: int = Field(foreign_key="users.id")
    user2_id: int = Field(foreign_key="users.id")

    user1: Optional["User"] = Relationship(sa_relationship_kwargs={"foreign_keys": "[Conversation.user1_id]"})
    user2: Optional["User"] = Relationship(sa_relationship_kwargs={"foreign_keys": "[Conversation.user2_id]"})

    messages: List["Message"] = Relationship(back_populates="conversation")

# ============================
# Message model
# ============================
class Message(SQLModel, table=True):
    __tablename__ = "messages"

    id: Optional[int] = Field(default=None, primary_key=True)
    role: str = Field(default="user")
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    conversation_id: int = Field(foreign_key="conversations.id")
    conversation: Conversation = Relationship(back_populates="messages")

# ============================
# UserBlockLink model
# ============================
class UserBlockLink(SQLModel, table=True):
    __tablename__ = "user_block_links"

    id: Optional[int] = Field(default=None, primary_key=True)
    blocker_id: int = Field(foreign_key="users.id")
    blocked_id: int = Field(foreign_key="users.id")

    blocker: User = Relationship(
        back_populates="blocked_users",
        sa_relationship_kwargs={"foreign_keys": "[UserBlockLink.blocker_id]"}
    )
    blocked: User = Relationship(
        back_populates="blocked_by",
        sa_relationship_kwargs={"foreign_keys": "[UserBlockLink.blocked_id]"}
    )
