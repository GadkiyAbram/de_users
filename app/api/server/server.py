import os
import logging

from fastapi import FastAPI, APIRouter, Request

from app.api.routes.service import health
from app.api.routes.users import users

def create() -> FastAPI:
    prefix = os.getenv("PREFIX", "/api/v1")

    server = FastAPI(
        title="Users service",
        description="Users management service",
        version="1.0.0"
    )

    api_router = APIRouter(prefix=prefix)

    include_routes(api_router)

    server.include_router(api_router)

    return server

# Function is uncluding all the routers
def include_routes(api_router: APIRouter) -> None:
    api_router.include_router(health.router)
    api_router.include_router(users.router)

