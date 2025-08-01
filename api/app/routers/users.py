from fastapi import APIRouter, status
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from app.services.user import create_user, get_user_by_email
from app.schemas.user import User as User, CreateUserResponse


class ErrorResponse(BaseModel):
    mensaje: str


router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={
        status.HTTP_404_NOT_FOUND: {"model": ErrorResponse},
        status.HTTP_422_UNPROCESSABLE_ENTITY: {"model": ErrorResponse},
        status.HTTP_409_CONFLICT: {"model": ErrorResponse},
        status.HTTP_201_CREATED: {"model": CreateUserResponse},
    },
)


@router.post("/")
async def read_user(user: User):
    existing = await get_user_by_email(user.email)

    if existing:
        return JSONResponse(
                status_code=status.HTTP_409_CONFLICT,
                content={"mensaje": "El correo ya registrado"}
            )
    new_user = await create_user(user)

    return CreateUserResponse(
        id=str(new_user.id),
        created=new_user.created_at,
        modified=new_user.modified_at,
        last_login=new_user.last_login,
        token=new_user.token,
        isactive=new_user.is_active
    )
