from sqlmodel import Session, select
from app.database import get_session, engine
from app.models import User
from app.auth.hashing import Hasher

admin_email = "yassin@gmail.com"
new_password = "vvvyassin01"

with Session(engine) as session:
    admin_user = session.exec(select(User).where(User.email == admin_email)).first()
    if not admin_user:
        print("Admin user not found")
    else:
        admin_user.password = Hasher.hash_password(new_password)
        session.add(admin_user)
        session.commit()
        print("Admin password updated successfully")