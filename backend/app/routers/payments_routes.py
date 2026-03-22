from fastapi import APIRouter, HTTPException
from sqlmodel import Session, select
from app.database import engine
from app.models import Payment, Tenant

router = APIRouter(prefix="/payments", tags=["Payments"])


# ➕ CREATE PAYMENT
@router.post("/")
def create_payment(payment: Payment):
    with Session(engine) as session:
        # Optional: ensure tenant exists
        tenant = session.get(Tenant, payment.tenant_id)
        if not tenant:
            raise HTTPException(status_code=404, detail="Tenant not found")

        session.add(payment)
        session.commit()
        session.refresh(payment)
        return payment


# 📥 GET ALL PAYMENTS
@router.get("/")
def get_payments():
    with Session(engine) as session:
        return session.exec(select(Payment)).all()


# 🔍 GET PAYMENT BY ID
@router.get("/{payment_id}")
def get_payment(payment_id: int):
    with Session(engine) as session:
        payment = session.get(Payment, payment_id)
        if not payment:
            raise HTTPException(status_code=404, detail="Payment not found")
        return payment


# ✏️ UPDATE PAYMENT
@router.put("/{payment_id}")
def update_payment(payment_id: int, data: Payment):
    with Session(engine) as session:
        payment = session.get(Payment, payment_id)
        if not payment:
            raise HTTPException(status_code=404, detail="Payment not found")

        for key, value in data.dict().items():
            setattr(payment, key, value)

        session.add(payment)
        session.commit()
        return payment


# ❌ DELETE PAYMENT
@router.delete("/{payment_id}")
def delete_payment(payment_id: int):
    with Session(engine) as session:
        payment = session.get(Payment, payment_id)
        if not payment:
            raise HTTPException(status_code=404, detail="Payment not found")

        session.delete(payment)
        session.commit()
        return {"message": "Payment deleted"}