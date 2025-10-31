# Authentication
# Method	Endpoint	Description
# POST	/auth/register	Register a new user
# POST	/auth/login	Log in and receive JWT token

#  create user schema for authentication
from pydantic import BaseModel, EmailStr
from typing import Optional
from models import UserRoles


class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str
    role: Optional[UserRoles] = UserRoles.USER


class UserOutput(BaseModel):
    email: EmailStr
    full_name: str
    role: UserRoles

    class Config:
        orm_mode = True


class LoginData(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str
