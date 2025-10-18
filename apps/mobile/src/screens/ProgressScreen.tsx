/**
 * Progress Screen - Gamification and stats
 */
import React, { useEffect } from "react";
import { View, Text, ScrollView } from "react-native";
import { useGameStore } from "../stores/gameStore";
import { BadgeRow } from "../components/BadgeRow";

export const ProgressScreen: React.FC = () => {
  const { gamification, loadGamification } = useGameStore();

  useEffect(() => {
    loadGamification();
  }, []);

  if (!gamification) {
    return (
      <View className="flex-1 justify-center items-center">
        <Text>Loading...</Text>
      </View>
    );
  }

  return (
    <ScrollView className="flex-1 bg-gray-50 p-4">
      <Text className="text-2xl font-bold mb-4">Your Progress</Text>

      <View className="bg-white rounded-lg p-4 shadow-sm mb-4">
        <Text className="text-lg font-bold mb-2">Stats</Text>
        <View className="flex-row justify-between mb-2">
          <Text className="text-gray-600">Total Points</Text>
          <Text className="font-bold text-lg">{gamification.total_points}</Text>
        </View>
        <View className="flex-row justify-between mb-2">
          <Text className="text-gray-600">Current Streak</Text>
          <Text className="font-bold text-lg">{gamification.streak_days} days 🔥</Text>
        </View>
      </View>

      <View className="bg-white rounded-lg p-4 shadow-sm mb-4">
        <Text className="text-lg font-bold mb-2">Achievements</Text>
        <View className="flex-row justify-between py-2 border-b border-gray-100">
          <Text className="text-gray-600">Meals Completed</Text>
          <Text className="font-semibold">{gamification.counters.on_time_meals}</Text>
        </View>
        <View className="flex-row justify-between py-2 border-b border-gray-100">
          <Text className="text-gray-600">Hydration Goals</Text>
          <Text className="font-semibold">{gamification.counters.hydration_goals_met}</Text>
        </View>
        <View className="flex-row justify-between py-2 border-b border-gray-100">
          <Text className="text-gray-600">Protein Targets</Text>
          <Text className="font-semibold">{gamification.counters.protein_targets_met}</Text>
        </View>
        <View className="flex-row justify-between py-2">
          <Text className="text-gray-600">Recipes Tried</Text>
          <Text className="font-semibold">{gamification.counters.recipes_tried}</Text>
        </View>
      </View>

      <BadgeRow badges={gamification.badges} />
    </ScrollView>
  );
};
