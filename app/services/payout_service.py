from sqlalchemy.orm import Session
from app import models
from app.config import ADVANCE_PERCENTAGE


def process_advance_payouts(db: Session):
    pending_sales = db.query(models.Sale).filter(
        models.Sale.status == "pending",
        models.Sale.advance_paid == False
    ).all()

    processed_sales = []

    for sale in pending_sales:
        advance_amount = sale.earning * ADVANCE_PERCENTAGE
        payout = models.AdvancePayout(
            sale_id=sale.id,
            amount=advance_amount,
            status="transferred"
        )
        db.add(payout)

        sale.advance_paid = True
        sale.advance_amount = advance_amount

        sale.user.withdrawable_balance += advance_amount

        processed_sales.append({
            "sale_id": sale.id,
            "advance_paid": advance_amount
        })

    db.commit()

    return {
        "processed_count": len(processed_sales),
        "processed_sales": processed_sales
    }