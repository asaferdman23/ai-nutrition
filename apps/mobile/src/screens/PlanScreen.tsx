/**
 * Daily Plan Screen - Shows meals, macros, and hydration
 */
import React, { useEffect, useState } from "react";
import { View, Text, ScrollView, TouchableOpacity, RefreshControl } from "react-native";
import { usePlanStore } from "../stores/planStore";
import { useGameStore } from "../stores/gameStore";
import { MacroRings } from "../components/MacroRings";
import { HydrationTracker } from "../components/HydrationTracker";
import { MealCard } from "../components/MealCard";
import { api } from "../lib/api";
import type { Recipe } from "@ai-nutrition/shared";

export const PlanScreen: React.FC = () => {
  const { currentPlan, getTodayPlan, updateHydration, completeMeal, isLoading } = usePlanStore();
  const { processEvent } = useGameStore();
  const [recipes, setRecipes] = useState<Map<string, Recipe>>(new Map());
  const [refreshing, setRefreshing] = useState(false);

  useEffect(() => {
    loadPlan();
  }, []);

  const loadPlan = async () => {
    await getTodayPlan();
    if (currentPlan) {
      loadRecipes();
    }
  };

  const loadRecipes = async () => {
    if (!currentPlan) return;
    const recipeMap = new Map<string, Recipe>();
    for (const meal of currentPlan.meals) {
      try {
        const recipe = await api.getRecipe(meal.recipe_id);
        recipeMap.set(meal.recipe_id, recipe);
      } catch (error) {
        console.error("Failed to load recipe:", error);
      }
    }
    setRecipes(recipeMap);
  };

  const handleRefresh = async () => {
    setRefreshing(true);
    await loadPlan();
    setRefreshing(false);
  };

  const handleHydrationIncrement = async (amount: number) => {
    if (!currentPlan) return;
    const newTotal = currentPlan.hydration_consumed_ml + amount;
    await updateHydration(currentPlan.id, newTotal);

    // Check if goal met
    const goal = await api.getGoal();
    if (newTotal >= goal.hydration_target_ml) {
      await processEvent({ type: "hydration_goal_met" });
    }
  };

  const handleMealComplete = async (mealId: string) => {
    if (!currentPlan) return;
    await completeMeal(currentPlan.id, mealId);
    await processEvent({ type: "meal_completed" });
  };

  if (isLoading || !currentPlan) {
    return (
      <View className="flex-1 items-center justify-center">
        <Text>Loading your plan...</Text>
      </View>
    );
  }

  // Calculate macro targets (would come from goal in real app)
  const macros = {
    protein: { current: currentPlan.total_protein_g, target: 150 },
    carbs: { current: currentPlan.total_carbs_g, target: 200 },
    fat: { current: currentPlan.total_fat_g, target: 67 },
    calories: { current: currentPlan.total_calories, target: 2000 },
  };

  return (
    <ScrollView
      className="flex-1 bg-gray-50"
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={handleRefresh} />}
    >
      <View className="p-4">
        <Text className="text-2xl font-bold mb-4">Today's Plan</Text>

        <MacroRings {...macros} />

        <View className="my-4">
          <HydrationTracker
            current={currentPlan.hydration_consumed_ml}
            target={2500}
            onIncrement={handleHydrationIncrement}
          />
        </View>

        <Text className="text-xl font-bold mb-3">Meals</Text>
        {currentPlan.meals.map((meal) => {
          const recipe = recipes.get(meal.recipe_id);
          if (!recipe) return null;
          return (
            <MealCard
              key={meal.id}
              meal={meal}
              recipe={recipe}
              onComplete={() => handleMealComplete(meal.id)}
              onSwap={() => {
                /* TODO: Implement swap modal */
              }}
              onOrder={() => {
                /* TODO: Implement order modal */
              }}
            />
          );
        })}
      </View>
    </ScrollView>
  );
};
