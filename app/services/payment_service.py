from app.models import Transaction


class PaymentService:


    def create_transaction(
        self,
        db,
        transaction
    ):

        new_transaction = Transaction(
            customer_name=transaction.customer_name,
            amount=transaction.amount,
            status=transaction.status
        )

        db.add(new_transaction)

        db.commit()

        db.refresh(new_transaction)

        return new_transaction



    def get_transactions(
        self,
        db
    ):

        return db.query(
            Transaction
        ).all()