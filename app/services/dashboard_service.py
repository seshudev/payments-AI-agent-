from app.models import Transaction


class DashboardService:


    def get_dashboard_stats(self, db):

        transactions = db.query(Transaction).all()


        total_transactions = len(transactions)


        successful = 0
        failed = 0
        fraud_alerts = 0
        total_amount = 0


        for transaction in transactions:

            total_amount += transaction.amount


            if transaction.status == "SUCCESS":
                successful += 1


            elif transaction.status == "FAILED":
                failed += 1


            elif transaction.status == "FRAUD":
                fraud_alerts += 1



        return {

            "total_transactions": total_transactions,

            "successful": successful,

            "failed": failed,

            "fraud_alerts": fraud_alerts,

            "total_amount": total_amount

        }