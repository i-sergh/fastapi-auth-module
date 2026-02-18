from fastapi import Form
from pydantic import BaseModel
from typing import Annotated


class User(BaseModel):
    id:int
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None


class UserInDB(User):
    hashed_password: str


class CreateUserRequest(BaseModel):
    username: str | Annotated[str, Form()]
    password: str | Annotated[str, Form()]


class CreateUserRequestForm(BaseModel):
    username: str #| Annotated[str, Form()]
    fullname: str
    email: str
    password: str #| Annotated[str, Form()]
