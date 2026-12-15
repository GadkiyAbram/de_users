from fastapi import FastAPI

from app.api.routes import health

app = FastAPI(
    title="Users Service",
    description="User management microservice",
    version="1.0.0"
)

app.include_router(health.router)
