from sqlalchemy import Column,Integer,String,DateTime,func,Boolean,ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base

class User_Organization(Base):
    __tablename__ = "user_organization"
    
    id = Column(Integer,primary_key= True)

    user_id = Column(ForeignKey("users.id"),nullable=False)
    organization_id = Column(ForeignKey("organizations.id"),nullable = False)

    created_at = Column(DateTime,default=datetime.utcnow)
    updated_at = Column(DateTime, onupdate=func.now())

class Organization(Base):
    __tablename__ = "organizations"

    id = Column(Integer,primary_key=True)

    name = Column(String,nullable=False)
    email = Column(String, nullable=True)

    is_active = Column(Boolean, default = True)

    owner_id = Column(ForeignKey("users.id"))

    created_at = Column(DateTime,default=datetime.utcnow)
    updated_at = Column(DateTime,onupdate=func.now())

    # Relationships
    users = relationship(
        "User",
        secondary="user_organization",
        back_populates="organizations"
    )
    owner = relationship("User", back_populates="owned_organizations")
    projects = relationship("Project",back_populates="organization",cascade="all, delete-orphan")

class OrganizationInvite(Base):
    __tablename__ = "organization_invite"

    id = Column(Integer,primary_key=True)

    token = Column(String,nullable= False,unique = True,index= True)

    org_id = Column(ForeignKey("organizations.id"))
    invite_user_id = Column(ForeignKey("users.id"))

    is_used = Column(Boolean,default = False)
    expires_at = Column(DateTime,nullable = False)

    invited_at = Column(DateTime,default=datetime.utcnow)
    updated_at = Column(DateTime,onupdate =func.now())
