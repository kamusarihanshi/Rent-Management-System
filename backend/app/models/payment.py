from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime




class Payment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    amount_paid: float
    tenant_id: int = Field(foreign_key="tenant.id")
    payment_date: datetime = Field(default_factory=datetime.utcnow)

    tenant: Optional["Tenant"] = Relationship(back_populates="payments")