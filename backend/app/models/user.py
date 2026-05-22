from datetime import datetime
from typing import Optional
from bson import ObjectId

class User:
    def __init__(
        self,
        email: str,
        username: str,
        password_hash: str,
        _id: Optional[ObjectId] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        self._id = _id or ObjectId()
        self.email = email
        self.username = username
        self.password_hash = password_hash
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
    
    def dict(self):
        return {
            "_id": self._id,
            "email": self.email,
            "username": self.username,
            "password_hash": self.password_hash,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
    
    @staticmethod
    def from_dict(data: dict):
        return User(
            email=data.get("email"),
            username=data.get("username"),
            password_hash=data.get("password_hash"),
            _id=data.get("_id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
