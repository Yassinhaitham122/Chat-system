from sqlmodel import Session, select
from app.models import Message
from app.schemas.message import MessageCreate


def create_message(db: Session, msg: MessageCreate) -> Message:
    db_msg = Message(**msg.dict())
    db.add(db_msg)
    db.commit()
    db.refresh(db_msg)
    return db_msg


def get_message(db: Session, msg_id: int) -> Message | None:
    return db.get(Message, msg_id)


def list_messages(db: Session, conv_id: int) -> list[Message]:
    stmt = select(Message).where(Message.conversation_id == conv_id)
    return db.exec(stmt).all()


def delete_message(db: Session, msg: Message) -> None:
    db.delete(msg)
    db.commit()
