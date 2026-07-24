from app.agents.fraud_agent import FraudAgent
from app.agents.retry_agent import RetryAgent


class CoordinatorAgent:


    def __init__(self):

        self.fraud_agent = FraudAgent()

        self.retry_agent = RetryAgent()



    def analyze_transaction(self, transaction):


        fraud_result = self.fraud_agent.analyze(
            transaction
        )


        retry_result = self.retry_agent.analyze(
            transaction
        )


        result = {

            "transaction_id": getattr(
                transaction,
                "id",
                None
            ),


            "fraud_analysis": fraud_result,


            "retry_analysis": retry_result

        }



        if fraud_result["risk_level"] == "HIGH":

            result["final_action"] = "MANUAL_REVIEW"



        elif retry_result["retry_allowed"]:

            result["final_action"] = "RETRY_PAYMENT"



        else:

            result["final_action"] = "PROCESS_PAYMENT"



        return result