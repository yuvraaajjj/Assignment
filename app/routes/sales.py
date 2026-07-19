from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import schemas
from app.services import sale_service
from app.schemas import ReconcileSale

router = APIRouter(
    prefix="/sales",
    tags=["Sales"]
)


@router.post(
    "/",
    response_model=schemas.SaleResponse
)
def create_sale(
    sale: schemas.SaleCreate,
    db: Session = Depends(get_db)
):
    return sale_service.create_sale(
        db,
        sale
    )


@router.get(
    "/",
    response_model=list[schemas.SaleResponse]
)
def get_sales(
    db: Session = Depends(get_db)
):
    return sale_service.get_sales(db)

@router.patch("/{sale_id}/reconcile")
def reconcile_sale(

    sale_id: int,
    payload: ReconcileSale,
    db: Session = Depends(get_db)

):
    return sale_service.reconcile_sale(
        db,
        sale_id,
        payload.status
    )