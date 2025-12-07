from sqlmodel import Session, select
from app.models import User
from app.schemas.user import UserCreate, UserUpdate


def create_user(db: Session, user: UserCreate) -> User:
    db_user = User(
        username=user.username,
        email=user.email,
        password_hash=user.password_hash,  # لازم يكون موجود في السكيمة
        is_admin=user.is_admin if hasattr(user, "is_admin") else False,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)


def get_user_by_email(db: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    return db.exec(statement).first()


def update_user(db: Session, db_user: User, user_update: UserUpdate) -> User:
    # تحديث الحقول فقط لو اتبعت
    if user_update.username is not None:
        db_user.username = user_update.username

    if user_update.password_hash is not None:
        db_user.password_hash = user_update.password_hash

    if hasattr(user_update, "email") and user_update.email is not None:
        db_user.email = user_update.email

    if hasattr(user_update, "is_admin") and user_update.is_admin is not None:
        db_user.is_admin = user_update.is_admin

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def delete_user(db: Session, db_user: User) -> None:
    db.delete(db_user)
    db.commit()
