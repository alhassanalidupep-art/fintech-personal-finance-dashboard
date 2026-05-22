from fastapi import APIRouter, HTTPException, status, Depends, Query
from typing import List
from app.schemas.schemas import TransactionCreate, TransactionResponse, TransactionUpdate
from app.services.transaction_service import TransactionService
from app.middleware.auth import verify_token
from app.database import get_database

router = APIRouter(prefix="/api/transactions", tags=["transactions"])

def get_current_user(token: str) -> str:
    """Get current user from token"""
    email = verify_token(token)
    if not email:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    return email

@router.post("/", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
async def create_transaction(transaction: TransactionCreate, authorization: str = None, db = Depends(get_database)):
    """Create a new transaction"""
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing authorization header")
    
    try:
        token = authorization.replace("Bearer ", "")
        email = get_current_user(token)
        
        # Get user ID from email
        users_collection = db["users"]
        user = await users_collection.find_one({"email": email})
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
        
        transaction_service = TransactionService(db)
        new_transaction = await transaction_service.create_transaction(str(user["_id"]), transaction)
        
        return {
            "id": str(new_transaction._id),
            "user_id": new_transaction.user_id,
            "type": new_transaction.type,
            "amount": new_transaction.amount,
            "category": new_transaction.category,
            "description": new_transaction.description,
            "date": new_transaction.date,
            "created_at": new_transaction.created_at
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.get("/", response_model=List[TransactionResponse])
async def get_transactions(authorization: str = None, skip: int = Query(0), limit: int = Query(50), db = Depends(get_database)):
    """Get all transactions for current user"""
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing authorization header")
    
    try:
        token = authorization.replace("Bearer ", "")
        email = get_current_user(token)
        
        users_collection = db["users"]
        user = await users_collection.find_one({"email": email})
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
        
        transaction_service = TransactionService(db)
        transactions = await transaction_service.get_user_transactions(str(user["_id"]), limit, skip)
        
        return [
            {
                "id": str(t._id),
                "user_id": t.user_id,
                "type": t.type,
                "amount": t.amount,
                "category": t.category,
                "description": t.description,
                "date": t.date,
                "created_at": t.created_at
            }
            for t in transactions
        ]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
