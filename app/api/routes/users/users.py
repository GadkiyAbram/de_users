from fastapi import APIRouter, Depends, HTTPException,status
from app.api.dependencies import get_user_repository
from app.repositories.users import UserRepository
from app.consts.http_codes import NOT_FOUND
from app.api.schemas.users import UserCreate

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/{login}")
def get_by_login(
    login: str,
    repo: UserRepository = Depends(get_user_repository),
):
    user = repo.get_by_login(login=login)

    if user is None:
        # raise HTTPException(
        #     status_code=NOT_FOUND,
        #     detail="User not found"
        # )

        return {
            "result": "User not found"
        }

    return user

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_by_login(
    user_data: UserCreate,
    repo: UserRepository = Depends(get_user_repository),
):
    result = repo.create_by_login(
        login=user_data.login, 
        first_name=user_data.first_name,
        last_name=user_data.last_name
        )

    if result is False:
        return {
            "result": f"User with login {user_data.login} already exists"
        }

    return {
        "result": f"User with login {user_data.login} inserted"
    }