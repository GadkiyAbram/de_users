FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml .
COPY app/ ./app/
COPY alembic.ini .
COPY migrations/ ./migrations/

RUN pip install --no-cache-dir .

EXPOSE 7003

CMD ["sh", "-c", "exec uvicorn app.main:app --reload --host ${HOST:-0.0.0.0} --port ${PORT:-7003}"]