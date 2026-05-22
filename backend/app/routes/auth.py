from fastapi import APIRouter, HTTPException, status, Depends
from datetime import timedelta
from app.schemas.schemas import UserCreate, UserLogin, Token, UserResponse
from app.services.user_service import UserService
from app.middleware.auth import create_access_token
from app.database import get_database

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate, db = Depends(get_database)):
    """Register a new user"""
    try:
        user_service = UserService(db)
        new_user = await user_service.create_user(user)
        
        access_token = create_access_token(data={"sub": new_user.email})
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": str(new_user._id),
                "email": new_user.email,
                "username": new_user.username,
                "created_at": new_user.created_at
            }
        }
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.post("/login", response_model=Token)
async def login(user_credentials: UserLogin, db = Depends(get_database)):
    """Login user"""
    try:
        user_service = UserService(db)
        user = await user_service.verify_user_credentials(user_credentials.email, user_credentials.password)
        
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        
        access_token = create_access_token(data={"sub": user.email})
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": str(user._id),
                "email": user.email,
                "username": user.username,
                "created_at": user.created_at
            }
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
