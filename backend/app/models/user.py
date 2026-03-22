from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional
from enum import Enum


class UserRole(str, Enum):
    admin = "admin"
    manager = "manager"


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str
    password: str   #
    role: UserRole = Field(default=UserRole.manager)

    properties: List["Property"] = Relationship(back_populates="owner")