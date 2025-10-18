"""
Pydantic schemas mirroring the Zod schemas for FastAPI backend.
Keep in sync with schemas.ts
"""
from datetime import datetime
from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, EmailStr, Field, field_validator
from uuid import UUID


# ========================================
# Enums
# ========================================

class ActivityLevel(str, Enum):
    SEDENTARY = "sedentary"
    LIGHTLY_ACTIVE = "lightly_active"
    MODERATELY_ACTIVE = "moderately_active"
    VERY_ACTIVE = "very_active"
    EXTRA_ACTIVE = "extra_active"


class GoalType(str, Enum):
    LOSE_WEIGHT = "lose_weight"
    MAINTAIN = "maintain"
    GAIN_MUSCLE = "gain_muscle"
    IMPROVE_HEALTH = "improve_health"


class DietaryRestriction(str, Enum):
    NONE = "none"
    VEGETARIAN = "vegetarian"
    VEGAN = "vegan"
    GLUTEN_FREE = "gluten_free"
    DAIRY_FREE = "dairy_free"
    KETO = "keto"
    PALEO = "paleo"
    HALAL = "halal"
    KOSHER = "kosher"


class MealType(str, Enum):
    BREAKFAST = "breakfast"
    LUNCH = "lunch"
    DINNER = "dinner"
    SNACK = "snack"


class BadgeType(str, Enum):
    HYDRATION_HERO = "hydration_hero"
    PROTEIN_PRO = "protein_pro"
    STREAK_MASTER = "streak_master"
    EARLY_BIRD = "early_bird"
    MEAL_PREP_CHAMPION = "meal_prep_champion"
    VARIETY_SEEKER = "variety_seeker"


class ProviderType(str, Enum):
    WOLT = "wolt"
    TENBIS = "tenbis"
    UBER_EATS = "uber_eats"


