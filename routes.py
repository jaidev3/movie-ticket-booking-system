# Authentication
# Method	Endpoint	Description
# POST	/auth/register	Register a new user
# POST	/auth/login	Log in and receive JWT token
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from models import User
from db import get_db
from schemas import UserCreate, UserOutput, LoginData, LoginResponse
from utils import get_password_hash, create_access_token