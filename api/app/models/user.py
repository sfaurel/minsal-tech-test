from beanie import Document
from pydantic import EmailStr, Field
from typing import Optional
from datetime import datetime
from uuid import UUID, uuid4


class User(Document):
    id: UUID = Field(default_factory=uuid4)
    email: EmailStr
    name: str
    hashed_password: str
    token: Optional[str] = "provided_token"
    is_active: bool = True
    last_login: datetime = Field(default_factory=datetime.now)
    created_at: datetime = Field(default_factory=datetime.now)
    modified_at: Optional[datetime] = None

    class Settings:
        name = "users"
