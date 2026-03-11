"""Simple in-memory customer interaction memory store.

This implements customer intent memory described in the architecture.
"""

memory_store = {}

def save_interaction(customer_id, message):
    if customer_id not in memory_store:
        memory_store[customer_id] = []
    
    memory_store[customer_id].append(message)


def get_history(customer_id):
    return memory_store.get(customer_id, [])
"""Simple in-memory customer memory store."""

class CustomerMemory:
    def __init__(self):
        self._mem = {}

    def get(self, customer_id: str):
        return self._mem.get(customer_id)

    def set(self, customer_id: str, data: dict):
        self._mem[customer_id] = data

    def append_event(self, customer_id: str, event: dict):
        self._mem.setdefault(customer_id, {}).setdefault("events", []).append(event)
