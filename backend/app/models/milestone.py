from sqlalchemy import Column,Integer,String,Text,ForeignKey,DateTime,Enum,func
from app.db.base import Base
import enum
from sqlalchemy.orm import relationship

class MilestoneStatus(enum.Enum):
    pending = "pending"
    active = "active"
    closed = "closed"
    completed = "completed"
    cancelled = "cancelled"


class Milestone(Base):
    __tablename__ = "milestone"

    id = Column(Integer,primary_key= True)

    name = Column(String, nullable= False)
    description = Column(Text, nullable = False)

    project_id = Column(Integer, ForeignKey("projects.id"),nullable=False)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)

    position = Column(Integer,default = 0)
    status = Column(Enum(MilestoneStatus),default = MilestoneStatus.pending)

    start_date = Column(DateTime)
    due_date = Column(DateTime)

    created_at = Column(DateTime(timezone=True), default = func.now())
    updated_at = Column(DateTime(timezone=True), onupdate = func.now())

    project = relationship("Project",back_populates="milestones")
    creator = relationship("User")
    work_items = relationship("WorkItem",back_populates="milestone", cascade= "all ,delete-orphan")

