from fastapi import APIRouter, HTTPException, status
from app.schemas.schemas import DashboardSummary
from app.services.transaction_service import TransactionService
from app.middleware.auth import verify_token
from app.database import get_database
from datetime import datetime

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])

@router.get("/", response_model=DashboardSummary)
async def get_dashboard(authorization: str = None, db = None):
    """Get dashboard summary"""
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing authorization header")
    
    try:
        from app.database import get_database
        db = get_database()
        
        token = authorization.replace("Bearer ", "")
        email = verify_token(token)
        if not email:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        
        users_collection = db["users"]
        user = await users_collection.find_one({"email": email})
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
        
        transaction_service = TransactionService(db)
        transactions = await transaction_service.get_user_transactions(str(user["_id"]), limit=1000)
        
        # Calculate totals
        total_income = sum(t.amount for t in transactions if t.type == "income")
        total_expense = sum(t.amount for t in transactions if t.type == "expense")
        balance = total_income - total_expense
        
        # Calculate monthly
        current_month = datetime.utcnow().month
        current_year = datetime.utcnow().year
        
        monthly_transactions = [t for t in transactions if t.date.month == current_month and t.date.year == current_year]
        monthly_income = sum(t.amount for t in monthly_transactions if t.type == "income")
        monthly_expense = sum(t.amount for t in monthly_transactions if t.type == "expense")
        
        return {
            "total_income": total_income,
            "total_expense": total_expense,
            "balance": balance,
            "monthly_income": monthly_income,
            "monthly_expense": monthly_expense,
            "transaction_count": len(transactions)
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
