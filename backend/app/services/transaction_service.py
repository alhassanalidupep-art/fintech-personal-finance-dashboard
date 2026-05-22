from motor.motor_asyncio import AsyncDatabase
from bson import ObjectId
from typing import List
from datetime import datetime
from app.models.transaction import Transaction
from app.schemas.schemas import TransactionCreate, TransactionUpdate

class TransactionService:
    def __init__(self, db: AsyncDatabase):
        self.db = db
        self.collection = db["transactions"]
    
    async def create_transaction(self, user_id: str, transaction: TransactionCreate) -> Transaction:
        """Create a new transaction"""
        transaction_dict = {
            "user_id": user_id,
            "type": transaction.type,
            "amount": transaction.amount,
            "category": transaction.category,
            "description": transaction.description,
            "date": transaction.date,
        }
        
        result = await self.collection.insert_one(transaction_dict)
        transaction_dict["_id"] = result.inserted_id
        
        return Transaction.from_dict(transaction_dict)
    
    async def get_user_transactions(self, user_id: str, limit: int = 50, skip: int = 0) -> List[Transaction]:
        """Get all transactions for a user"""
        cursor = self.collection.find({"user_id": user_id}).skip(skip).limit(limit).sort("date", -1)
        transactions = await cursor.to_list(length=limit)
        return [Transaction.from_dict(t) for t in transactions]
    
    async def get_transaction(self, transaction_id: str, user_id: str) -> Transaction:
        """Get a specific transaction"""
        transaction_dict = await self.collection.find_one({
            "_id": ObjectId(transaction_id),
            "user_id": user_id
        })
        if not transaction_dict:
            return None
        return Transaction.from_dict(transaction_dict)
    
    async def update_transaction(self, transaction_id: str, user_id: str, transaction_update: TransactionUpdate) -> Transaction:
        """Update a transaction"""
        update_data = transaction_update.dict(exclude_unset=True)
        
        result = await self.collection.find_one_and_update(
            {"_id": ObjectId(transaction_id), "user_id": user_id},
            {"$set": update_data},
            return_document=True
        )
        
        if not result:
            return None
        return Transaction.from_dict(result)
    
    async def delete_transaction(self, transaction_id: str, user_id: str) -> bool:
        """Delete a transaction"""
        result = await self.collection.delete_one({
            "_id": ObjectId(transaction_id),
            "user_id": user_id
        })
        return result.deleted_count > 0
    
    async def get_transaction_summary(self, user_id: str) -> dict:
        """Get transaction summary for a user"""
        pipeline = [
            {"$match": {"user_id": user_id}},
            {
                "$group": {
                    "_id": "$type",
                    "total": {"$sum": "$amount"}
                }
            }
        ]
        
        result = await self.collection.aggregate(pipeline).to_list(length=None)
        summary = {"income": 0, "expense": 0}
        for item in result:
            summary[item["_id"]] = item["total"]
        
        return summary
