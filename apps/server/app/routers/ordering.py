"""Food ordering suggestion endpoints"""
from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.services.ordering import get_ordering_provider
import sys
sys.path.append("../../packages/shared/src")
from pydantic_schemas import OrderSuggestion, OrderSuggestRequest

router = APIRouter(prefix="/ordering", tags=["ordering"])


@router.post("/suggest", response_model=List[OrderSuggestion])
def get_order_suggestions(
    request: OrderSuggestRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> List[OrderSuggestion]:
    """Get food ordering suggestions based on location and macro targets"""
    # Get the deep link provider (default for MVP)
    provider = get_ordering_provider("deeplink")

    # Convert macro targets to dict
    macro_dict = {
        "calories": request.macro_targets.calories,
        "protein_g": request.macro_targets.protein_g,
        "carbs_g": request.macro_targets.carbs_g,
        "fat_g": request.macro_targets.fat_g,
    }

    # Get suggestions
    suggestions = provider.get_suggestions(
        location=request.location,
        budget=request.budget,
        macro_targets=macro_dict,
        cuisine_preferences=request.cuisine_preferences,
        meal_type=request.meal_type,
    )

    return suggestions
