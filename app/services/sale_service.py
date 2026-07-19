from sqlalchemy.orm import Session
from app import models


def create_sale(db: Session, sale):

    new_sale = models.Sale(
        user_id=sale.user_id,
        brand=sale.brand,
        earning=sale.earning,
        status="pending"
    )

    db.add(new_sale)
    db.commit()
    db.refresh(new_sale)

    return new_sale


def get_sales(db: Session):
    return db.query(models.Sale).all()


def get_sale(db: Session, sale_id: int):
    return db.query(models.Sale).filter(
        models.Sale.id == sale_id
    ).first()

from fastapi import HTTPException
from app import models


def reconcile_sale(db, sale_id: int, new_status: str):

    sale = db.query(models.Sale).filter(
        models.Sale.id == sale_id
    ).first()

    if not sale:
        raise HTTPException(
            status_code=404,
            detail="Sale not found"
        )

    # Prevent reconciling twice
    if sale.status != "pending":
        raise HTTPException(
            status_code=400,
            detail="Sale already reconciled"
        )

    user = sale.user

    if new_status == "approved":
        remaining = sale.earning - sale.advance_amount
        user.withdrawable_balance += remaining
        payout = models.FinalPayout(
            sale_id=sale.id,
            user_id=user.id,
            amount=remaining
        )

        db.add(payout)

    elif new_status == "rejected":
        adjustment = sale.advance_amount
        user.withdrawable_balance -= adjustment

        payout = models.FinalPayout(
            sale_id=sale.id,
            user_id=user.id,
            amount=-adjustment
        )

        db.add(payout)

    else:
        raise HTTPException(
            status_code=400,
            detail="Invalid status"
        )

    sale.status = new_status

    db.commit()
    db.refresh(sale)

    return {
        "message": "Sale reconciled successfully",
        "sale_id": sale.id,
        "status": sale.status,
        "current_balance": user.withdrawable_balance
    }