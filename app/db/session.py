import os

from app.consts import db

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DB_URL = os.getenv("DATABASE_URL")
DB_POOL_SIZE = int(os.getenv("POOL_SIZE") or db.DB_POOL_SIZE)
DB_POOL_MAX_OVERFLOW = int(os.getenv("POOL_MAX_OVERFLOW") or db.DB_POOL_MAX_OVERFLOW)
DB_POOL_TIMEOUT = int(os.getenv("POOL_TIMEOUT") or db.DB_POOL_TIMEOUT)

if not DB_URL:
    raise RuntimeError("DATABASE_URL is not configured")

engine = create_engine(
    DB_URL, 
    pool_pre_ping=True,
    pool_size=DB_POOL_SIZE,
    max_overflow=DB_POOL_MAX_OVERFLOW,
    pool_timeout=DB_POOL_TIMEOUT,
    pool_recycle=1800
)

Sessionlocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False
)

def get_db():
    db = Sessionlocal()

    try:
        yield db
    finally:
        db.close()