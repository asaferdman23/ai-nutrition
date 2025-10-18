/**
 * Onboarding Screen - Multi-step wizard
 * Simplified version showing the structure
 */
import React, { useState } from "react";
import { View, Text, TextInput, TouchableOpacity, ScrollView } from "react-native";
import { useProfileStore } from "../stores/profileStore";
import { usePlanStore } from "../stores/planStore";
import { addDays } from "date-fns";

export const OnboardingScreen: React.FC = () => {
  const [step, setStep] = useState(1);
  const [profileData, setProfileData] = useState({
    name: "",
    age: "",
    gender: "male",
    height_cm: "",
    weight_kg: "",
    activity_level: "moderately_active",
  });
  const [goalData, setGoalData] = useState({
    goal_type: "lose_weight",
    daily_calorie_target: "",
    macro_protein_g: "",
    macro_carbs_g: "",
    macro_fat_g: "",
  });

  const { saveProfile, saveGoal } = useProfileStore();
  const { generatePlans } = usePlanStore();

  const handleComplete = async () => {
    try {
      // Save profile
      await saveProfile({
        ...profileData,
        age: parseInt(profileData.age),
        height_cm: parseFloat(profileData.height_cm),
        weight_kg: parseFloat(profileData.weight_kg),
        dietary_restrictions: [],
        allergies: [],
        cuisine_preferences: [],
      });

      // Save goal
      await saveGoal({
        ...goalData,
        daily_calorie_target: parseFloat(goalData.daily_calorie_target),
        macro_protein_g: parseFloat(goalData.macro_protein_g),
        macro_carbs_g: parseFloat(goalData.macro_carbs_g),
        macro_fat_g: parseFloat(goalData.macro_fat_g),
        hydration_target_ml: 2500,
        meal_count_per_day: 3,
        training_days_per_week: 0,
      });

      // Generate initial 3-day plan
      const today = new Date();
      await generatePlans(today, addDays(today, 2));
    } catch (error) {
      console.error("Onboarding failed:", error);
    }
  };

  if (step === 1) {
    return (
      <ScrollView className="flex-1 bg-white p-6">
        <Text className="text-2xl font-bold mb-6">Tell us about yourself</Text>

        <TextInput
          className="border border-gray-300 rounded-lg p-4 mb-4"
          placeholder="Name"
          value={profileData.name}
          onChangeText={(text) => setProfileData({ ...profileData, name: text })}
        />

        <TextInput
          className="border border-gray-300 rounded-lg p-4 mb-4"
          placeholder="Age"
          value={profileData.age}
          onChangeText={(text) => setProfileData({ ...profileData, age: text })}
          keyboardType="numeric"
        />

        <TextInput
          className="border border-gray-300 rounded-lg p-4 mb-4"
          placeholder="Height (cm)"
          value={profileData.height_cm}
          onChangeText={(text) => setProfileData({ ...profileData, height_cm: text })}
          keyboardType="numeric"
        />

        <TextInput
          className="border border-gray-300 rounded-lg p-4 mb-6"
          placeholder="Weight (kg)"
          value={profileData.weight_kg}
          onChangeText={(text) => setProfileData({ ...profileData, weight_kg: text })}
          keyboardType="numeric"
        />

        <TouchableOpacity
          onPress={() => setStep(2)}
          className="bg-primary rounded-lg p-4"
        >
          <Text className="text-white font-bold text-center">Next</Text>
        </TouchableOpacity>
      </ScrollView>
    );
  }

  return (
    <ScrollView className="flex-1 bg-white p-6">
      <Text className="text-2xl font-bold mb-6">Your Goals</Text>

      <TextInput
        className="border border-gray-300 rounded-lg p-4 mb-4"
        placeholder="Daily Calorie Target"
        value={goalData.daily_calorie_target}
        onChangeText={(text) => setGoalData({ ...goalData, daily_calorie_target: text })}
        keyboardType="numeric"
      />

      <TextInput
        className="border border-gray-300 rounded-lg p-4 mb-4"
        placeholder="Protein (g)"
        value={goalData.macro_protein_g}
        onChangeText={(text) => setGoalData({ ...goalData, macro_protein_g: text })}
        keyboardType="numeric"
      />

      <TextInput
        className="border border-gray-300 rounded-lg p-4 mb-4"
        placeholder="Carbs (g)"
        value={goalData.macro_carbs_g}
        onChangeText={(text) => setGoalData({ ...goalData, macro_carbs_g: text })}
        keyboardType="numeric"
      />

      <TextInput
        className="border border-gray-300 rounded-lg p-4 mb-6"
        placeholder="Fat (g)"
        value={goalData.macro_fat_g}
        onChangeText={(text) => setGoalData({ ...goalData, macro_fat_g: text })}
        keyboardType="numeric"
      />

      <TouchableOpacity
        onPress={handleComplete}
        className="bg-primary rounded-lg p-4"
      >
        <Text className="text-white font-bold text-center">Complete Setup</Text>
      </TouchableOpacity>
    </ScrollView>
  );
};
