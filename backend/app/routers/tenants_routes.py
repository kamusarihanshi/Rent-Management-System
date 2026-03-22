from fastapi import APIRouter, HTTPException
from sqlmodel import Session, select
from app.database import engine
from app.models import Tenant

router = APIRouter(prefix="/tenants", tags=["Tenants"])


# ➕ CREATE
@router.post("/")
def create_tenant(tenant: Tenant):
    with Session(engine) as session:
        session.add(tenant)
        session.commit()
        session.refresh(tenant)
        return tenant


# 📥 GET ALL
@router.get("/")
def get_tenants():
    with Session(engine) as session:
        return session.exec(select(Tenant)).all()


# 🔍 GET ONE
@router.get("/{tenant_id}")
def get_tenant(tenant_id: int):
    with Session(engine) as session:
        tenant = session.get(Tenant, tenant_id)
        if not tenant:
            raise HTTPException(status_code=404)
        return tenant


# ✏️ UPDATE
@router.put("/{tenant_id}")
def update_tenant(tenant_id: int, data: Tenant):
    with Session(engine) as session:
        tenant = session.get(Tenant, tenant_id)
        if not tenant:
            raise HTTPException(status_code=404)

        for key, value in data.dict().items():
            setattr(tenant, key, value)

        session.add(tenant)
        session.commit()
        return tenant


# ❌ DELETE
@router.delete("/{tenant_id}")
def delete_tenant(tenant_id: int):
    with Session(engine) as session:
        tenant = session.get(Tenant, tenant_id)
        if not tenant:
            raise HTTPException(status_code=404)

        session.delete(tenant)
        session.commit()
        return {"message": "Deleted"}