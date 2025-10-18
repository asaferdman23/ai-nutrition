"""Recipe search service with similarity matching (RAG-like)"""
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import Recipe
import numpy as np
from uuid import UUID


class RecipeSearchService:
    """Service for searching and matching recipes based on semantic similarity and macros"""

    def __init__(self, db: Session):
        self.db = db

    def find_similar_recipe(
        self,
        current_recipe_id: UUID,
        target_calories: float,
        target_protein: float,
        target_carbs: float,
        target_fat: float,
        meal_type: str,
        tolerance: float = 0.15,  # 15% tolerance
    ) -> Optional[Recipe]:
        """
        Find a recipe similar to the target macros using cosine similarity.
        This is a simplified RAG-like approach using in-memory vectors.
        For production, consider using pgvector extension.
        """
        # Get all recipes except the current one
        candidates = (
            self.db.query(Recipe)
            .filter(Recipe.id != current_recipe_id)
            .all()
        )

        if not candidates:
            return None

        # Create target vector [calories, protein, carbs, fat]
        target_vector = np.array([target_calories, target_protein, target_carbs, target_fat])

        best_recipe = None
        best_score = float("inf")

        for recipe in candidates:
            # Create recipe vector
            recipe_vector = np.array([
                recipe.calories_per_serving,
                recipe.protein_g,
                recipe.carbs_g,
                recipe.fat_g,
            ])

            # Calculate cosine similarity (lower distance is better)
            distance = self._calculate_macro_distance(target_vector, recipe_vector)

            # Check if within tolerance
            if distance < best_score:
                # Additional check: ensure macros are within tolerance
                calorie_diff = abs(recipe.calories_per_serving - target_calories) / target_calories
                protein_diff = abs(recipe.protein_g - target_protein) / max(target_protein, 1)
                carbs_diff = abs(recipe.carbs_g - target_carbs) / max(target_carbs, 1)
                fat_diff = abs(recipe.fat_g - target_fat) / max(target_fat, 1)

                avg_diff = (calorie_diff + protein_diff + carbs_diff + fat_diff) / 4

                if avg_diff <= tolerance:
                    best_score = distance
                    best_recipe = recipe

        return best_recipe

    def _calculate_macro_distance(self, vec1: np.ndarray, vec2: np.ndarray) -> float:
        """Calculate normalized Euclidean distance between two macro vectors"""
        # Normalize vectors
        vec1_norm = vec1 / (np.linalg.norm(vec1) + 1e-9)
        vec2_norm = vec2 / (np.linalg.norm(vec2) + 1e-9)

        # Calculate distance
        return float(np.linalg.norm(vec1_norm - vec2_norm))

    def search_by_embedding(self, query: str, limit: int = 10) -> List[Recipe]:
        """
        Placeholder for future LLM-based semantic search.
        Currently performs simple keyword matching.

        TODO: Integrate with OpenAI embeddings or local embedding model
        for true semantic search over recipe names/descriptions.
        """
        recipes = (
            self.db.query(Recipe)
            .filter(
                func.lower(Recipe.name).contains(query.lower())
                | func.lower(Recipe.description).contains(query.lower())
            )
            .limit(limit)
            .all()
        )
        return recipes
