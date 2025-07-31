from fastapi import APIRouter
from pydantic import BaseModel, UUID4, EmailStr
from datetime import datetime


class Phone(BaseModel):
    number: str
    citycode: str
    countrycode: str


class User(BaseModel):
    name: str
    email: EmailStr
    password: str
    phones: list[Phone]


class CreateUserResponse(BaseModel):
    id: UUID4
    created: datetime
    modified: datetime
    last_login: datetime
    token: str
    isactive: bool


class ErrorResponse(BaseModel):
    mensaje: str


UserResponses = {
    404: {"mensaje": "Not found"},
    422: {"mensaje": "Error de validación"},
    200: CreateUserResponse,
},

router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={
        404: {"model": ErrorResponse},
        422: {"model": ErrorResponse},
        200: {"model": CreateUserResponse},
    },
)


@router.post("/")
async def read_user(user: User): User
pass
