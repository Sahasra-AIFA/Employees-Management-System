from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.user_schema import UserCreate
from sqlalchemy.orm import Session
from app.db_handle.database import get_db
from app.service.user_service import (
    login_service,
    create_user_service,
    profile_service
)

from app.middleware.auth import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post("/register")
async def create_user(user: UserCreate,db: Session = Depends(get_db)):
    return await create_user_service(user,db)


@router.post("/login")
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    return await login_service(form_data, db)


@router.get("/profile")
async def profile(
    current_user=Depends(get_current_user)
):
    return await profile_service(current_user)
