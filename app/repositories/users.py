from sqlalchemy import select, insert

from app.db.database_session import DatabaseSession
from app.db.models.user import User
from app.db.models.contact import Contact

class UserRepository:
    def __init__(self, db: DatabaseSession):
        self.db = db

    def get_by_login(self, login: str) -> User | None:

        query = select(User).where(User.login == login)

        return self.db.exec(query).scalar_one_or_none()

    def find_user_by_login(self, login: str) -> User | None:
        find_q = select(User.login).where(User.login == login)

        result = self.db.exec_scalar_or_none(find_q)

        return result or None

    def find_contact_by_login(self, email: str) -> User | None:
        find_q = select(Contact.email).where(Contact.email == email)

        result = self.db.exec_scalar_or_none(find_q)

        return result or None


    def create_by_login(
            self, 
            login: str, 
            first_name: str, 
            last_name: str
            ) -> bool | None:
        user_exists = self.find_user_by_login(login=login)
        contact_exists = self.find_contact_by_login(email=login)

        if (user_exists is not None) or (contact_exists is not None):
            return False
        
        create_user_q = insert(User).values(login=login)
        create_contact_q = insert(Contact).values(
            first_name=first_name, 
            last_name=last_name, 
            email=login
        )

        result = self.db.exec(create_user_q)
        result = self.db.exec(create_contact_q)

        return result