from sqlmodel import Session
from app.crud.conversation import (
    create_conversation, get_conversation, list_user_conversations,
    update_conversation, delete_conversation
)
from app.schemas.conversation import ConversationCreate, ConversationUpdate

def start_conversation(db: Session, conv_data: ConversationCreate):
    return create_conversation(db, conv_data)

def get_user_convs(db: Session, user_id: int):
    return list_user_conversations(db, user_id)

def modify_conversation(db: Session, conv_id: int, conv_update: ConversationUpdate):
    conv = get_conversation(db, conv_id)
    if not conv:
        raise ValueError("Conversation not found")
    return update_conversation(db, conv, conv_update)

def remove_conversation(db: Session, conv_id: int):
    conv = get_conversation(db, conv_id)
    if not conv:
        raise ValueError("Conversation not found")
    delete_conversation(db, conv)
