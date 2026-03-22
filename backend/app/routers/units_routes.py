from fastapi import APIRouter, HTTPException
from sqlmodel import Session, select
from app.database import engine
from app.models import Unit

router = APIRouter(prefix="/units", tags=["Units"])


# ➕ CREATE
@router.post("/")
def create_unit(unit: Unit):
    with Session(engine) as session:
        session.add(unit)
        session.commit()
        session.refresh(unit)
        return unit


# 📥 GET ALL
@router.get("/")
def get_units():
    with Session(engine) as session:
        return session.exec(select(Unit)).all()


# 🔍 GET ONE
@router.get("/{unit_id}")
def get_unit(unit_id: int):
    with Session(engine) as session:
        unit = session.get(Unit, unit_id)
        if not unit:
            raise HTTPException(status_code=404)
        return unit


# ✏️ UPDATE
@router.put("/{unit_id}")
def update_unit(unit_id: int, data: Unit):
    with Session(engine) as session:
        unit = session.get(Unit, unit_id)
        if not unit:
            raise HTTPException(status_code=404)

        for key, value in data.dict().items():
            setattr(unit, key, value)

        session.add(unit)
        session.commit()
        return unit


# ❌ DELETE
@router.delete("/{unit_id}")
def delete_unit(unit_id: int):
    with Session(engine) as session:
        unit = session.get(Unit, unit_id)
        if not unit:
            raise HTTPException(status_code=404)

        session.delete(unit)
        session.commit()
        return {"message": "Deleted"}