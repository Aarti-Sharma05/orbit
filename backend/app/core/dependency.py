from app.db.session import Sessionlocal
from app.core.security import decode_access_token
from fastapi import HTTPException,status
from app.models.users import User
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends
from sqlalchemy.orm import Session

oauth_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()

def get_user(token:str = Depends(oauth_scheme), db: Session = Depends(get_db)):
    try:
        data = decode_access_token(token)
        if not data:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid token")
        
        user_id = data.get("user_id")

        user = db.query(User).filter(User.id == user_id).first()

        if not user:
            raise HTTPException(
                status_code=401,
                detail="User not found"
            )
        return user
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))
