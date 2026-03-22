from fastapi import FastAPI
from sqlmodel import SQLModel
from app.database import engine

# import models (VERY IMPORTANT)
from app.models import *

app = FastAPI()



from app.routers import (
    user_routes,
    properties_routes,
    units_routes,
    tenants_routes,
    payments_routes,
    dashboard_routes,
   
   
)

app.include_router(user_routes.router, prefix="/users", tags=["Users"])
app.include_router(properties_routes.router, prefix="/properties", tags=["Properties"])
app.include_router(units_routes.router, prefix="/units", tags=["Units"])
app.include_router(tenants_routes.router, prefix="/tenants", tags=["Tenants"])
app.include_router(payments_routes.router, prefix="/payments", tags=["Payments"])
app.include_router(dashboard_routes.router, prefix="/dashboard", tags=["Dashboard"])



@app.get("/")
def root():
    return {"message": "API is working 🚀"}

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)