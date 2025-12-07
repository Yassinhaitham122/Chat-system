from sqlmodel import Session
from app.crud.message import create_message, get_message, list_messages, delete_message
from app.schemas.message import MessageCreate


def send_message(db: Session, msg_data: MessageCreate):
    return create_message(db, msg_data)

def get_conv_messages(db: Session, conv_id: int):
    return list_messages(db, conv_id)

def remove_message(db: Session, msg_id: int):
    msg = get_message(db, msg_id)
    if not msg:
        raise ValueError("Message not found")
    delete_message(db, msg)
