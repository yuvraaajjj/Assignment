from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import payout_service

router = APIRouter(
    prefix="/payouts",
    tags=["Advance Payouts"]
)


@router.post("/advance")
def process_advance_payouts(
    db: Session = Depends(get_db)
):
    return payout_service.process_advance_payouts(db)