# app/routers/auth.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models import User
from app.auth.hashing import Hasher
from app.auth.auth_handler import create_access_token
from app.schemas.auth import RegisterSchema, LoginSchema, Token

router = APIRouter( tags=["Auth"])

@router.post("/register", response_model=dict)
def register(data: RegisterSchema, session: Session = Depends(get_session)):
    existing = session.exec(select(User).where(User.email == data.email)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed = Hasher.hash_password(data.password)
    new_user = User(username=data.username, email=data.email, password_hash=hashed, is_admin=False)
    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return {"message": "User registered successfully",
            "user_id": new_user.id,
            "username": new_user.username,
            "access_token": create_access_token(new_user.id)
            }

@router.post("/login", response_model=Token)
def login(data: LoginSchema, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.email.ilike(data.email))).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    try:
        valid = Hasher.verify_password(data.password, user.password_hash)
    except Exception:
        # if stored hash is corrupted / unknown scheme
        raise HTTPException(status_code=500, detail="Password hash invalid")

    if not valid:
        raise HTTPException(status_code=400, detail="Incorrect password")

    token = create_access_token(user.id)
    return {"access_token": token,
            "token_type": "bearer",
            "user_id": user.id,
            "username": user.username
            }
