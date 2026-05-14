from pydantic import BaseModel,EmailStr,Field,model_validator
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    username: str = Field(max_length=50)
    email : EmailStr
    password: str = Field(min_length=8 , max_length=120)

class UserResponse(BaseModel):
    id : int
    username: str
    email: str
    created_at : datetime
    updated_at : Optional[datetime] = None

class UserUpdate(BaseModel):
    username : str 

class ChangePassword(BaseModel):
    old_password: str = Field(min_length=8 , max_length=120)
    new_password: str = Field(min_length=8 , max_length=120)
    confirm_password : str = Field(min_length=8 , max_length=120)

    @model_validator(mode="after")
    def validate_password(self):
        if self.new_password != self.confirm_password:
            raise ValueError("new_password and confirm_password must match")

        if self.old_password == self.new_password:
            raise ValueError("new password must be different from old password")

        return self 

class ResetPassword(BaseModel):
    token : str
    new_password: str = Field(min_length=8, max_length=120)
    confirm_password: str = Field(min_length= 8, max_length= 120)

    @model_validator(mode="after")
    def validate_password(self):
        if self.new_password != self.confirm_password:
            raise ValueError("new_password and confirm_password must match")
        
        return self 


class ForgetPassword(BaseModel):
    email : EmailStr