from pydantic import BaseModel
from typing import Literal

class UserCreate(BaseModel):
    username: str

class UserResponse(BaseModel):
    id: int
    username: str
    withdrawable_balance: float

    class Config:
        from_attributes = True

class SaleCreate(BaseModel):
    user_id: int
    brand: str
    earning: float

class SaleResponse(BaseModel):
    id: int
    user_id: int
    brand: str
    earning: float
    status: str
    advance_paid: bool
    advance_amount: float

    class Config:
        from_attributes = True

class ReconcileSale(BaseModel):
    status: Literal["approved", "rejected"]

class WithdrawalCreate(BaseModel):
    user_id: int

class WithdrawalUpdate(BaseModel):
    status: Literal[
        "success",
        "failed",
        "cancelled",
        "rejected"
    ]