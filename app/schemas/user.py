from sqlmodel import SQLModel, Field
from pydantic import field_validator

class UserCreate(SQLModel):
    email: str
    password: str = Field(min_length=1, max_length=72)

    @field_validator('password')
    @classmethod
    def password_must_be_ascii(cls, v: str) -> str:
        if not v.isascii():
            raise ValueError('Password must contain only ASCII characters')
        return v


class UserLogin(SQLModel):
    email: str
    password: str = Field(min_length=1, max_length=72)

    @field_validator('password')
    @classmethod
    def password_must_be_ascii(cls, v: str) -> str:
        if not v.isascii():
            raise ValueError('Password must contain only ASCII characters')
        return v


class UserRead(SQLModel):
    id: int
    email: str
