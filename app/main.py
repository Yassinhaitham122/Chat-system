from fastapi import FastAPI
from sqlmodel import SQLModel
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine
from app.auth.exceptions import ExceptionHandlerMiddleware
# Routers
from app.routers.users import router as users_router
from app.routers.auth import router as auth_router
from app.routers.conversations import router as conversations_router
from app.routers.messages import router as messages_router
from app.routers.ws_chat import router as ws_chat_router


def create_app():
    app = FastAPI(title="Chat System API")

    @app.on_event("startup")
    def on_startup():
        # استورد مودلز مرة واحدة من ملف واحد
        import app.models  # كل الكلاسات موجودة هنا الآن

        # إنشاء كل الجداول
        SQLModel.metadata.create_all(engine)

    # ==========================
    # CORS Middleware
    # ==========================
    app.add_middleware(ExceptionHandlerMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # يمكنك تحديد الدومينات المسموح بها هنا
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # تسجيل الروترات
    app.include_router(auth_router, prefix="/auth", tags=["Auth"])
    app.include_router(users_router, prefix="/users", tags=["Users"])
    app.include_router(conversations_router, prefix="/conversations", tags=["Conversations"])
    app.include_router(messages_router, prefix="/messages", tags=["Messages"])
    app.include_router(ws_chat_router)

    return app


app = create_app()
