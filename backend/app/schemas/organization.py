from pydantic import BaseModel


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