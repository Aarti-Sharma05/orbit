from passlib.context import CryptContext
from jose import jwt,JWTError
from datetime import datetime,timedelta
from app.core.config import Settings
import hashlib
import uuid
import secrets

settings = Settings()

pwd_context = CryptContext(schemes=["bcrypt"],deprecated = "auto")

def hash_password(password: str) -> str:
    hashed = hashlib.sha256(password.encode()).hexdigest()
    return pwd_context.hash(hashed)

def verify_password(plain_text,password_hash) -> bool:
    hashed = hashlib.sha256(plain_text.encode()).hexdigest()
    return pwd_context.verify(hashed,password_hash)

def create_jwt_token(data) -> str:
    to_encode = data.copy()
    jwt_token = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm="HS256"
    )
    return jwt_token

def decode_access_token(token:str):
    try:
        print("Wre in decode access token code ")
        payload = jwt.decode(token,settings.SECRET_KEY,algorithms=["HS256"])
        print(f'heres the payload {payload}')
        return payload
    except JWTError as e:
        print(f"Jwt error as {e}")
        return None

def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()

def generate_token()-> str:
    return secrets.token_urlsafe(32)