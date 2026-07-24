from pydantic import (
    BaseModel,
    EmailStr
)


class UserCreate(
    BaseModel
):
    username: str
    full_name: str
    email: EmailStr
    password: str


class LoginRequest(
    BaseModel
):
    email: EmailStr
    password: str