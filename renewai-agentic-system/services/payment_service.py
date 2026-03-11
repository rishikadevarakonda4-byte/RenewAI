"""Payment service placeholder to manage subscriptions/renewals."""

class PaymentService:
    def charge(self, customer_id: str, amount: float) -> bool:
        print(f"Charging {customer_id} amount={amount}")
        return True
