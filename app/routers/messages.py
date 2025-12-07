from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from typing import List

from app.database import get_session
from app.models import Message, Conversation
from app.schemas.message import (
    MessageCreate,
    MessageRead,
)

router = APIRouter( tags=["Messages"])


@router.post("/", response_model=MessageRead)
def create_message(msg: MessageCreate, session: Session = Depends(get_session)):
    conv = session.get(Conversation, msg.conversation_id)
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation doesn't exist")

    new_msg = Message(**msg.dict())

    session.add(new_msg)
    session.commit()
    session.refresh(new_msg)
    return new_msg


@router.get("/conversation/{conv_id}", response_model=List[MessageRead])
def list_messages(conv_id: int, session: Session = Depends(get_session)):
    stmt = select(Message).where(Message.conversation_id == conv_id)
    return session.exec(stmt).all()


@router.delete("/{msg_id}")
def delete_message(msg_id: int, session: Session = Depends(get_session)):
    msg = session.get(Message, msg_id)
    if not msg:
        raise HTTPException(status_code=404, detail="Message not found")

    session.delete(msg)
    session.commit()
    return {"ok": True}
