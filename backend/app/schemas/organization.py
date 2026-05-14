from pydantic import BaseModel
from typing import Optional
from .project import ProjectStatus
from datetime import date


class OrganizationCreate(BaseModel):
    name : str
    email : str

class OrganizationUpdate(BaseModel):
    name : str

class InviteUser(BaseModel):
    organization_id: int
    user_email : str 

class JoinLink(BaseModel):
    token : str

class OrganizationFilter(BaseModel):
    is_active : Optional[bool] = True

class OrganizationProjectsFilter(BaseModel):
    status : Optional[ProjectStatus] = None
    owner : Optional[int] = None
    start_date : Optional[date] = None
    due_date : Optional[date] = None