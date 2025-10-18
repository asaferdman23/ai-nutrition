"""Meal plan generation and management endpoints"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, MealPlan as MealPlanModel
from app.auth import get_current_user
from app.services.planner import MealPlannerService
import sys
sys.path.append("../../packages/shared/src")
from pydantic_schemas import MealPlan, GeneratePlanRequest
import uuid

router = APIRouter(prefix="/plan", tags=["plan"])


@router.post("/generate", response_model=List[MealPlan], status_code=status.HTTP_201_CREATED)
def generate_plan(
    request: GeneratePlanRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> List[MealPlan]:
    """Generate meal plans for a date range"""
    planner = MealPlannerService(db)

    try:
        # Generate plans using the planner service
        plan_data = planner.generate_plan(
            user_id=current_user.id,
            start_date=request.date_range.start_date,
            end_date=request.date_range.end_date,
            constraints=request.constraints.model_dump() if request.constraints else None,
        )

        # Save plans to database
        saved_plans = []
        for plan in plan_data:
            # Check if plan for this date already exists
            existing = (
                db.query(MealPlanModel)
                .filter(
                    MealPlanModel.user_id == current_user.id,
                    MealPlanModel.date == plan["date"],
                )
                .first()
            )

            if existing:
                # Update existing plan
                for key, value in plan.items():
                    if key != "id":
                        setattr(existing, key, value)
                db.commit()
                db.refresh(existing)
                saved_plans.append(existing)
            else:
                # Create new plan
                db_plan = MealPlanModel(**plan)
                db.add(db_plan)
                db.commit()
                db.refresh(db_plan)
                saved_plans.append(db_plan)

        return saved_plans

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.get("/{date}", response_model=MealPlan)
def get_plan(
    date: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MealPlan:
    """Get meal plan for a specific date"""
    plan = (
        db.query(MealPlanModel)
        .filter(
            MealPlanModel.user_id == current_user.id,
            MealPlanModel.date == date,
        )
        .first()
    )

    if not plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No meal plan found for date {date}",
        )

    return plan


@router.put("/{plan_id}/hydration", response_model=MealPlan)
def update_hydration(
    plan_id: str,
    consumed_ml: float,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MealPlan:
    """Update hydration for a meal plan"""
    try:
        plan_uuid = uuid.UUID(plan_id)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid plan ID")

    plan = (
        db.query(MealPlanModel)
        .filter(
            MealPlanModel.id == plan_uuid,
            MealPlanModel.user_id == current_user.id,
        )
        .first()
    )

    if not plan:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Meal plan not found")

    plan.hydration_consumed_ml = consumed_ml
    db.commit()
    db.refresh(plan)

    return plan


@router.put("/{plan_id}/meals/{meal_id}/complete", response_model=MealPlan)
def complete_meal(
    plan_id: str,
    meal_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MealPlan:
    """Mark a meal as completed"""
    try:
        plan_uuid = uuid.UUID(plan_id)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid plan ID")

    plan = (
        db.query(MealPlanModel)
        .filter(
            MealPlanModel.id == plan_uuid,
            MealPlanModel.user_id == current_user.id,
        )
        .first()
    )

    if not plan:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Meal plan not found")

    # Find and update meal
    from datetime import datetime
    meal_found = False
    for meal in plan.meals:
        if meal["id"] == meal_id:
            meal["completed"] = True
            meal["completed_at"] = datetime.utcnow().isoformat()
            meal_found = True
            break

    if not meal_found:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Meal not found")

    db.commit()
    db.refresh(plan)

    return plan
