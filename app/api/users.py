from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.responses import ok
from app.core.security import get_current_user, hash_password
from app.models import User

router = APIRouter(prefix="/users", tags=["users"])


# قوانین ورودی ساخت کاربر
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    password: str = Field(min_length=8, max_length=128)


# ساخت کاربر، نام تکراری پذیرفته نمی‌شود
@router.post("", status_code=201)
def create_user(body: UserCreate, db: Session = Depends(get_db)):
    user = User(username=body.username, password_hash=hash_password(body.password))
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Username already exists")
    return ok({"id": user.id, "username": user.username})


# فهرست کاربران، فقط برای کاربر واردشده
@router.get("", dependencies=[Depends(get_current_user)])
def list_users(db: Session = Depends(get_db)):
    users = db.scalars(select(User)).all()
    return ok([{"id": u.id, "username": u.username} for u in users])
