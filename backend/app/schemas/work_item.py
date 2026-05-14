from pydantic import BaseModel,model_validator
from typing import Optional
from datetime import datetime
import enum

class WorkStatus(str,enum.Enum):
    to_do = "to_do"
    in_progress = "in_progress"
    closed = "closed"
    completed = "completed"
    cancelled = "cancelled"
    blocked = "blocked"

class PriorityStatus(str,enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"
    very_high = "very_high" 
    
class WorkType(str,enum.Enum):
    task = "task"
    bug = "bug"
    story = "story"

class WorkItemCreate(BaseModel):
    name : str
    description : str
    project_id : int
    milestone_id : Optional[int] = None
    assignee_id : int
    status : Optional[WorkStatus] = WorkStatus.to_do
    priority : Optional[PriorityStatus] = PriorityStatus.low
    work_type : Optional[WorkType] = WorkType.task
    start_date : Optional[datetime] = None
    due_date : Optional[datetime] = None
    completed_at : Optional[datetime] = None

    @model_validator(mode="after")
    def validate_dates(self):
        if self.due_date < self.start_date:
            raise ValueError("Due date cannot be less than start date")
        
        if self.completed_at < self.start_date:
            raise ValueError("Completed date cannot be less than start date ")
        
        return self

class WorkItemUpdate(BaseModel):
    name : Optional[str] = None
    description :  Optional[str] = None
    milestone_id : Optional[int] = None
    assignee_id : Optional[int] = None
    status : Optional[WorkStatus] = None
    priority : Optional[PriorityStatus] =None
    work_type : Optional[WorkType] =None
    start_date :  Optional[datetime] = None
    due_date :  Optional[datetime] = None
    completed_at : Optional[datetime] = None

    
    @model_validator(mode="after")
    def validate_dates(self):
        if self.due_date < self.start_date:
            raise ValueError("Due date cannot be less than start date")
        
        if self.completed_at < self.start_date:
            raise ValueError("Completed date cannot be less than start date ")
        
        return self

class WorkItemFilter(BaseModel):
    assignee_id : Optional[int] = None
    created_by : Optional[int] = None
    status : Optional[WorkStatus] = None
    priority : Optional[PriorityStatus] =None
    work_type : Optional[WorkType] =None
    start_date :  Optional[datetime] = None
    due_date :  Optional[datetime] = None
    completed_at : Optional[datetime] = None


