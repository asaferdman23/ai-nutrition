"""Gamification endpoints for points, streaks, and badges"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.database import get_db
from app.models import User, Gamification as GamificationModel
from app.auth import get_current_user
import sys
sys.path.append("../../packages/shared/src")
from pydantic_schemas import Gamification, GameEvent, BadgeType

router = APIRouter(prefix="/game", tags=["gamification"])


def calculate_badges(gamification: GamificationModel) -> list[BadgeType]:
    """Calculate badges based on counters and achievements"""
    badges = []
    counters = gamification.counters

    # Hydration Hero: 30+ hydration goals met
    if counters.get("hydration_goals_met", 0) >= 30:
        badges.append(BadgeType.HYDRATION_HERO)

    # Protein Pro: 50+ protein targets met
    if counters.get("protein_targets_met", 0) >= 50:
        badges.append(BadgeType.PROTEIN_PRO)

    # Streak Master: 14+ day streak
    if gamification.streak_days >= 14:
        badges.append(BadgeType.STREAK_MASTER)

    # Early Bird: 20+ meals completed on time
    if counters.get("on_time_meals", 0) >= 20:
        badges.append(BadgeType.EARLY_BIRD)

    # Meal Prep Champion: 100+ meals completed
    if counters.get("on_time_meals", 0) >= 100:
        badges.append(BadgeType.MEAL_PREP_CHAMPION)

    # Variety Seeker: 30+ different recipes tried
    if counters.get("recipes_tried", 0) >= 30:
        badges.append(BadgeType.VARIETY_SEEKER)

    return badges


@router.post("/event", response_model=Gamification)
def process_game_event(
    event: GameEvent,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Gamification:
    """Process a gamification event and update points/counters"""
    gamification = (
        db.query(GamificationModel)
        .filter(GamificationModel.user_id == current_user.id)
        .first()
    )

    if not gamification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gamification record not found",
        )

    # Initialize counters if not present
    if not gamification.counters:
        gamification.counters = {
            "on_time_meals": 0,
            "hydration_goals_met": 0,
            "protein_targets_met": 0,
            "recipes_tried": 0,
            "orders_placed": 0,
        }

    today = datetime.utcnow().strftime("%Y-%m-%d")

    # Update streak
    if gamification.last_activity_date:
        last_date = datetime.strptime(gamification.last_activity_date, "%Y-%m-%d")
        today_date = datetime.strptime(today, "%Y-%m-%d")
        days_diff = (today_date - last_date).days

        if days_diff == 1:
            # Consecutive day
            gamification.streak_days += 1
        elif days_diff > 1:
            # Streak broken
            gamification.streak_days = 1
        # else: same day, no change
    else:
        gamification.streak_days = 1

    gamification.last_activity_date = today

    # Process event and award points
    points_awarded = 0

    if event.type == "meal_completed":
        gamification.counters["on_time_meals"] += 1
        points_awarded = 10
    elif event.type == "hydration_goal_met":
        gamification.counters["hydration_goals_met"] += 1
        points_awarded = 5
    elif event.type == "protein_target_met":
        gamification.counters["protein_targets_met"] += 1
        points_awarded = 15
    elif event.type == "recipe_tried":
        gamification.counters["recipes_tried"] += 1
        points_awarded = 8
    elif event.type == "order_placed":
        gamification.counters["orders_placed"] += 1
        points_awarded = 5
    elif event.type == "plan_generated":
        points_awarded = 20

    # Streak bonus
    if gamification.streak_days >= 7:
        points_awarded = int(points_awarded * 1.5)  # 50% bonus for 7+ day streak

    gamification.total_points += points_awarded

    # Update badges
    gamification.badges = calculate_badges(gamification)

    db.commit()
    db.refresh(gamification)

    return gamification


@router.get("/summary", response_model=Gamification)
def get_gamification_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Gamification:
    """Get current gamification state"""
    gamification = (
        db.query(GamificationModel)
        .filter(GamificationModel.user_id == current_user.id)
        .first()
    )

    if not gamification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gamification record not found",
        )

    return gamification
