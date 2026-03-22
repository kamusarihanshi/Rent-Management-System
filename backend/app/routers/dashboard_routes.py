from fastapi import APIRouter
from sqlmodel import Session, select
from app.database import engine
from app.models import Payment, Tenant

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/")
def dashboard():
    with Session(engine) as session:
        payments = session.exec(select(Payment)).all()
        tenants = session.exec(select(Tenant)).all()

        total_collected = sum(p.amount_paid for p in payments)
        total_rent_expected = sum(t.rent_amount for t in tenants)

        total_balance = total_rent_expected - total_collected

        return {
            "total_collected": total_collected,
            "total_expected": total_rent_expected,
            "total_balance": total_balance,
            "total_tenants": len(tenants),
            "total_payments": len(payments)
        }