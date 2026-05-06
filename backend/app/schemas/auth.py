from pydantic import BaseModel

class VerifyOTP(BaseModel):
    email: str
    otp : str

class ResendOTP(BaseModel):
    email : str

class Login(BaseModel):
    email: str
    password: str