class RecipeDifficulty(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class GameEventType(str, Enum):
    MEAL_COMPLETED = "meal_completed"
    HYDRATION_GOAL_MET = "hydration_goal_met"
    PROTEIN_TARGET_MET = "protein_target_met"
    RECIPE_TRIED = "recipe_tried"
    ORDER_PLACED = "order_placed"
    PLAN_GENERATED = "plan_generated"


# ========================================
# User & Auth
# ========================================

class UserBase(BaseModel):
    email: EmailStr


class UserCreate(UserBase):
    password: str = Field(..., min_length=8)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class User(UserBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user: User


# ========================================
# Profile & Goals
# ========================================

class ProfileBase(BaseModel):
    name: str = Field(..., min_length=1)
    age: int = Field(..., ge=13, le=120)
    gender: str = Field(..., pattern="^(male|female|other)$")
    height_cm: float = Field(..., gt=0)
    weight_kg: float = Field(..., gt=0)
    activity_level: ActivityLevel
    dietary_restrictions: List[DietaryRestriction] = Field(default_factory=list)
    allergies: List[str] = Field(default_factory=list)
    cuisine_preferences: List[str] = Field(default_factory=list)
    budget_per_day: Optional[float] = Field(None, gt=0)
    location: Optional[str] = None
    timezone: Optional[str] = None


class ProfileCreate(ProfileBase):
    pass


class ProfileUpdate(ProfileBase):
    pass


class Profile(ProfileBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GoalBase(BaseModel):
    goal_type: GoalType
    target_weight_kg: Optional[float] = Field(None, gt=0)
    target_date: Optional[datetime] = None
    daily_calorie_target: float = Field(..., gt=0)
    macro_protein_g: float = Field(..., ge=0)
    macro_carbs_g: float = Field(..., ge=0)
    macro_fat_g: float = Field(..., ge=0)
    hydration_target_ml: float = Field(default=2000, gt=0)
    meal_count_per_day: int = Field(default=3, ge=2, le=6)
    training_days_per_week: int = Field(default=0, ge=0, le=7)


class GoalCreate(GoalBase):
    pass


class GoalUpdate(GoalBase):
    pass


class Goal(GoalBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ========================================
# Recipe
# ========================================

class Ingredient(BaseModel):
    name: str
    amount: str
    unit: str


class RecipeBase(BaseModel):
    name: str
    description: str
    ingredients: List[Ingredient]
    instructions: List[str]
    prep_time_minutes: int = Field(..., ge=0)
    cook_time_minutes: int = Field(..., ge=0)
    servings: int = Field(..., gt=0)
    calories_per_serving: float = Field(..., ge=0)
    protein_g: float = Field(..., ge=0)
    carbs_g: float = Field(..., ge=0)
    fat_g: float = Field(..., ge=0)
    fiber_g: Optional[float] = Field(None, ge=0)
    tags: List[str] = Field(default_factory=list)
    cuisine: str
    difficulty: RecipeDifficulty
    image_url: Optional[str] = None
    source_url: Optional[str] = None


class Recipe(RecipeBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class RecipeQuery(BaseModel):
    query: Optional[str] = None
    tag: Optional[str] = None
    cuisine: Optional[str] = None
    max_time: Optional[int] = Field(None, gt=0)
    max_calories: Optional[float] = Field(None, gt=0)
    dietary_restrictions: Optional[List[DietaryRestriction]] = None
    limit: int = Field(default=20, gt=0)
    offset: int = Field(default=0, ge=0)


# ========================================
# Meal Plan
# ========================================

class MealRefBase(BaseModel):
    meal_type: MealType
    recipe_id: UUID
    scheduled_time: str = Field(..., pattern="^([0-1][0-9]|2[0-3]):[0-5][0-9]$")  # HH:MM
    servings: float = Field(default=1, gt=0)
    completed: bool = False
    completed_at: Optional[datetime] = None


class MealRef(MealRefBase):
    id: UUID

    class Config:
        from_attributes = True


class MealPlanBase(BaseModel):
    date: str = Field(..., pattern="^\\d{4}-\\d{2}-\\d{2}$")  # YYYY-MM-DD
    meals: List[MealRef]
    total_calories: float = Field(..., ge=0)
    total_protein_g: float = Field(..., ge=0)
    total_carbs_g: float = Field(..., ge=0)
    total_fat_g: float = Field(..., ge=0)
    hydration_consumed_ml: float = Field(default=0, ge=0)
    notes: Optional[str] = None


class MealPlan(MealPlanBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DateRange(BaseModel):
    start_date: str = Field(..., pattern="^\\d{4}-\\d{2}-\\d{2}$")
    end_date: str = Field(..., pattern="^\\d{4}-\\d{2}-\\d{2}$")


class PlanConstraints(BaseModel):
    excluded_ingredients: Optional[List[str]] = None
    preferred_cuisines: Optional[List[str]] = None
    max_prep_time: Optional[int] = Field(None, gt=0)


class GeneratePlanRequest(BaseModel):
    date_range: DateRange
    constraints: Optional[PlanConstraints] = None


class MacroTargets(BaseModel):
    protein_g: float = Field(..., ge=0)
    carbs_g: float = Field(..., ge=0)
    fat_g: float = Field(..., ge=0)
    calories: float = Field(..., ge=0)


class SwapRecipeRequest(BaseModel):
    meal_plan_id: UUID
    meal_ref_id: UUID
    target_macros: Optional[MacroTargets] = None


# ========================================
# Gamification
# ========================================

class GamificationCounters(BaseModel):
    on_time_meals: int = Field(default=0, ge=0)
    hydration_goals_met: int = Field(default=0, ge=0)
    protein_targets_met: int = Field(default=0, ge=0)
    recipes_tried: int = Field(default=0, ge=0)
    orders_placed: int = Field(default=0, ge=0)


class Gamification(BaseModel):
    id: UUID
    user_id: UUID
    total_points: int = Field(default=0, ge=0)
    streak_days: int = Field(default=0, ge=0)
    last_activity_date: Optional[str] = Field(None, pattern="^\\d{4}-\\d{2}-\\d{2}$")
    counters: GamificationCounters
    badges: List[BadgeType] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GameEvent(BaseModel):
    type: GameEventType
    metadata: Optional[Dict[str, Any]] = None


# ========================================
# Ordering
# ========================================

class EstimatedMacros(BaseModel):
    calories: float = Field(..., ge=0)
    protein_g: float = Field(..., ge=0)
    carbs_g: float = Field(..., ge=0)
    fat_g: float = Field(..., ge=0)


class OrderSuggestion(BaseModel):
    provider: ProviderType
    deeplink_url: str
    restaurant_name: Optional[str] = None
    dish_name: Optional[str] = None
    estimated_macros: EstimatedMacros
    price_estimate: Optional[float] = Field(None, gt=0)
    currency: Optional[str] = None
    delivery_time_minutes: Optional[int] = Field(None, gt=0)


class OrderSuggestRequest(BaseModel):
    location: str
    budget: Optional[float] = Field(None, gt=0)
    macro_targets: MacroTargets
    cuisine_preferences: Optional[List[str]] = None
    meal_type: Optional[MealType] = None


# ========================================
# API Response Wrappers
# ========================================

class ApiError(BaseModel):
    detail: str
    code: Optional[str] = None


class PaginatedResponse(BaseModel):
    items: List[Any]
    total: int = Field(..., ge=0)
    limit: int = Field(..., gt=0)
    offset: int = Field(..., ge=0)
