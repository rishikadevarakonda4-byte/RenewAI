from pydantic import BaseModel


class Customer(BaseModel):
    customer_id: str
    name: str
    language: str
    preferred_channel: str
    preferred_time: str


class Policy(BaseModel):
    policy_id: str
    premium_amount: float
    due_date: str
    product_type: str
"""Pydantic models for customers and policies."""
from pydantic import BaseModel
from typing import Optional

class Customer(BaseModel):
    id: str
    name: str
    email: Optional[str]
    phone: Optional[str]
    status: Optional[str] = "active"

class Policy(BaseModel):
    id: str
    customer_id: str
    product: str
    premium: float
    renewal_date: str
