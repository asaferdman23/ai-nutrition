"""Seed database with demo data"""
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parents[1]))

from app.database import SessionLocal
from app.models import User, Recipe, Profile, Goal, Gamification
from app.auth import get_password_hash
import uuid
from datetime import datetime

def seed_recipes(db):
    """Seed 10 demo recipes"""
    recipes = [
        {
            "name": "Greek Yogurt Protein Bowl",
            "description": "High-protein breakfast with Greek yogurt, berries, and nuts",
            "ingredients": [
                {"name": "Greek yogurt", "amount": "200", "unit": "g"},
                {"name": "Mixed berries", "amount": "100", "unit": "g"},
                {"name": "Almonds", "amount": "30", "unit": "g"},
                {"name": "Honey", "amount": "1", "unit": "tbsp"},
            ],
            "instructions": [
                "Add Greek yogurt to a bowl",
                "Top with mixed berries",
                "Sprinkle with almonds",
                "Drizzle with honey",
            ],
            "prep_time_minutes": 5,
            "cook_time_minutes": 0,
            "servings": 1,
            "calories_per_serving": 380,
            "protein_g": 25,
            "carbs_g": 42,
            "fat_g": 12,
            "fiber_g": 6,
            "tags": ["breakfast", "protein", "quick", "vegetarian"],
            "cuisine": "Mediterranean",
            "difficulty": "easy",
        },
        {
            "name": "Grilled Chicken Salad",
            "description": "Lean protein with mixed greens and vegetables",
            "ingredients": [
                {"name": "Chicken breast", "amount": "150", "unit": "g"},
                {"name": "Mixed greens", "amount": "100", "unit": "g"},
                {"name": "Cherry tomatoes", "amount": "50", "unit": "g"},
                {"name": "Cucumber", "amount": "50", "unit": "g"},
                {"name": "Olive oil", "amount": "1", "unit": "tbsp"},
                {"name": "Lemon", "amount": "1", "unit": "piece"},
            ],
            "instructions": [
                "Season and grill chicken breast",
                "Slice chicken into strips",
                "Toss greens with vegetables",
                "Top with chicken",
                "Dress with olive oil and lemon",
            ],
            "prep_time_minutes": 10,
            "cook_time_minutes": 15,
            "servings": 1,
            "calories_per_serving": 420,
            "protein_g": 45,
            "carbs_g": 12,
            "fat_g": 20,
            "fiber_g": 4,
            "tags": ["lunch", "protein", "low-carb", "gluten_free"],
            "cuisine": "American",
            "difficulty": "easy",
        },
        {
            "name": "Salmon with Quinoa and Broccoli",
            "description": "Balanced dinner with omega-3 rich salmon",
            "ingredients": [
                {"name": "Salmon fillet", "amount": "180", "unit": "g"},
                {"name": "Quinoa", "amount": "80", "unit": "g"},
                {"name": "Broccoli", "amount": "150", "unit": "g"},
                {"name": "Garlic", "amount": "2", "unit": "cloves"},
                {"name": "Olive oil", "amount": "1", "unit": "tbsp"},
            ],
            "instructions": [
                "Cook quinoa according to package",
                "Steam broccoli for 8 minutes",
                "Pan-sear salmon with olive oil and garlic",
                "Serve salmon on quinoa with broccoli",
            ],
            "prep_time_minutes": 10,
            "cook_time_minutes": 20,
            "servings": 1,
            "calories_per_serving": 580,
            "protein_g": 42,
            "carbs_g": 48,
            "fat_g": 22,
            "fiber_g": 8,
            "tags": ["dinner", "protein", "omega-3", "gluten_free"],
            "cuisine": "International",
            "difficulty": "medium",
        },
        {
            "name": "Veggie Omelette",
            "description": "Protein-packed breakfast with vegetables",
            "ingredients": [
                {"name": "Eggs", "amount": "3", "unit": "pieces"},
                {"name": "Bell peppers", "amount": "50", "unit": "g"},
                {"name": "Spinach", "amount": "30", "unit": "g"},
                {"name": "Cheese", "amount": "30", "unit": "g"},
                {"name": "Olive oil", "amount": "1", "unit": "tsp"},
            ],
            "instructions": [
                "Beat eggs in a bowl",
                "Sauté vegetables in olive oil",
                "Pour eggs over vegetables",
                "Add cheese and fold omelette",
            ],
            "prep_time_minutes": 5,
            "cook_time_minutes": 10,
            "servings": 1,
            "calories_per_serving": 340,
            "protein_g": 24,
            "carbs_g": 8,
            "fat_g": 24,
            "fiber_g": 2,
            "tags": ["breakfast", "protein", "low-carb", "vegetarian", "gluten_free"],
            "cuisine": "American",
            "difficulty": "easy",
        },
        {
            "name": "Turkey and Avocado Wrap",
            "description": "Balanced lunch with lean protein",
            "ingredients": [
                {"name": "Whole wheat tortilla", "amount": "1", "unit": "piece"},
                {"name": "Turkey breast", "amount": "100", "unit": "g"},
                {"name": "Avocado", "amount": "50", "unit": "g"},
                {"name": "Lettuce", "amount": "30", "unit": "g"},
                {"name": "Tomato", "amount": "50", "unit": "g"},
            ],
            "instructions": [
                "Lay tortilla flat",
                "Layer turkey, avocado, lettuce, and tomato",
                "Roll tightly",
                "Cut in half",
            ],
            "prep_time_minutes": 5,
            "cook_time_minutes": 0,
            "servings": 1,
            "calories_per_serving": 390,
            "protein_g": 28,
            "carbs_g": 38,
            "fat_g": 14,
            "fiber_g": 8,
            "tags": ["lunch", "quick", "protein"],
            "cuisine": "American",
            "difficulty": "easy",
        },
        {
            "name": "Tofu Stir-Fry",
            "description": "Vegetarian protein with mixed vegetables",
            "ingredients": [
                {"name": "Firm tofu", "amount": "200", "unit": "g"},
                {"name": "Mixed vegetables", "amount": "200", "unit": "g"},
                {"name": "Soy sauce", "amount": "2", "unit": "tbsp"},
                {"name": "Ginger", "amount": "1", "unit": "tsp"},
                {"name": "Brown rice", "amount": "80", "unit": "g"},
            ],
            "instructions": [
                "Cook brown rice",
                "Press and cube tofu",
                "Stir-fry tofu until golden",
                "Add vegetables and sauce",
                "Serve over rice",
            ],
            "prep_time_minutes": 15,
            "cook_time_minutes": 20,
            "servings": 1,
            "calories_per_serving": 480,
            "protein_g": 26,
            "carbs_g": 62,
            "fat_g": 14,
            "fiber_g": 7,
            "tags": ["dinner", "vegetarian", "vegan", "protein"],
            "cuisine": "Asian",
            "difficulty": "medium",
        },
        {
            "name": "Protein Smoothie",
            "description": "Quick post-workout protein shake",
            "ingredients": [
                {"name": "Protein powder", "amount": "30", "unit": "g"},
                {"name": "Banana", "amount": "1", "unit": "piece"},
                {"name": "Almond milk", "amount": "300", "unit": "ml"},
                {"name": "Peanut butter", "amount": "1", "unit": "tbsp"},
                {"name": "Ice", "amount": "5", "unit": "cubes"},
            ],
            "instructions": [
                "Add all ingredients to blender",
                "Blend until smooth",
                "Serve immediately",
            ],
            "prep_time_minutes": 3,
            "cook_time_minutes": 0,
            "servings": 1,
            "calories_per_serving": 380,
            "protein_g": 32,
            "carbs_g": 38,
            "fat_g": 12,
            "fiber_g": 4,
            "tags": ["snack", "protein", "quick", "vegetarian"],
            "cuisine": "American",
            "difficulty": "easy",
        },
        {
            "name": "Beef and Vegetable Bowl",
            "description": "High-protein dinner with lean beef",
            "ingredients": [
                {"name": "Lean beef", "amount": "150", "unit": "g"},
                {"name": "Sweet potato", "amount": "150", "unit": "g"},
                {"name": "Broccoli", "amount": "100", "unit": "g"},
                {"name": "Carrots", "amount": "50", "unit": "g"},
                {"name": "Olive oil", "amount": "1", "unit": "tbsp"},
            ],
            "instructions": [
                "Roast sweet potato cubes",
                "Sear beef in olive oil",
                "Steam vegetables",
                "Combine in a bowl",
            ],
            "prep_time_minutes": 10,
            "cook_time_minutes": 25,
            "servings": 1,
            "calories_per_serving": 520,
            "protein_g": 38,
            "carbs_g": 48,
            "fat_g": 18,
            "fiber_g": 9,
            "tags": ["dinner", "protein", "gluten_free", "paleo"],
            "cuisine": "American",
            "difficulty": "medium",
        },
        {
            "name": "Chickpea Salad",
            "description": "Plant-based protein salad",
            "ingredients": [
                {"name": "Chickpeas", "amount": "200", "unit": "g"},
                {"name": "Cucumber", "amount": "100", "unit": "g"},
                {"name": "Red onion", "amount": "50", "unit": "g"},
                {"name": "Feta cheese", "amount": "40", "unit": "g"},
                {"name": "Olive oil", "amount": "2", "unit": "tbsp"},
                {"name": "Lemon juice", "amount": "2", "unit": "tbsp"},
            ],
            "instructions": [
                "Drain and rinse chickpeas",
                "Dice vegetables",
                "Combine all ingredients",
                "Dress with oil and lemon",
            ],
            "prep_time_minutes": 10,
            "cook_time_minutes": 0,
            "servings": 1,
            "calories_per_serving": 420,
            "protein_g": 18,
            "carbs_g": 42,
            "fat_g": 20,
            "fiber_g": 12,
            "tags": ["lunch", "vegetarian", "quick", "gluten_free"],
            "cuisine": "Mediterranean",
            "difficulty": "easy",
        },
        {
            "name": "Overnight Oats",
            "description": "Make-ahead breakfast with complex carbs",
            "ingredients": [
                {"name": "Rolled oats", "amount": "60", "unit": "g"},
                {"name": "Milk", "amount": "200", "unit": "ml"},
                {"name": "Chia seeds", "amount": "1", "unit": "tbsp"},
                {"name": "Berries", "amount": "100", "unit": "g"},
                {"name": "Maple syrup", "amount": "1", "unit": "tbsp"},
            ],
            "instructions": [
                "Mix oats, milk, and chia seeds",
                "Refrigerate overnight",
                "Top with berries and syrup in morning",
            ],
            "prep_time_minutes": 5,
            "cook_time_minutes": 0,
            "servings": 1,
            "calories_per_serving": 350,
            "protein_g": 12,
            "carbs_g": 58,
            "fat_g": 8,
            "fiber_g": 10,
            "tags": ["breakfast", "vegetarian", "make-ahead"],
            "cuisine": "American",
            "difficulty": "easy",
        },
    ]

    for recipe_data in recipes:
        recipe = Recipe(
            id=uuid.uuid4(),
            **recipe_data,
            created_at=datetime.utcnow(),
        )
        db.add(recipe)

    print("✓ Seeded 10 demo recipes")


