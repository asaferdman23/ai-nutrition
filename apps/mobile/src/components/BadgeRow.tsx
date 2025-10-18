/**
 * Badge display component for gamification
 */
import React from "react";
import { View, Text, ScrollView } from "react-native";
import type { BadgeType } from "@ai-nutrition/shared";

interface BadgeRowProps {
  badges: BadgeType[];
}

const badgeInfo: Record<BadgeType, { emoji: string; name: string; description: string }> = {
  hydration_hero: {
    emoji: "💧",
    name: "Hydration Hero",
    description: "Met 30+ hydration goals",
  },
  protein_pro: {
    emoji: "💪",
    name: "Protein Pro",
    description: "Hit 50+ protein targets",
  },
  streak_master: {
    emoji: "🔥",
    name: "Streak Master",
    description: "14+ day streak",
  },
  early_bird: {
    emoji: "🌅",
    name: "Early Bird",
    description: "20+ on-time meals",
  },
  meal_prep_champion: {
    emoji: "👨‍🍳",
    name: "Meal Prep Champion",
    description: "100+ meals completed",
  },
  variety_seeker: {
    emoji: "🌈",
    name: "Variety Seeker",
    description: "Tried 30+ recipes",
  },
};

export const BadgeRow: React.FC<BadgeRowProps> = ({ badges }) => {
  if (badges.length === 0) {
    return (
      <View className="bg-white rounded-lg p-4 shadow-sm">
        <Text className="text-lg font-bold mb-2">Badges</Text>
        <Text className="text-gray-500 text-center py-4">
          Complete challenges to earn badges!
        </Text>
      </View>
    );
  }

  return (
    <View className="bg-white rounded-lg p-4 shadow-sm">
      <Text className="text-lg font-bold mb-3">Badges ({badges.length})</Text>
      <ScrollView horizontal showsHorizontalScrollIndicator={false}>
        {badges.map((badge) => {
          const info = badgeInfo[badge];
          return (
            <View
              key={badge}
              className="bg-gradient-to-br from-yellow-100 to-yellow-200 rounded-lg p-3 mr-3 items-center"
              style={{ width: 100 }}
            >
              <Text className="text-3xl mb-1">{info.emoji}</Text>
              <Text className="text-xs font-semibold text-center">{info.name}</Text>
              <Text className="text-xs text-gray-600 text-center mt-1" numberOfLines={2}>
                {info.description}
              </Text>
            </View>
          );
        })}
      </ScrollView>
    </View>
  );
};
