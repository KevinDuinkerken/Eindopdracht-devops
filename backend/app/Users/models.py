from datetime import datetime, timezone
from sqlmodel import SQLModel, Field


class UserBase(SQLModel):
    username: str
    email: str


class User(UserBase, table=True):
    user_id: int | None = Field(default=None, primary_key=True)
    password_hash: str
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class UserCreate(UserBase):
    password_hash: str


class UserUpdate(UserBase):
    pass


class UserRead(UserBase):
    user_id: int
    created_at: datetime
