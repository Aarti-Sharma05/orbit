from sqlalchemy import Column,Integer,String,Text,ForeignKey,DateTime,Enum,func
from app.db.base import Base
import enum
from sqlalchemy.orm import relationship

class WorkStatus(enum.Enum):
    to_do = "to_do"
    in_progress = "in_progress"
    closed = "closed"
    completed = "completed"
    cancelled = "cancelled"
    blocked = "blocked"

class WorkType(enum.Enum):
    task = "task"
    bug = "bug"
    story = "story"

class PriorityStatus(enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"
    very_high = "very_high"


class WorkItem(Base):
    __tablename__ = "work_item"

    id = Column(Integer,primary_key= True)

    name = Column(String, nullable= False)
    description = Column(Text, nullable = False)

    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    milestone_id = Column(Integer, ForeignKey("milestone.id"), nullable = True)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    assignee_id = Column(Integer, ForeignKey("users.id"))

    status = Column(Enum(WorkStatus),default = WorkStatus.to_do)
    priority = Column(Enum(PriorityStatus),default= PriorityStatus.low)
    work_type = Column(Enum(WorkType),default= WorkType.task)

    start_date = Column(DateTime)
    due_date = Column(DateTime)
    completed_at = Column(DateTime)

    created_at = Column(DateTime(timezone=True), default = func.now())
    updated_at = Column(DateTime(timezone=True), onupdate = func.now())

    project = relationship("Project",back_populates="work_items")
    creator = relationship("User", foreign_keys=[created_by])
    assignee = relationship("User", foreign_keys=[assignee_id])
    milestone = relationship("Milestone",back_populates= "work_items")