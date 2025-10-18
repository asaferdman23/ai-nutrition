"""Meal plan generation service with deterministic logic"""
from typing import List, Dict, Any
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.models import Recipe, Goal, Profile
import random
import uuid


class MealPlannerService:
    """
    Service for generating meal plans using deterministic logic.
    This is a stub that can be replaced with an LLM-based planner later.
    """

    def __init__(self, db: Session):
        self.db = db

    def generate_plan(
        self,
        user_id: uuid.UUID,
        start_date: str,
        end_date: str,
        constraints: Dict[str, Any] | None = None,
    ) -> List[Dict[str, Any]]:
        """
        Generate meal plans for a date range using deterministic logic.

        Algorithm:
        1. Get user's goal (macros, meal count)
        2. Get user's profile (restrictions, preferences)
        3. Filter recipes based on restrictions and preferences
        4. Distribute daily macros across meals
        5. Select recipes that match meal macro targets
        """
        # Get user goal and profile
        goal = self.db.query(Goal).filter(Goal.user_id == user_id).first()
        profile = self.db.query(Profile).filter(Profile.user_id == user_id).first()

        if not goal:
            raise ValueError("User goal not found")

        # Parse dates
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")

        # Filter recipes
        recipes = self._filter_recipes(profile, constraints)

        if not recipes:
            raise ValueError("No suitable recipes found")

        # Group recipes by meal type (heuristic based on calories)
        breakfast_recipes = [r for r in recipes if r.calories_per_serving < 500]
        lunch_recipes = [r for r in recipes if 400 < r.calories_per_serving < 800]
        dinner_recipes = [r for r in recipes if r.calories_per_serving > 500]
        snack_recipes = [r for r in recipes if r.calories_per_serving < 300]

        # Generate plans for each day
        plans = []
        current_date = start

        while current_date <= end:
            plan = self._generate_daily_plan(
                user_id=user_id,
                date=current_date.strftime("%Y-%m-%d"),
                goal=goal,
                breakfast_recipes=breakfast_recipes,
                lunch_recipes=lunch_recipes,
                dinner_recipes=dinner_recipes,
                snack_recipes=snack_recipes,
            )
            plans.append(plan)
            current_date += timedelta(days=1)

        return plans

    def _filter_recipes(
        self,
        profile: Profile | None,
        constraints: Dict[str, Any] | None,
    ) -> List[Recipe]:
        """Filter recipes based on dietary restrictions and constraints"""
        query = self.db.query(Recipe)

        # Apply dietary restrictions
        if profile and profile.dietary_restrictions:
            for restriction in profile.dietary_restrictions:
                if restriction != "none":
                    query = query.filter(Recipe.tags.contains([restriction]))

        # Apply allergies (exclude recipes with allergen tags)
        if profile and profile.allergies:
            for allergen in profile.allergies:
                query = query.filter(~Recipe.tags.contains([allergen.lower()]))

        # Apply constraints
        if constraints:
            if excluded := constraints.get("excluded_ingredients"):
                for ingredient in excluded:
                    # This is a simplified check - in production, search inside ingredients JSON
                    query = query.filter(~Recipe.name.ilike(f"%{ingredient}%"))

            if preferred := constraints.get("preferred_cuisines"):
                query = query.filter(Recipe.cuisine.in_(preferred))

            if max_prep := constraints.get("max_prep_time"):
                query = query.filter(Recipe.prep_time_minutes + Recipe.cook_time_minutes <= max_prep)

        return query.all()

    def _generate_daily_plan(
        self,
        user_id: uuid.UUID,
        date: str,
        goal: Goal,
        breakfast_recipes: List[Recipe],
        lunch_recipes: List[Recipe],
        dinner_recipes: List[Recipe],
        snack_recipes: List[Recipe],
    ) -> Dict[str, Any]:
        """Generate a meal plan for a single day"""
        # Distribute macros across meals
        meal_count = goal.meal_count_per_day
        meals = []

        # Standard meal distribution (adjustable based on meal_count)
        if meal_count == 3:
            # Breakfast: 25%, Lunch: 35%, Dinner: 40%
            meal_types = [
                ("breakfast", 0.25, breakfast_recipes, "08:00"),
                ("lunch", 0.35, lunch_recipes, "13:00"),
                ("dinner", 0.40, dinner_recipes, "19:00"),
            ]
        elif meal_count == 4:
            # Add a snack
            meal_types = [
                ("breakfast", 0.25, breakfast_recipes, "08:00"),
                ("lunch", 0.30, lunch_recipes, "13:00"),
                ("snack", 0.10, snack_recipes, "16:00"),
                ("dinner", 0.35, dinner_recipes, "19:00"),
            ]
        else:  # 5-6 meals
            meal_types = [
                ("breakfast", 0.20, breakfast_recipes, "07:00"),
                ("snack", 0.10, snack_recipes, "10:00"),
                ("lunch", 0.30, lunch_recipes, "13:00"),
                ("snack", 0.10, snack_recipes, "16:00"),
                ("dinner", 0.30, dinner_recipes, "19:00"),
            ]
            if meal_count == 6:
                meal_types.append(("snack", 0.10, snack_recipes, "21:00"))

        total_calories = 0
        total_protein = 0
        total_carbs = 0
        total_fat = 0

        for meal_type, macro_fraction, recipe_pool, scheduled_time in meal_types:
            if not recipe_pool:
                continue

            # Target macros for this meal
            target_calories = goal.daily_calorie_target * macro_fraction
            target_protein = goal.macro_protein_g * macro_fraction

            # Find best matching recipe
            best_recipe = self._find_best_recipe(
                recipe_pool,
                target_calories,
                target_protein,
            )

            if not best_recipe:
                continue

            # Create meal ref
            meal_ref = {
                "id": str(uuid.uuid4()),
                "meal_type": meal_type,
                "recipe_id": str(best_recipe.id),
                "scheduled_time": scheduled_time,
                "servings": 1.0,
                "completed": False,
                "completed_at": None,
            }
            meals.append(meal_ref)

            # Accumulate totals
            total_calories += best_recipe.calories_per_serving
            total_protein += best_recipe.protein_g
            total_carbs += best_recipe.carbs_g
            total_fat += best_recipe.fat_g

        return {
            "id": str(uuid.uuid4()),
            "user_id": str(user_id),
            "date": date,
            "meals": meals,
            "total_calories": total_calories,
            "total_protein_g": total_protein,
            "total_carbs_g": total_carbs,
            "total_fat_g": total_fat,
            "hydration_consumed_ml": 0,
            "notes": None,
        }

    def _find_best_recipe(
        self,
        recipes: List[Recipe],
        target_calories: float,
        target_protein: float,
    ) -> Recipe | None:
        """Find the recipe that best matches target macros"""
        if not recipes:
            return None

        # Score each recipe based on how close it is to targets
        scored_recipes = []
        for recipe in recipes:
            calorie_diff = abs(recipe.calories_per_serving - target_calories)
            protein_diff = abs(recipe.protein_g - target_protein)

            # Weighted score (prioritize calories matching)
            score = (calorie_diff * 1.5) + (protein_diff * 1.0)
            scored_recipes.append((score, recipe))

        # Sort by score and pick top 3, then random to add variety
        scored_recipes.sort(key=lambda x: x[0])
        top_recipes = [r for _, r in scored_recipes[:min(3, len(scored_recipes))]]

        return random.choice(top_recipes)


# TODO: LLM Integration Point
class LLMPlannerInterface:
    """
    Interface for LLM-based meal planning.
    Implement this to integrate with OpenAI, Claude, or other LLM providers.
    """

    def generate_plan_with_llm(
        self,
        user_profile: Dict[str, Any],
        user_goal: Dict[str, Any],
        date_range: tuple[str, str],
        available_recipes: List[Dict[str, Any]],
    ) -> List[Dict[str, Any]]:
        """
        Generate meal plans using an LLM.

        Expected implementation:
        1. Format user profile, goal, and recipes into a prompt
        2. Call LLM API with structured output (JSON mode)
        3. Parse and validate response using pydantic schemas
        4. Return formatted meal plans

        Example prompt structure:
        ```
        You are a nutritionist AI. Generate a {days}-day meal plan for:
        Profile: {profile}
        Goal: {goal}
        Available recipes: {recipes}

        Return JSON matching the MealPlan schema.
        ```
        """
        raise NotImplementedError("LLM integration not yet implemented")
