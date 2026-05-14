from pydantic import BaseModel,model_validator
from datetime import datetime
import enum
from typing import Optional

class MilestoneStatus(str,enum.Enum):
    pending = "pending"
    active = "active"
    closed = "closed"
    completed = "completed"
    cancelled = "cancelled"

class MilestoneCreate(BaseModel):
    name : str
    description : str
    project_id : int
    position : int
    status : Optional[MilestoneStatus] = MilestoneStatus.pending
    start_date : datetime
    due_date : datetime

    @model_validator(mode="after")
    def validate_dates(self):
        if self.due_date < self.start_date:
            raise ValueError("Due date cannot be less than start date")
        
        return self 


class MilestoneUpdate(BaseModel):
    name : Optional[str] = None
    description : Optional[str] = None
    position : Optional[int] = None
    status : Optional[MilestoneStatus] = None
    start_date : Optional[datetime] = None
    due_date : Optional[datetime] = None

    @model_validator(mode="after")
    def validate_dates(self):
        if self.due_date < self.start_date:
            raise ValueError("Due date cannot be less than start date")
        
        return self


