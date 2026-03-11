def critique_message(message):

    banned_words = ["guaranteed return", "investment profit"]

    for word in banned_words:
        if word in message.lower():
            return False
    
    return True
"""Critique agent for evaluating proposed messages or actions."""

class CritiqueAgent:
    def __init__(self, evaluator=None):
        self.evaluator = evaluator

    def handle(self, context: dict):
        # evaluate proposed plan in context
        print("CritiqueAgent: evaluating")
        return {"score": 1.0}
