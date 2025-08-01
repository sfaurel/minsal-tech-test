from pydantic import BaseModel, UUID4, EmailStr, field_validator
from datetime import datetime
import re
from typing import Optional


class Phone(BaseModel):
    number: str
    citycode: str
    countrycode: str


class User(BaseModel):
    name: str
    email: EmailStr
    password: str
    phones: list[Phone]

    @field_validator("password")
    @classmethod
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
    modified: Optional[datetime] = None
    last_login: datetime
    token: str
    isactive: bool
