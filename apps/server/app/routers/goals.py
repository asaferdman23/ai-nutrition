"""Goals management endpoints"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Goal as GoalModel
from app.auth import get_current_user
import sys
sys.path.append("../../packages/shared/src")
from pydantic_schemas import Goal, GoalCreate, GoalUpdate

router = APIRouter(prefix="/goals", tags=["goals"])


@router.get("", response_model=Goal)
def get_goal(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Goal:
    """Get user goal"""
    goal = db.query(GoalModel).filter(GoalModel.user_id == current_user.id).first()
    if not goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )
    return goal


@router.post("", response_model=Goal, status_code=status.HTTP_201_CREATED)
def create_goal(
    goal_data: GoalCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Goal:
    """Create user goal"""
    # Check if goal already exists
    existing = db.query(GoalModel).filter(GoalModel.user_id == current_user.id).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Goal already exists, use PUT to update",
        )

    goal = GoalModel(**goal_data.model_dump(), user_id=current_user.id)
    db.add(goal)
    db.commit()
    db.refresh(goal)
    return goal


@router.put("", response_model=Goal)
def update_goal(
    goal_data: GoalUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Goal:
    """Update user goal"""
    goal = db.query(GoalModel).filter(GoalModel.user_id == current_user.id).first()
    if not goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )

    for key, value in goal_data.model_dump().items():
        setattr(goal, key, value)

    db.commit()
    db.refresh(goal)
    return goal
