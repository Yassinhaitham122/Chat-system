from sqlmodel import select
from app.database import get_session
from app.models import User
from app.auth.hashing import Hasher

def init_db():
    with get_session() as session:
        # 1. إنشاء Admin جديد إذا مش موجود
        admin_email = "admin@example.com"
        admin = session.exec(select(User).where(User.email == admin_email)).first()
        if not admin:
            admin = User(
                username="admin",
                email=admin_email,
                password=Hasher.hash_password("admin_password"),
                is_admin=True
            )
            session.add(admin)
            print("Admin user created.")
        else:
            print("Admin already exists.")

        # 2. تشفير أي باسوردات موجودة مش مشفرة
        users = session.exec(select(User)).all()
        for user in users:
            if not user.password.startswith("$argon2"):  # مش مشفر
                user.password = Hasher.hash_password(user.password)
                session.add(user)
                print(f"Password updated for user: {user.username}")

        session.commit()
        print("Database initialization completed.")

if __name__ == "__main__":
    init_db()
