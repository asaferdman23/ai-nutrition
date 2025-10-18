"""Recipe search and swap endpoints"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from app.database import get_db
from app.models import Recipe as RecipeModel, User, MealPlan
from app.auth import get_current_user
from app.services.recipe_search import RecipeSearchService
import sys
sys.path.append("../../packages/shared/src")
from pydantic_schemas import Recipe, RecipeQuery, SwapRecipeRequest, PaginatedResponse
import uuid

router = APIRouter(prefix="/recipes", tags=["recipes"])


@router.get("", response_model=PaginatedResponse)
def search_recipes(
    query: str | None = Query(None),
    tag: str | None = Query(None),
    cuisine: str | None = Query(None),
    max_time: int | None = Query(None),
    max_calories: float | None = Query(None),
    limit: int = Query(20, gt=0, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> PaginatedResponse:
    """Search recipes with filters"""
    # Build query
    filters = []

    if query:
        filters.append(
            or_(
                RecipeModel.name.ilike(f"%{query}%"),
                RecipeModel.description.ilike(f"%{query}%"),
            )
        )

    if tag:
        filters.append(RecipeModel.tags.contains([tag]))

    if cuisine:
        filters.append(RecipeModel.cuisine.ilike(f"%{cuisine}%"))

    if max_time:
        filters.append((RecipeModel.prep_time_minutes + RecipeModel.cook_time_minutes) <= max_time)

    if max_calories:
        filters.append(RecipeModel.calories_per_serving <= max_calories)

    # Execute query
    base_query = db.query(RecipeModel)
    if filters:
        base_query = base_query.filter(and_(*filters))

    total = base_query.count()
    recipes = base_query.offset(offset).limit(limit).all()

    return PaginatedResponse(
        items=[
            Recipe(
                id=r.id,
                name=r.name,
                description=r.description,
                ingredients=r.ingredients,
                instructions=r.instructions,
                prep_time_minutes=r.prep_time_minutes,
                cook_time_minutes=r.cook_time_minutes,
                servings=r.servings,
                calories_per_serving=r.calories_per_serving,
                protein_g=r.protein_g,
                carbs_g=r.carbs_g,
                fat_g=r.fat_g,
                fiber_g=r.fiber_g,
                tags=r.tags,
                cuisine=r.cuisine,
                difficulty=r.difficulty,
                image_url=r.image_url,
                source_url=r.source_url,
                created_at=r.created_at,
            )
            for r in recipes
        ],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get("/{recipe_id}", response_model=Recipe)
def get_recipe(
    recipe_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Recipe:
    """Get a specific recipe by ID"""
    try:
        recipe_uuid = uuid.UUID(recipe_id)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid recipe ID")

    recipe = db.query(RecipeModel).filter(RecipeModel.id == recipe_uuid).first()
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found")

    return recipe


@router.post("/swap", response_model=Recipe)
def swap_recipe(
    swap_request: SwapRecipeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Recipe:
    """Find a replacement recipe that matches target macros"""
    # Verify meal plan belongs to user
    meal_plan = db.query(MealPlan).filter(
        and_(
            MealPlan.id == swap_request.meal_plan_id,
            MealPlan.user_id == current_user.id,
        )
    ).first()

    if not meal_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Meal plan not found",
        )

    # Find the meal ref
    meal_ref = next(
        (m for m in meal_plan.meals if m["id"] == str(swap_request.meal_ref_id)),
        None,
    )

    if not meal_ref:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Meal reference not found",
        )

    # Get current recipe
    current_recipe = db.query(RecipeModel).filter(
        RecipeModel.id == uuid.UUID(meal_ref["recipe_id"])
    ).first()

    if not current_recipe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Current recipe not found",
        )

    # Use target macros or current recipe macros
    if swap_request.target_macros:
        target = swap_request.target_macros
    else:
        target = {
            "calories": current_recipe.calories_per_serving,
            "protein_g": current_recipe.protein_g,
            "carbs_g": current_recipe.carbs_g,
            "fat_g": current_recipe.fat_g,
        }

    # Use recipe search service to find similar recipe
    search_service = RecipeSearchService(db)
    replacement = search_service.find_similar_recipe(
        current_recipe_id=current_recipe.id,
        target_calories=target["calories"],
        target_protein=target["protein_g"],
        target_carbs=target["carbs_g"],
        target_fat=target["fat_g"],
        meal_type=meal_ref["meal_type"],
    )

    if not replacement:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No suitable replacement recipe found",
        )

    # Update meal plan
    for meal in meal_plan.meals:
        if meal["id"] == str(swap_request.meal_ref_id):
            meal["recipe_id"] = str(replacement.id)

    # Recalculate totals
    recipes_in_plan = db.query(RecipeModel).filter(
        RecipeModel.id.in_([uuid.UUID(m["recipe_id"]) for m in meal_plan.meals])
    ).all()

    recipe_map = {str(r.id): r for r in recipes_in_plan}

    meal_plan.total_calories = sum(
        recipe_map[m["recipe_id"]].calories_per_serving * m.get("servings", 1)
        for m in meal_plan.meals
    )
    meal_plan.total_protein_g = sum(
        recipe_map[m["recipe_id"]].protein_g * m.get("servings", 1)
        for m in meal_plan.meals
    )
    meal_plan.total_carbs_g = sum(
        recipe_map[m["recipe_id"]].carbs_g * m.get("servings", 1)
        for m in meal_plan.meals
    )
    meal_plan.total_fat_g = sum(
        recipe_map[m["recipe_id"]].fat_g * m.get("servings", 1)
        for m in meal_plan.meals
    )

    db.commit()
    db.refresh(meal_plan)

    return replacement
