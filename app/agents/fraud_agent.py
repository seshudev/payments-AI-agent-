class FraudAgent:

    def analyze(self, transaction):

        score = 0

        reasons = []

        # Rule 1: Large amount
        if transaction.amount > 10000:
            score += 40
            reasons.append("High transaction amount")

        # Rule 2: Many failures
        if hasattr(transaction, "attempts") and transaction.attempts >= 3:
            score += 30
            reasons.append("Multiple failed attempts")

        # Rule 3: International transaction
        if hasattr(transaction, "country") and transaction.country != "USA":
            score += 20
            reasons.append("International payment")

        # Rule 4: Failure reason
        if "stolen" in transaction.failure_reason.lower():
            score += 40
            reasons.append("Possible stolen card")

        # Decide risk level
        if score >= 70:
            risk = "HIGH"

        elif score >= 40:
            risk = "MEDIUM"

        else:
            risk = "LOW"

        return {

            "risk_score": score,

            "risk_level": risk,

            "reasons": reasons

        }