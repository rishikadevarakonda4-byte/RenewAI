def make_voice_call(customer, policy):

    script = f"""
    Hello {customer.name},
    This is Suraksha Insurance.

    Your policy premium of ₹{policy.premium_amount}
    is due soon.

    Would you like to renew now?
    """

    return script
"""Simple voice agent placeholder (TTS/voice call)."""

class VoiceAgent:
    def __init__(self, tts_client=None):
        self.tts = tts_client

    def handle(self, context: dict):
        print("VoiceAgent: handling", context.get("customer_id"))
        return True
