from fastapi import APIRouter

from app.core.responses import ok

router = APIRouter(tags=["system"])


@router.get("/health")
def health():
    return ok({"status": "ok"})
