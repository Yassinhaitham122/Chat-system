# app/auth/hashing.py
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

class Hasher:
    @staticmethod
    def hash_password(password: str) -> str:
        return pwd_context.hash(password)

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        # returns True/False; will raise UnknownHashError if hash mangled
        return pwd_context.verify(plain_password, hashed_password)
