# app/routers/users.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import List
from app.database import get_session
from app.models import User
from app.schemas.user import UserCreate, UserRead, UserUpdate
from app.auth.hashing import Hasher

router = APIRouter( tags=["Users"])

@router.post("/", response_model=UserRead)
def create_user(user: UserCreate, session: Session = Depends(get_session)):
    existing = session.exec(select(User).where(User.email == user.email)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed = Hasher.hash_password(user.password)
    new_user = User(username=user.username, email=user.email, password_hash=hashed)
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

@router.get("/{user_id}", response_model=UserRead)
def read_user(user_id: int, session: Session = Depends(get_session)):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.put("/{user_id}", response_model=UserRead)
def update_user(user_id: int, updated: UserUpdate, session: Session = Depends(get_session)):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    data = updated.dict(exclude_unset=True)
    if "password" in data:
        data["password_hash"] = Hasher.hash_password(data.pop("password"))

    for k, v in data.items():
        setattr(user, k, v)

    session.add(user)
    session.commit()
    session.refresh(user)
    return user

@router.get("/", response_model=List[UserRead])
def list_users(session: Session = Depends(get_session)):
    statement = select(User)
    return session.exec(statement).all()
