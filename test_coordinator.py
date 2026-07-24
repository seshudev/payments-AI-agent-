from app.agents.coordinator_agent import CoordinatorAgent



class DummyTransaction:

    amount = 25000

    attempts = 5

    country = "Russia"

    failure_reason = "stolen card"



agent = CoordinatorAgent()


result = agent.analyze_transaction(
    DummyTransaction()
)


print(result)