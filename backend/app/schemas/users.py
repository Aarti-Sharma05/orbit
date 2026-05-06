from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email : str
    password: str

class UserResponse(BaseModel):
    id : int
    username: str
    email: str
    created_at : datetime
    updated_at : Optional[datetime] = None

class UserUpdate(BaseModel):
    username : str 
