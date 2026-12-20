from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    login: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    contact_id: Mapped[int] = mapped_column(ForeignKey("contacts.id"), unique=True, nullable=True)
    verified: Mapped[bool] = mapped_column(bool, nullable=False, unique=False)