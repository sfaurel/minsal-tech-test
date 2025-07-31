from fastapi import APIRouter, status
from pydantic import BaseModel, UUID4, EmailStr, validator
from datetime import datetime
import re


class Phone(BaseModel):
    number: str
    citycode: str
    countrycode: str


class User(BaseModel):
    name: str
    email: EmailStr
    password: str
    phones: list[Phone]

    @validator("password")
    def validate_password(cls, password: str):
        if not re.search(r"[a-z]", password):
            raise ValueError(
                "La contraseña debe tener al menos una mayúscula, 2 dígitos y una minúscula.")
        if not re.search(r"[A-Z]", password):
            raise ValueError(
                "La contraseña debe tener al menos una mayúscula, 2 dígitos y una minúscula.")
        if len(re.findall(r"\d", password)) < 2:
            raise ValueError(
                "La contraseña debe tener al menos una mayúscula, 2 dígitos y una minúscula.")
        return password


class CreateUserResponse(BaseModel):
    id: UUID4
    created: datetime
    modified: datetime
    last_login: datetime
    token: str
    isactive: bool


class ErrorResponse(BaseModel):
    mensaje: str


router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={
        status.HTTP_404_NOT_FOUND: {"model": ErrorResponse},
        status.HTTP_422_UNPROCESSABLE_ENTITY: {"model": ErrorResponse},
        status.HTTP_200_OK: {"model": CreateUserResponse},
    },
)


@router.post("/")
async def read_user(user: User): User
pass
