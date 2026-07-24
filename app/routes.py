from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app import models

from app.schemas import TransactionCreate
from app.schemas import TransactionResponse

from app.services.payment_service import PaymentService
from app.agents.payment_agent import PaymentAgent

from app.agents.retry_agent import RetryAgent
from app.agents.fraud_agent import FraudAgent

from app.agents.coordinator_agent import CoordinatorAgent


coordinator = CoordinatorAgent()

fraud_agent = FraudAgent()

retry_agent = RetryAgent()


router = APIRouter()

service = PaymentService()

agent = PaymentAgent()

@router.get("/transactions/{transaction_id}/decision")
def transaction_decision(
    transaction_id:int,
    db:Session=Depends(get_db)
):


    transaction = db.query(
        models.Transaction
    ).filter(
        models.Transaction.id == transaction_id
    ).first()


    if transaction is None:

        return {
            "error":"Transaction not found"
        }


    return coordinator.analyze_transaction(
        transaction
    )

@router.post(
    "/transactions",
    response_model=TransactionResponse
)
def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db)
):

    return service.create_transaction(db, transaction)


@router.get(
    "/transactions",
    response_model=list[TransactionResponse]
)
def get_transactions(
    db: Session = Depends(get_db)
):

    return service.get_transactions(db)


@router.get("/transactions/{transaction_id}/explain")
def explain_transaction(
        transaction_id:int,
        db:Session = Depends(get_db)
):


    transaction = db.query(
        models.Transaction
    ).filter(
        models.Transaction.id == transaction_id
    ).first() 

@router.get("/transactions/{transaction_id}/retry")
def retry_decision(transaction_id: int,
                   db: Session = Depends(get_db)):

    transaction = db.query(models.Transaction).filter(
        models.Transaction.id == transaction_id
    ).first()

    if transaction is None:
        return {"error": "Transaction not found"}

    return retry_agent.should_retry(transaction)

@router.get("/transactions/{transaction_id}/fraud")
def fraud_check(
    transaction_id: int,
    db: Session = Depends(get_db)
):

    transaction = db.query(
        models.Transaction
    ).filter(
        models.Transaction.id == transaction_id
    ).first()

    if transaction is None:

        return {
            "error": "Transaction not found"
        }

    return fraud_agent.analyze(transaction)

    if transaction is None:

        return {
            "error":"Transaction not found"
        }


    explanation = agent.analyze_transaction(
        transaction
    )


    return {

        "transaction_id":transaction_id,

        "AI_analysis":explanation

    }