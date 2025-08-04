import os
from typing import Optional

from dotenv import load_dotenv
from sqlmodel import Field, Session, SQLModel, create_engine

load_dotenv(override=True)

engine = create_engine(os.getenv("DATABASE_URL"))


def get_db_session():
    with Session(engine) as session:
        yield session


class Users(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: Optional[str] = Field(default=None)
    email: Optional[str] = Field(default=None, unique=True)
    password: Optional[str] = Field(default=None)
    status: Optional[bool] = Field(default=True)
