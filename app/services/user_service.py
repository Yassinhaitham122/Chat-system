from sqlmodel import Session
from app.crud.user import create_user, get_user, update_user, delete_user
from app.schemas.user import UserCreate, UserUpdate

def register_user(db: Session, user_data: UserCreate):
    existing = get_user_by_username(db, user_data.username)
    if existing:
        raise ValueError("Username already exists")
    return create_user(db, user_data)

def get_user_by_username(db: Session, username: str):
    from app.models.user import User
    return db.exec(db.select(User).where(User.username == username)).first()

def update_user_info(db: Session, user_id: int, user_update: UserUpdate):
    user = get_user(db, user_id)
    if not user:
        raise ValueError("User not found")
    return update_user(db, user, user_update)

def delete_user_account(db: Session, user_id: int):
    user = get_user(db, user_id)
    if not user:
        raise ValueError("User not found")
    delete_user(db, user)
