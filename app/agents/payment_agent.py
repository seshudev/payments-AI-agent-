from app.llm.openai_client import ask_llm
from app.llm.prompts import PAYMENT_ANALYSIS_PROMPT
from app.rag.retriever import retrieve_context


class PaymentAgent:


    def analyze_transaction(
            self,
            transaction
    ):


        context = retrieve_context(
            transaction.failure_reason
        )


        prompt = f"""

Transaction Details:

Customer:
{transaction.customer}

Amount:
{transaction.amount}

Status:
{transaction.status}

Failure Reason:
{transaction.failure_reason}


Relevant Payment Policy:

{context}


Based on the transaction and policy,
provide recommendation.

"""


        response = ask_llm(prompt)


        return response