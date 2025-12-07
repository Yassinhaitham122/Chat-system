from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from typing import List

from app.database import get_session
from app.models import Conversation, User
from app.schemas.conversation import (
    ConversationCreate,
    ConversationRead,
    ConversationUpdate,
)

router = APIRouter(tags=["Conversations"])

# ============================
# Create conversation
# ============================
@router.post("/create", response_model=ConversationRead)
def create_conversation(conv: ConversationCreate, session: Session = Depends(get_session)):
    user1 = session.get(User, conv.user1_id)
    user2 = session.get(User, conv.user2_id)
    
    if not user1 or not user2:
        raise HTTPException(status_code=404, detail="User doesn't exist")

    new_conv = Conversation(user1_id=conv.user1_id, user2_id=conv.user2_id)
    session.add(new_conv)
    session.commit()
    session.refresh(new_conv)
    return new_conv

# ============================
# Read conversation
# ============================
@router.get("/{conv_id}", response_model=ConversationRead)
def read_conversation(conv_id: int, session: Session = Depends(get_session)):
    conv = session.get(Conversation, conv_id)
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conv

# ============================
# List user's conversations
# ============================
@router.get("/user/{user_id}", response_model=List[ConversationRead])
def list_user_conversations(user_id: int, session: Session = Depends(get_session)):
    stmt = select(Conversation).where((Conversation.user1_id == user_id) | (Conversation.user2_id == user_id))
    return session.exec(stmt).all()

# ============================
# Update conversation
# ============================
@router.put("/{conv_id}", response_model=ConversationRead)
def update_conversation(conv_id: int, updated: ConversationUpdate, session: Session = Depends(get_session)):
    conv = session.get(Conversation, conv_id)
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found")

    update_data = updated.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(conv, key, value)

    session.add(conv)
    session.commit()
    session.refresh(conv)
    return conv

# ============================
# Delete conversation
# ============================
@router.delete("/{conv_id}")
def delete_conversation(conv_id: int, session: Session = Depends(get_session)):
    conv = session.get(Conversation, conv_id)
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found")

    session.delete(conv)
    session.commit()
    return {"ok": True}
