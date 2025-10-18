/**
 * Meal card component for displaying meals in plan
 */
import React from "react";
import { View, Text, TouchableOpacity } from "react-native";
import type { MealRef, Recipe } from "@ai-nutrition/shared";

interface MealCardProps {
  meal: MealRef;
  recipe: Recipe;
  onComplete?: () => void;
  onSwap?: () => void;
  onOrder?: () => void;
}

export const MealCard: React.FC<MealCardProps> = ({
  meal,
  recipe,
  onComplete,
  onSwap,
  onOrder,
}) => {
  const mealTypeColors: Record<string, string> = {
    breakfast: "bg-yellow-100 text-yellow-800",
    lunch: "bg-green-100 text-green-800",
    dinner: "bg-blue-100 text-blue-800",
    snack: "bg-purple-100 text-purple-800",
  };

  const totalTime = recipe.prep_time_minutes + recipe.cook_time_minutes;

  return (
    <View className={`bg-white rounded-lg p-4 shadow-sm mb-3 ${meal.completed ? "opacity-60" : ""}`}>
      <View className="flex-row justify-between items-start mb-2">
        <View>
          <View className="flex-row items-center mb-1">
            <View className={`px-2 py-1 rounded ${mealTypeColors[meal.meal_type]}`}>
              <Text className="text-xs font-medium capitalize">{meal.meal_type}</Text>
            </View>
            <Text className="ml-2 text-sm text-gray-500">{meal.scheduled_time}</Text>
          </View>
          <Text className="text-lg font-bold">{recipe.name}</Text>
        </View>
        {meal.completed && (
          <View className="bg-green-100 px-2 py-1 rounded">
            <Text className="text-green-800 text-xs font-medium">✓ Done</Text>
          </View>
        )}
      </View>

      <Text className="text-sm text-gray-600 mb-3" numberOfLines={2}>
        {recipe.description}
      </Text>

      <View className="flex-row justify-between mb-3">
        <View>
          <Text className="text-xs text-gray-500">Calories</Text>
          <Text className="text-sm font-semibold">{Math.round(recipe.calories_per_serving)}</Text>
        </View>
        <View>
          <Text className="text-xs text-gray-500">Protein</Text>
          <Text className="text-sm font-semibold">{Math.round(recipe.protein_g)}g</Text>
        </View>
        <View>
          <Text className="text-xs text-gray-500">Carbs</Text>
          <Text className="text-sm font-semibold">{Math.round(recipe.carbs_g)}g</Text>
        </View>
        <View>
          <Text className="text-xs text-gray-500">Fat</Text>
          <Text className="text-sm font-semibold">{Math.round(recipe.fat_g)}g</Text>
        </View>
        <View>
          <Text className="text-xs text-gray-500">Time</Text>
          <Text className="text-sm font-semibold">{totalTime}min</Text>
        </View>
      </View>

      {!meal.completed && (
        <View className="flex-row gap-2">
          {onComplete && (
            <TouchableOpacity
              onPress={onComplete}
              className="flex-1 bg-green-500 rounded-lg py-2 px-3"
            >
              <Text className="text-white font-medium text-center text-sm">Cook</Text>
            </TouchableOpacity>
          )}
          {onSwap && (
            <TouchableOpacity
              onPress={onSwap}
              className="flex-1 bg-blue-500 rounded-lg py-2 px-3"
            >
              <Text className="text-white font-medium text-center text-sm">Swap</Text>
            </TouchableOpacity>
          )}
          {onOrder && (
            <TouchableOpacity
              onPress={onOrder}
              className="flex-1 bg-orange-500 rounded-lg py-2 px-3"
            >
              <Text className="text-white font-medium text-center text-sm">Order</Text>
            </TouchableOpacity>
          )}
        </View>
      )}
    </View>
  );
};
