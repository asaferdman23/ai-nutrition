/**
 * Macro nutrients ring visualization component
 */
import React from "react";
import { View, Text } from "react-native";
import Svg, { Circle } from "react-native-svg";

interface MacroRingsProps {
  protein: { current: number; target: number };
  carbs: { current: number; target: number };
  fat: { current: number; target: number };
  calories: { current: number; target: number };
}

export const MacroRings: React.FC<MacroRingsProps> = ({ protein, carbs, fat, calories }) => {
  const renderRing = (
    current: number,
    target: number,
    radius: number,
    color: string,
    label: string
  ) => {
    const percentage = Math.min((current / target) * 100, 100);
    const circumference = 2 * Math.PI * radius;
    const strokeDashoffset = circumference - (circumference * percentage) / 100;

    return (
      <View className="items-center mb-4">
        <View className="relative items-center justify-center">
          <Svg width={radius * 2 + 20} height={radius * 2 + 20}>
            {/* Background circle */}
            <Circle
              cx={(radius * 2 + 20) / 2}
              cy={(radius * 2 + 20) / 2}
              r={radius}
              stroke="#e5e7eb"
              strokeWidth="8"
              fill="none"
            />
            {/* Progress circle */}
            <Circle
              cx={(radius * 2 + 20) / 2}
              cy={(radius * 2 + 20) / 2}
              r={radius}
              stroke={color}
              strokeWidth="8"
              fill="none"
              strokeDasharray={circumference}
              strokeDashoffset={strokeDashoffset}
              strokeLinecap="round"
              transform={`rotate(-90 ${(radius * 2 + 20) / 2} ${(radius * 2 + 20) / 2})`}
            />
          </Svg>
          <View className="absolute items-center">
            <Text className="text-2xl font-bold">{Math.round(current)}</Text>
            <Text className="text-xs text-gray-500">/ {Math.round(target)}</Text>
          </View>
        </View>
        <Text className="text-sm font-medium mt-2">{label}</Text>
      </View>
    );
  };

  return (
    <View className="bg-white rounded-lg p-4 shadow-sm">
      <Text className="text-lg font-bold mb-4">Today's Macros</Text>
      <View className="flex-row justify-around">
        {renderRing(protein.current, protein.target, 40, "#10b981", "Protein")}
        {renderRing(carbs.current, carbs.target, 40, "#f59e0b", "Carbs")}
        {renderRing(fat.current, fat.target, 40, "#ef4444", "Fat")}
      </View>
      <View className="mt-4 items-center">
        {renderRing(calories.current, calories.target, 60, "#6366f1", "Calories")}
      </View>
    </View>
  );
};
