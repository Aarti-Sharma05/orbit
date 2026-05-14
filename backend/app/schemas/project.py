from pydantic import BaseModel,model_validator
from datetime import date
from enum import Enum
from typing import Optional
from .milestone import MilestoneStatus

class ProjectStatus(str, Enum):
    planned = "planned"
    active = "active"
    completed = "completed"

class ProjectCreate(BaseModel):
    name: str
    description: str
    status: ProjectStatus
    org_id: int
    start_date: date
    due_date: date
    
    @model_validator(mode="after")
    def validate_dates(self):
        if self.due_date < self.start_date:
            raise ValueError("Due date cannot be less than start date")
    
        return self

class ProjectUpdate(BaseModel):
    name : Optional[str] = None
    description : Optional[str] = None
    status : Optional[str] = None
    start_date : Optional[date] = None
    due_date : Optional[date] = None
    owner: Optional[int] = None

    
    @model_validator(mode="after")
    def validate_dates(self):
        if self.due_date < self.start_date:
            raise ValueError("Due date cannot be less than start date")
        
        return self

class ProjectFilter(BaseModel):
    status : Optional[str]= ProjectStatus.active
    start_date : Optional[date] = None
    due_date : Optional[date] = None
    owner : Optional[int] = None

class ProjectMilestoneFilter(BaseModel):
    status : Optional[str]= None

class ProjectWorkItemFilter(BaseModel):
    status : Optional[str]= None

