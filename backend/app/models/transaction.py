from datetime import datetime
from typing import Optional
from bson import ObjectId
from enum import Enum

class TransactionType(str, Enum):
    income = "income"
    expense = "expense"

class Transaction:
    def __init__(
        self,
        user_id: str,
        type: TransactionType,
        amount: float,
        category: str,
        description: str,
        date: datetime,
        _id: Optional[ObjectId] = None,
        created_at: Optional[datetime] = None,
    ):
        self._id = _id or ObjectId()
        self.user_id = user_id
        self.type = type
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date
        self.created_at = created_at or datetime.utcnow()
    
    def dict(self):
        return {
            "_id": self._id,
            "user_id": self.user_id,
            "type": self.type,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date,
            "created_at": self.created_at,
        }
    
    @staticmethod
    def from_dict(data: dict):
        return Transaction(
            user_id=data.get("user_id"),
            type=data.get("type"),
            amount=data.get("amount"),
            category=data.get("category"),
            description=data.get("description"),
            date=data.get("date"),
            _id=data.get("_id"),
            created_at=data.get("created_at"),
        )
