from app.db.base import Base
from sqlalchemy import Integer,Column,String,Text,ForeignKey,DateTime,Enum,func
import enum
from sqlalchemy.orm import relationship

class ProjectStatus(enum.Enum):
    planned = "planned"
    active = "active"
    closed = "closed"
    completed = "completed"
    archived = "archived"

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer,primary_key=True)

    name = Column(String, nullable = False)
    description = Column(Text)

    status = Column(Enum(ProjectStatus), default=ProjectStatus.planned)

    owner = Column(ForeignKey("users.id"))
    org_id = Column(ForeignKey("organizations.id"))

    start_date = Column(DateTime, nullable=False)
    due_date = Column(DateTime, nullable = False)

    created_at = Column(DateTime(timezone=True), default = func.now())
    updated_at = Column(DateTime(timezone=True), onupdate = func.now())

    organization = relationship("Organization",back_populates="projects")
    user = relationship("User",back_populates="projects")
    milestones = relationship("Milestone",back_populates="project",cascade="all , delete-orphan")
    work_items = relationship("WorkItem",back_populates="project", cascade= "all ,delete-orphan")