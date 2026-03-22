from pydantic import BaseModel, ConfigDict
from enum import Enum
from typing import Optional


class UserRole(str, Enum):
    admin = "admin"
    manager = "manager"


# 🔐 REQUEST (Register)
class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: UserRole


# 🔐 RESPONSE (Hide password)
class UserResponse(BaseModel):
    id: Optional[int]
    name: str
    email: str
    role: UserRole

    model_config = ConfigDict(from_attributes=True)


class PropertyCreate(BaseModel):
    name: str
    location: str
    user_id: int

class PropertyResponse(BaseModel):
    id: Optional[int]
    name: str
    location:str
    user_id: int

    model_config = ConfigDict(from_attributes=True)

class TenantCreate(BaseModel):
    name: str
    rent_amount: float
    unit_id: int

class TenantResponse(BaseModel):
    id: Optional[int]
    name: str
    rent_amount: float
    unit_id: int

    model_config = ConfigDict(from_attributes=True)


class PaymentCreate(BaseModel):
    amount_paid: float
    tenant_id: int
class PaymentResponse(BaseModel):
    id: Optional[int]
    amount_paid:float
    tenant_id: int 

    model_config = ConfigDict(from_attributes=True)