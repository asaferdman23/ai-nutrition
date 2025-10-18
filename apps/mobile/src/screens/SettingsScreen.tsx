/**
 * Settings Screen
 */
import React from "react";
import { View, Text, TouchableOpacity } from "react-native";
import { useUserStore } from "../stores/userStore";

export const SettingsScreen: React.FC = () => {
  const { logout } = useUserStore();

  return (
    <View className="flex-1 bg-white p-6">
      <Text className="text-2xl font-bold mb-6">Settings</Text>

      <TouchableOpacity className="border-b border-gray-200 py-4">
        <Text className="text-base">Edit Profile</Text>
      </TouchableOpacity>

      <TouchableOpacity className="border-b border-gray-200 py-4">
        <Text className="text-base">Edit Goals</Text>
      </TouchableOpacity>

      <TouchableOpacity className="border-b border-gray-200 py-4">
        <Text className="text-base">Notification Settings</Text>
      </TouchableOpacity>

      <TouchableOpacity className="border-b border-gray-200 py-4">
        <Text className="text-base">Provider Preferences</Text>
      </TouchableOpacity>

      <View className="flex-1" />

      <TouchableOpacity
        onPress={logout}
        className="bg-red-500 rounded-lg p-4 mt-6"
      >
        <Text className="text-white font-bold text-center">Logout</Text>
      </TouchableOpacity>
    </View>
  );
};
