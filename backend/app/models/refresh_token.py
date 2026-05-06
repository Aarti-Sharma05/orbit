from sqlalchemy import Integer,Column,String,Boolean,DateTime,func
from datetime import datetime
from app.db.base import Base

class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id = Column(Integer, primary_key = True)
    user_id = Column(Integer,nullable = False)
    token = Column(String, nullable = False)
    is_revoked = Column(Boolean,default = False)
    expires_at = Column(DateTime,nullable= False)

    created_at = Column(DateTime,default=datetime.utcnow)
    updated_at = Column(DateTime,onupdate=func.now())