def seed_users(db):
    """Seed 3 demo users"""
    users_data = [
        {
            "email": "demo@example.com",
            "password": "demo1234",
            "profile": {
                "name": "Demo User",
                "age": 30,
                "gender": "male",
                "height_cm": 178,
                "weight_kg": 80,
                "activity_level": "moderately_active",
                "dietary_restrictions": ["none"],
                "allergies": [],
                "cuisine_preferences": ["Mediterranean", "American"],
                "budget_per_day": 30.0,
                "location": "Tel Aviv, Israel",
                "timezone": "Asia/Jerusalem",
            },
            "goal": {
                "goal_type": "lose_weight",
                "target_weight_kg": 75,
                "daily_calorie_target": 2000,
                "macro_protein_g": 150,
                "macro_carbs_g": 200,
                "macro_fat_g": 67,
                "hydration_target_ml": 2500,
                "meal_count_per_day": 3,
                "training_days_per_week": 4,
            },
        },
        {
            "email": "vegan@example.com",
            "password": "vegan1234",
            "profile": {
                "name": "Vegan User",
                "age": 28,
                "gender": "female",
                "height_cm": 165,
                "weight_kg": 58,
                "activity_level": "lightly_active",
                "dietary_restrictions": ["vegan"],
                "allergies": [],
                "cuisine_preferences": ["Asian", "Mediterranean"],
                "budget_per_day": 25.0,
                "location": "San Francisco, CA",
                "timezone": "America/Los_Angeles",
            },
            "goal": {
                "goal_type": "maintain",
                "daily_calorie_target": 1800,
                "macro_protein_g": 90,
                "macro_carbs_g": 225,
                "macro_fat_g": 60,
                "hydration_target_ml": 2000,
                "meal_count_per_day": 4,
                "training_days_per_week": 3,
            },
        },
        {
            "email": "athlete@example.com",
            "password": "athlete1234",
            "profile": {
                "name": "Athlete User",
                "age": 25,
                "gender": "male",
                "height_cm": 185,
                "weight_kg": 90,
                "activity_level": "very_active",
                "dietary_restrictions": ["none"],
                "allergies": [],
                "cuisine_preferences": ["American", "Asian"],
                "budget_per_day": 40.0,
                "location": "New York, NY",
                "timezone": "America/New_York",
            },
            "goal": {
                "goal_type": "gain_muscle",
                "target_weight_kg": 95,
                "daily_calorie_target": 3000,
                "macro_protein_g": 200,
                "macro_carbs_g": 350,
                "macro_fat_g": 100,
                "hydration_target_ml": 3500,
                "meal_count_per_day": 5,
                "training_days_per_week": 6,
            },
        },
    ]

    for user_data in users_data:
        # Create user
        user = User(
            id=uuid.uuid4(),
            email=user_data["email"],
            password_hash=get_password_hash(user_data["password"]),
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        db.add(user)
        db.flush()

        # Create profile
        profile = Profile(
            id=uuid.uuid4(),
            user_id=user.id,
            **user_data["profile"],
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        db.add(profile)

        # Create goal
        goal = Goal(
            id=uuid.uuid4(),
            user_id=user.id,
            **user_data["goal"],
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        db.add(goal)

        # Create gamification record
        gamification = Gamification(
            id=uuid.uuid4(),
            user_id=user.id,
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
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        db.add(gamification)

        print(f"✓ Seeded user: {user_data['email']} (password: {user_data['password']})")


def main():
    """Main seed function"""
    db = SessionLocal()
    try:
        print("Starting database seed...")
        seed_recipes(db)
        seed_users(db)
        db.commit()
        print("\n✓ Database seeded successfully!")
        print("\nDemo users:")
        print("  - demo@example.com (password: demo1234)")
        print("  - vegan@example.com (password: vegan1234)")
        print("  - athlete@example.com (password: athlete1234)")
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
