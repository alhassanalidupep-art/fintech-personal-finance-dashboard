from datetime import datetime
from typing import Optional
from bson import ObjectId

class Budget:
    def __init__(
        self,
        user_id: str,
        category: str,
        limit: float,
        month: int,
        year: int,
        _id: Optional[ObjectId] = None,
        created_at: Optional[datetime] = None,
    ):
        self._id = _id or ObjectId()
        self.user_id = user_id
        self.category = category
        self.limit = limit
        self.month = month
        self.year = year
        self.created_at = created_at or datetime.utcnow()
    
    def dict(self):
        return {
            "_id": self._id,
            "user_id": self.user_id,
            "category": self.category,
            "limit": self.limit,
            "month": self.month,
            "year": self.year,
            "created_at": self.created_at,
        }
    
    @staticmethod
    def from_dict(data: dict):
        return Budget(
            user_id=data.get("user_id"),
            category=data.get("category"),
            limit=data.get("limit"),
            month=data.get("month"),
            year=data.get("year"),
            _id=data.get("_id"),
            created_at=data.get("created_at"),
        )
