/**
 * Hydration tracking component
 */
import React from "react";
import { View, Text, TouchableOpacity } from "react-native";
import Svg, { Path } from "react-native-svg";

interface HydrationTrackerProps {
  current: number;
  target: number;
  onIncrement: (amount: number) => void;
}

export const HydrationTracker: React.FC<HydrationTrackerProps> = ({
  current,
  target,
  onIncrement,
}) => {
  const percentage = Math.min((current / target) * 100, 100);

  return (
    <View className="bg-blue-50 rounded-lg p-4 shadow-sm">
      <Text className="text-lg font-bold mb-2">Hydration</Text>
      <View className="flex-row items-end justify-between">
        <View className="flex-1 items-center">
          {/* Water glass visualization */}
          <View className="relative w-20 h-32 border-2 border-blue-400 rounded-b-lg overflow-hidden">
            <View
              className="absolute bottom-0 left-0 right-0 bg-blue-400"
              style={{ height: `${percentage}%` }}
            />
          </View>
          <Text className="text-sm font-medium mt-2">
            {current} / {target} ml
          </Text>
        </View>
        <View className="flex-1">
          <TouchableOpacity
            onPress={() => onIncrement(250)}
            className="bg-blue-500 rounded-lg py-2 px-4 mb-2"
          >
            <Text className="text-white font-medium text-center">+ 250ml</Text>
          </TouchableOpacity>
          <TouchableOpacity
            onPress={() => onIncrement(500)}
            className="bg-blue-500 rounded-lg py-2 px-4"
          >
            <Text className="text-white font-medium text-center">+ 500ml</Text>
          </TouchableOpacity>
        </View>
      </View>
    </View>
  );
};
