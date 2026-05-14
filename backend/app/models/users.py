from sqlalchemy import Integer,String,Column,DateTime,Boolean,func
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base

class User(Base):
    __tablename__ = "users"

    id  = Column(Integer,primary_key=True,nullable=False)
    username = Column(String,nullable=False)
    email = Column(String,nullable = False)
    password = Column(String, nullable = False)
    is_active = Column(Boolean,default = False)

    created_at = Column(DateTime,default=datetime.utcnow)
    updated_at = Column(DateTime,onupdate=func.now())

    #relationships
    organizations = relationship(
        "Organization",
        secondary="user_organization",
        back_populates="users"
    )
    owned_organizations = relationship(
        "Organization",
        back_populates="owner"
    )
    projects = relationship(
        "Project",
        back_populates="user"
    )