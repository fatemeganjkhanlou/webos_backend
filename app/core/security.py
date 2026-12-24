import hmac
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.config import settings
import hashlib
import os


# رمز همراه با مقدار تصادفی درهم‌سازی می‌شود
def hash_password(password: str) -> str:
    salt = os.urandom(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return salt.hex() + ":" + digest.hex()


# رمز واردشده با همان روش درهم و مقایسه می‌شود
def verify_password(password: str, stored: str) -> bool:
    salt, digest = stored.split(":")
    new = hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt), n=2**14, r=8, p=1)
    return hmac.compare_digest(new.hex(), digest)


# ساخت توکن امضاشده با اعتبار یک ساعت
def create_token(user_id: int) -> str:
    expires = datetime.now(timezone.utc) + timedelta(hours=1)
    return jwt.encode({"sub": str(user_id), "exp": expires},
                      settings.secret_key, algorithm="HS256")


# بررسی توکن برای مسیرهای قفل‌شده
def get_current_user(cred: HTTPAuthorizationCredentials = Depends(HTTPBearer())) -> int:
    try:
        data = jwt.decode(cred.credentials, settings.secret_key, algorithms=["HS256"])
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Invalid or expired token")
    return int(data["sub"])
