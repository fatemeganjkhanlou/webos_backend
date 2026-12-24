from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# اتصال به پایگاه داده‌ی فایلی
engine = create_engine("sqlite:///./webos.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


# برای هر درخواست یک اتصال باز و در پایان بسته می‌شود
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
