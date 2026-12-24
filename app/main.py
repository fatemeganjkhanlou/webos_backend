from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import auth, health, modules, users
from app.core.config import settings
from app.core.errors import register_error_handlers
from app.core.database import Base, engine

app = FastAPI(title=settings.app_name, version=settings.version)
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins,
                   allow_methods=["*"], allow_headers=["*"])
register_error_handlers(app)
app.include_router(health.router, prefix=settings.api_prefix)
app.include_router(users.router, prefix=settings.api_prefix)
Base.metadata.create_all(engine)
app.include_router(auth.router, prefix=settings.api_prefix)
app.include_router(modules.router, prefix=settings.api_prefix)
