from fastapi import APIRouter, Depends, HTTPException

from app.core.security import get_current_user

# همه‌ی مسیرهای این فایل نیاز به ورود دارند
router = APIRouter(dependencies=[Depends(get_current_user)])


# جای خالی برای ماژول‌های هم‌تیمی‌ها
def not_ready():
    raise HTTPException(501, "This module is not implemented yet")


@router.get("/files", tags=["files"])
def files():
    not_ready()


@router.post("/ai/chat", tags=["ai"])
def ai_chat():
    not_ready()


@router.get("/storage", tags=["storage"])
def storage():
    not_ready()
