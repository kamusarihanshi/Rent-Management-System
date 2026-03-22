from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional


class Tenant(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    rent_amount: float

    unit_id: int = Field(foreign_key="unit.id")

    unit: Optional["Unit"] = Relationship(back_populates="tenants")
    payments: List["Payment"] = Relationship(back_populates="tenant")