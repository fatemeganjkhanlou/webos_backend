from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import auth, health, modules, users
from app.core.config import settings
from app.core.errors import register_error_handlers
from app.core.database import Base, engine

# ساخت برنامه‌ی اصلی سرور
app = FastAPI(title=settings.app_name, version=settings.version)
# اجازه‌ی درخواست از نشانی رابط کاربری
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins,
                   allow_methods=["*"], allow_headers=["*"])
# همه‌ی خطاها با یک شکل برگردند
register_error_handlers(app)
# وصل کردن مسیرهای هر بخش
app.include_router(health.router, prefix=settings.api_prefix)
app.include_router(users.router, prefix=settings.api_prefix)
# ساخت جدول‌ها اگر وجود نداشته باشند
Base.metadata.create_all(engine)
app.include_router(auth.router, prefix=settings.api_prefix)
app.include_router(modules.router, prefix=settings.api_prefix)
