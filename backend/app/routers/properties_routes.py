from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import engine
from app.models import Property
from app.schema import PropertyCreate, PropertyResponse

router = APIRouter(prefix="/properties", tags=["Properties"])


# ➕ CREATE
@router.post("/", response_model=PropertyResponse)
def create_property(data: PropertyCreate):
    with Session(engine) as session:
        prop = Property(**data.dict())
        session.add(prop)
        session.commit()
        session.refresh(prop)
        return prop


# 📥 GET ALL
@router.get("/", response_model=list[PropertyResponse])
def get_properties():
    with Session(engine) as session:
        return session.exec(select(Property)).all()


# 🔍 GET ONE
@router.get("/{property_id}", response_model=PropertyResponse)
def get_property(property_id: int):
    with Session(engine) as session:
        prop = session.get(Property, property_id)
        if not prop:
            raise HTTPException(status_code=404)
        return prop


# ✏️ UPDATE
@router.put("/{property_id}", response_model=PropertyResponse)
def update_property(property_id: int, data: PropertyCreate):
    with Session(engine) as session:
        prop = session.get(Property, property_id)
        if not prop:
            raise HTTPException(status_code=404)

        for key, value in data.dict().items():
            setattr(prop, key, value)

        session.add(prop)
        session.commit()
        session.refresh(prop)
        return prop


# ❌ DELETE
@router.delete("/{property_id}")
def delete_property(property_id: int):
    with Session(engine) as session:
        prop = session.get(Property, property_id)
        if not prop:
            raise HTTPException(status_code=404)

        session.delete(prop)
        session.commit()
        return {"message": "Deleted"}