from typing import Optional

from pydantic import BaseModel


class UserRead(BaseModel):
    id: int
    name: str
    email: str
    status: bool


class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    status: bool

class UserUpdate(BaseModel):
    name: Optional[str]
    password: Optional[str]
    status: Optional[bool]
