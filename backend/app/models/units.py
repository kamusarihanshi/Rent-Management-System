from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional


class Unit(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    unit_number: str
    rent_amount: float

    property_id: int = Field(foreign_key="property.id")

    property: Optional["Property"] = Relationship(back_populates="units")
    tenants: List["Tenant"] = Relationship(back_populates="unit")