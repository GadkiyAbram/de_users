from sqlalchemy.orm import Session

class DatabaseSession:
    def __init__(self, session: Session):
        self._session = session

    # Simpe function to execute the POST/PUT/DELETE query
    def exec(self, query):
        try:
            result = self._execute(query)
            self._commit()

            return result
        except Exception:
            self._rollback()

            raise

    # Simpe function to execute the GET query, no commit
    def exec_scalar_or_none(self, query):
        try:
            result = self._session.execute(query).scalar_one_or_none()

            return result
        except Exception:
            raise

    def exec_multiple(self, queries: list):
        try:
            results = []

            for query in queries:
                result = self.exec(query)

                results.append(result)

            self._commit()

            return results
        except Exception:
            self._rollback()

            raise

    def _execute(self, query):
        self._session.execute(query)

    def _rollback(self):
        self._session.rollback()

    def _commit(self):
        self._session.commit()