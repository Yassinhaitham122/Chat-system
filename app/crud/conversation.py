from sqlmodel import Session, select
from app.models import Conversation
from app.schemas.conversation import ConversationCreate, ConversationUpdate


def create_conversation(db: Session, conv: ConversationCreate) -> Conversation:
    db_conv = Conversation(**conv.dict())
    db.add(db_conv)
    db.commit()
    db.refresh(db_conv)
    return db_conv


def get_conversation(db: Session, conv_id: int) -> Conversation | None:
    return db.get(Conversation, conv_id)


def list_user_conversations(db: Session, user_id: int) -> list[Conversation]:
    stmt = select(Conversation).where(Conversation.user_id == user_id)
    return db.exec(stmt).all()


def update_conversation(db: Session, conv: Conversation, conv_update: ConversationUpdate) -> Conversation:
    conv.title = conv_update.title
    db.add(conv)
    db.commit()
    db.refresh(conv)
    return conv


def delete_conversation(db: Session, conv: Conversation) -> None:
    db.delete(conv)
    db.commit()
