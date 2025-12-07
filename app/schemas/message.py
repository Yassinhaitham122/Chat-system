from typing import Optional
from sqlmodel import SQLModel

class MessageBase(SQLModel):
    content: str
    role: str = "user"
    

class MessageCreate(SQLModel):
    content: str
    conversation_id: int
    role: str = "user"

class MessageRead(MessageBase):
    id: int
    conversation_id: int
