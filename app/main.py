from fastapi import FastAPI
from app.database import Base
from app.database import engine
import app.models
from app.routes import payouts, users, withdrawals
from app.routes import sales

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="User Payout Management System"
)

app.include_router(users.router)
app.include_router(sales.router)
app.include_router(payouts.router)
app.include_router(withdrawals.router)


@app.get("/")
def home():
    return {
        "message": "User Payout System Running"
    }