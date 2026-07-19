from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import schemas
from app.services import withdrawal_service

router = APIRouter(
    prefix="/withdrawals",
    tags=["Withdrawals"]
)


@router.post("/")
def withdraw(
    payload: schemas.WithdrawalCreate,
    db: Session = Depends(get_db)
):
    return withdrawal_service.withdraw(
        db,
        payload.user_id,
    )


@router.patch("/{withdrawal_id}")
def update_status(

    withdrawal_id: int,
    payload: schemas.WithdrawalUpdate,
    db: Session = Depends(get_db)
):
    return withdrawal_service.update_withdrawal_status(
        db,
        withdrawal_id,
        payload.status
    )