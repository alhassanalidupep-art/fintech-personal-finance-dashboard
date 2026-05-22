from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from enum import Enum

class TransactionType(str, Enum):
    income = "income"
    expense = "expense"

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(UserBase):
    id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse

class TokenData(BaseModel):
    email: Optional[str] = None

# Transaction Schemas
class TransactionBase(BaseModel):
    type: TransactionType
    amount: float
    category: str
    description: str

class TransactionCreate(TransactionBase):
    date: datetime

class TransactionUpdate(BaseModel):
    type: Optional[TransactionType] = None
    amount: Optional[float] = None
    category: Optional[str] = None
    description: Optional[str] = None
    date: Optional[datetime] = None

class TransactionResponse(TransactionBase):
    id: str
    user_id: str
    date: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True

# Budget Schemas
class BudgetBase(BaseModel):
    category: str
    limit: float

class BudgetCreate(BudgetBase):
    month: int
    year: int

class BudgetResponse(BudgetBase):
    id: str
    user_id: str
    month: int
    year: int
    spent: float = 0
    remaining: float
    
    class Config:
        from_attributes = True

# Dashboard Schemas
class DashboardSummary(BaseModel):
    total_income: float
    total_expense: float
    balance: float
    monthly_income: float
    monthly_expense: float
    transaction_count: int
