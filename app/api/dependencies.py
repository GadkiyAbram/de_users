from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories.users import UserRepository
from app.db.database_session import DatabaseSession

def _get_database_session(
    db: Session = Depends(get_db)
) -> DatabaseSession:
    return DatabaseSession(db)


def get_user_repository(
    db: DatabaseSession = Depends(_get_database_session)
) -> UserRepository:
    return UserRepository(db)