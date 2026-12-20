from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    login: str = Field(
        min_length=3,
        max_length=100
    ),
    first_name: str = Field(
        min_length=3,
        max_length=100
    ),
    last_name: str = Field(
        min_length=3,
        max_length=100
    )