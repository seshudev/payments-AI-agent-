from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import TransactionCreate, TransactionResponse
from app.services.payment_service import PaymentService


router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


service = PaymentService()


@router.get("/")
def get_transactions(
    db: Session = Depends(get_db)
):

    return service.get_transactions(db)



@router.post("/")
def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db)
):

    return service.create_transaction(
        db,
        transaction
    )