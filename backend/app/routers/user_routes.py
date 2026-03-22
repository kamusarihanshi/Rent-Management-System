from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from fastapi.security import OAuth2PasswordBearer

from app.database import engine
from app.models import User
from app.auth import hash_password, verify_password, create_access_token, decode_token
from app.schema import UserCreate, UserResponse

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# 🔐 REGISTER
@router.post("/register", response_model=UserResponse)
def register(user: UserCreate):
    with Session(engine) as session:
        existing = session.exec(select(User).where(User.email == user.email)).first()
        if existing:
            raise HTTPException(status_code=400, detail="User exists")

        db_user = User(
            name=user.name,
            email=user.email,
            password=user.password,  # ✅ NO HASHING
            role=user.role
        )

        session.add(db_user)
        session.commit()
        session.refresh(db_user)

        return db_user


# 🔐 LOGIN

@router.post("/login")
def login(user_data: UserCreate):
    with Session(engine) as session:
        user = session.exec(
            select(User).where(User.email == user_data.email)
        ).first()

        if not user or user.password != user_data.password:
            raise HTTPException(status_code=401, detail="Invalid credentials")

        token = create_access_token({
            "sub": str(user.id),
            "role": user.role
        })

        return {"access_token": token, "token_type": "bearer"}


# 👤 CURRENT USER
def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = decode_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")

    return payload


# 👮 ROLE CHECK
def require_role(required_role: str):
    def role_checker(user=Depends(get_current_user)):
        if user["role"] != required_role:
            raise HTTPException(status_code=403, detail="Not authorized")
        return user
    return role_checker