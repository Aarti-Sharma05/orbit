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

def create_access_token(data) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE)
    to_encode.update({"exp": expire,"type": "access"})
    access_token = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm="HS256"
    )
    return access_token

def create_refresh_token(data,expiry_time) -> str:
    to_encode = data.copy()
    expire = expiry_time
    to_encode.update({"exp": expire,"type": "refresh","jti":str(uuid.uuid4())})
    return jwt.encode(
        to_encode,
        settings.SECRET_KEY
    )

def decode_access_token(token:str):
    try:
        payload = jwt.decode(token,settings.SECRET_KEY)
        return payload
    except JWTError:
        return None

def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()

def generate_token()-> str:
    return secrets.token_urlsafe(32)