from agents.email_agent import send_email
from agents.whatsapp_agent import send_whatsapp
from agents.voice_agent import make_voice_call

def orchestrate(customer, policy):

    if customer.preferred_channel == "email":
        return send_email(customer, policy)

    if customer.preferred_channel == "whatsapp":
        return send_whatsapp(customer, policy)

    return make_voice_call(customer, policy)
"""Orchestrator to coordinate agents in renewal workflows."""
from typing import List

class Orchestrator:
    def __init__(self, agents: List[object]):
        self.agents = agents

    def run(self, context: dict):
        """Run each agent in sequence with the given context."""
        for agent in self.agents:
            agent.handle(context)
        return context
