from langgraph.graph import StateGraph
from agents.orchestrator import orchestrate

class RenewalState(dict):
    pass

def run_orchestrator(state):

    customer = state["customer"]
    policy = state["policy"]

    message = orchestrate(customer, policy)

    return {"message": message}

builder = StateGraph(RenewalState)

builder.add_node("orchestrator", run_orchestrator)

builder.set_entry_point("orchestrator")

graph = builder.compile()
"""A minimal renewal workflow graph representation."""

class RenewalGraph:
    def __init__(self):
        self.steps = []

    def add_step(self, name: str, func):
        self.steps.append((name, func))

    def run(self, context: dict):
        for name, func in self.steps:
            func(context)
        return context
