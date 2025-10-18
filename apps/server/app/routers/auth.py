"""Authentication endpoints"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Gamification
from app.auth import (
    get_password_hash,
    verify_password,
    create_access_token,
    get_current_user,
)
import sys
sys.path.append("../../packages/shared/src")
from pydantic_schemas import UserCreate, UserLogin, TokenResponse, User as UserSchema

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)) -> TokenResponse:
    """Register a new user"""
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )

    # Create new user
    hashed_password = get_password_hash(user_data.password)
    db_user = User(email=user_data.email, password_hash=hashed_password)
    db.add(db_user)
    db.flush()

    # Initialize gamification record
    gamification = Gamification(
        user_id=db_user.id,
        total_points=0,
        streak_days=0,
        counters={
            "on_time_meals": 0,
            "hydration_goals_met": 0,
            "protein_targets_met": 0,
            "recipes_tried": 0,
            "orders_placed": 0,
        },
        badges=[],
    )
    db.add(gamification)
    db.commit()
    db.refresh(db_user)

    # Generate token
    access_token = create_access_token(data={"sub": str(db_user.id)})

    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user=UserSchema(
            id=db_user.id,
            email=db_user.email,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at,
        ),
    )


@router.post("/login", response_model=TokenResponse)
def login(credentials: UserLogin, db: Session = Depends(get_db)) -> TokenResponse:
    """Login with email and password"""
    user = db.query(User).filter(User.email == credentials.email).first()
    if not user or not verify_password(credentials.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
        )

    access_token = create_access_token(data={"sub": str(user.id)})

    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user=UserSchema(
            id=user.id,
            email=user.email,
            created_at=user.created_at,
            updated_at=user.updated_at,
        ),
    )


@router.get("/me", response_model=UserSchema)
async def get_me(current_user: User = Depends(get_current_user)) -> UserSchema:
    """Get current user info"""
    return UserSchema(
        id=current_user.id,
        email=current_user.email,
        created_at=current_user.created_at,
        updated_at=current_user.updated_at,
    )
