from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends, HTTPException
from typing import List, Dict
from sqlmodel import Session, select
from sqlmodel import SQLModel
from jose import jwt, JWTError

from app.database import get_session
from app.models import User, Message, Conversation, UserBlockLink


router = APIRouter(tags=["WebSocket Chat"])

SECRET_KEY = "SUPER_SECRET_KEY_CHANGE_ME"
ALGORITHM = "HS256"

active_connections: Dict[int, List[dict]] = {}

# JWT verification function
def get_current_user(token: str, session: Session) -> User:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.websocket("/ws/{conversation_id}")
async def websocket_endpoint(websocket: WebSocket, conversation_id: int, session: Session = Depends(get_session)):
    await websocket.accept()

    # قراءة token من query parameters
    token = websocket.query_params.get("token")
    if not token:
        await websocket.close(code=1008)
        return

    current_user = get_current_user(token, session)

    if conversation_id not in active_connections:
        active_connections[conversation_id] = []

    active_connections[conversation_id].append({"websocket": websocket, "user_id": current_user.id})

    try:
        while True:
            data = await websocket.receive_text()

            # تخزين الرسالة
            message = Message(
                content=data,
                sender_id=current_user.id,
                conversation_id=conversation_id,
                role="user"
            )
            session.add(message)
            session.commit()
            session.refresh(message)

            # إرسال لكل المتصلين في نفس المحادثة مع تحقق الـ Block
            for conn in active_connections[conversation_id]:
                recipient_id = conn["user_id"]

                # تحقق Block
                blocked = session.exec(
                    select(UserBlockLink).where(
                        (UserBlockLink.blocker_id == recipient_id) &
                        (UserBlockLink.blocked_id == current_user.id)
                    )
                ).first()

                if blocked:
                    continue

                await conn["websocket"].send_text(f"{current_user.username}: {data}")

    except WebSocketDisconnect:
        active_connections[conversation_id] = [
            conn for conn in active_connections[conversation_id]
            if conn["websocket"] != websocket
        ]
