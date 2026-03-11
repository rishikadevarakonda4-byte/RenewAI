"""CRM service placeholder to fetch/update customer records."""
from typing import Dict

class CRMService:
    def __init__(self):
        self._store = {}

    def get_customer(self, customer_id: str) -> Dict:
        return self._store.get(customer_id)

    def upsert_customer(self, customer_id: str, data: Dict):
        self._store[customer_id] = data
        return self._store[customer_id]
