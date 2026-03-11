def send_whatsapp(customer, policy):

    message = f"""
    Hi {customer.name},

    Your policy is due for renewal.
    Premium: ₹{policy.premium_amount}

    Reply YES to pay.
    """

    return message
"""Simple WhatsApp agent placeholder."""

class WhatsAppAgent:
    def __init__(self, client=None):
        self.client = client

    def handle(self, context: dict):
        print("WhatsAppAgent: handling", context.get("customer_id"))
        return True
