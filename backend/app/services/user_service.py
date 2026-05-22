from motor.motor_asyncio import AsyncDatabase
from bson import ObjectId
from app.models.user import User
from app.middleware.auth import get_password_hash, verify_password
from app.schemas.schemas import UserCreate, UserLogin

class UserService:
    def __init__(self, db: AsyncDatabase):
        self.db = db
        self.collection = db["users"]
    
    async def create_user(self, user: UserCreate) -> User:
        """Create a new user"""
        # Check if user exists
        existing = await self.collection.find_one({"email": user.email})
        if existing:
            raise ValueError("User with this email already exists")
        
        # Hash password
        hashed_password = get_password_hash(user.password)
        
        # Create user
        user_dict = {
            "email": user.email,
            "username": user.username,
            "password_hash": hashed_password,
        }
        
        result = await self.collection.insert_one(user_dict)
        user_dict["_id"] = result.inserted_id
        
        return User.from_dict(user_dict)
    
    async def get_user_by_email(self, email: str) -> User:
        """Get user by email"""
        user_dict = await self.collection.find_one({"email": email})
        if not user_dict:
            return None
        return User.from_dict(user_dict)
    
    async def verify_user_credentials(self, email: str, password: str) -> User:
        """Verify user credentials"""
        user = await self.get_user_by_email(email)
        if not user:
            return None
        
        if not verify_password(password, user.password_hash):
            return None
        
        return user
