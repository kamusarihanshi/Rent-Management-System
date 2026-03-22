from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .user import User
    from .unit import Unit


class Property(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    location: str
    user_id: int = Field(foreign_key="user.id")

    owner: Optional["User"] = Relationship(back_populates="properties")
    units: List["Unit"] = Relationship(back_populates="property")