class RetryAgent:


    def analyze(self, transaction):


        result = {}


        failure = transaction.failure_reason.lower()


        if "gateway" in failure:

            result["retry_allowed"] = True

            result["max_attempts"] = 3

            result["retry_after"] = "5 minutes"



        elif "insufficient" in failure:

            result["retry_allowed"] = False

            result["reason"] = "Insufficient funds"



        elif "invalid card" in failure:

            result["retry_allowed"] = False

            result["reason"] = "Request new payment method"



        else:

            result["retry_allowed"] = False

            result["reason"] = "Manual investigation"



        return result