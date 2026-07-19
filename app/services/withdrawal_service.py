from datetime import datetime, timedelta
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app import models


def withdraw(db: Session, user_id: int):

    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    amount = user.withdrawable_balance

    if amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="No balance available for withdrawal"
        )

    if user.last_withdrawal_at:
        next_allowed = user.last_withdrawal_at + timedelta(hours=24)
        if datetime.now() < next_allowed:
            raise HTTPException(
                status_code=400,
                detail="Only one withdrawal allowed every 24 hours"
            )

    withdrawal = models.Withdrawal(
        user_id=user.id,
        amount=amount,
        status="pending"
    )

    db.add(withdrawal)

    user.withdrawable_balance -= amount
    user.last_withdrawal_at = datetime.now()

    db.commit()
    db.refresh(withdrawal)

    return withdrawal

def update_withdrawal_status(
    db: Session,
    withdrawal_id: int,
    new_status: str
):
    withdrawal = db.query(models.Withdrawal).filter(
        models.Withdrawal.id == withdrawal_id
    ).first()

    if not withdrawal:
        raise HTTPException(
            status_code=404,
            detail="Withdrawal not found"
        )

    if withdrawal.status != "pending":
        raise HTTPException(
            status_code=400,
            detail="Withdrawal already processed"
        )

    withdrawal.status = new_status

    if new_status in [
        "failed",
        "cancelled",
        "rejected"
    ]:
        user = db.query(models.User).filter(
            models.User.id == withdrawal.user_id
        ).first()

        user.withdrawable_balance += withdrawal.amount

    db.commit()
    db.refresh(withdrawal)

    return withdrawal