import os


def _has_openai_key():
    return bool(os.getenv("OPENAI_API_KEY"))


def send_email(customer, policy):
    """Generate a renewal email. If OPENAI_API_KEY is set, call OpenAI; otherwise return a safe fallback template.

    This avoids creating an OpenAI client at import time so the module can be imported in environments
    where the API key is not configured (useful for tests and local runs).
    """

    prompt = f"""
    Write a personalized renewal email.

    Customer: {customer.name}
    Policy premium: {policy.premium_amount}
    Language: {customer.language}
    """

    if _has_openai_key():
        try:
            from openai import OpenAI

            client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

            response = client.chat.completions.create(
                model="gpt-4.1",
                messages=[{"role": "user", "content": prompt}],
            )

            return response.choices[0].message.content
        except Exception:
            # If OpenAI call fails for any reason, fall back to a safe template
            pass

    # Fallback template when no API key is available or call fails
    return (
        f"Hello {customer.name},\n\nYour policy premium is {policy.premium_amount}. "
        "Please renew at your earliest convenience.\n\nRegards,\nSuraksha Insurance"
    )
"""Simple email agent placeholder."""

class EmailAgent:
    def __init__(self, smtp_client=None):
        self.smtp = smtp_client

    def handle(self, context: dict):
        # placeholder: send an email based on context
        print("EmailAgent: handling", context.get("customer_id"))
        return True
