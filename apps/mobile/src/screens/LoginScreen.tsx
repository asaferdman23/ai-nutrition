/**
 * Login/Register Screen
 */
import React, { useState } from "react";
import { View, Text, TextInput, TouchableOpacity, Alert } from "react-native";
import { useUserStore } from "../stores/userStore";

export const LoginScreen: React.FC = () => {
  const [isLogin, setIsLogin] = useState(true);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const { login, register, isLoading, error } = useUserStore();

  const handleSubmit = async () => {
    try {
      if (isLogin) {
        await login(email, password);
      } else {
        await register(email, password);
      }
    } catch (err) {
      Alert.alert("Error", error || "Authentication failed");
    }
  };

  return (
    <View className="flex-1 bg-white p-6 justify-center">
      <Text className="text-3xl font-bold mb-8 text-center">AI Nutrition</Text>

      <TextInput
        className="border border-gray-300 rounded-lg p-4 mb-4"
        placeholder="Email"
        value={email}
        onChangeText={setEmail}
        autoCapitalize="none"
        keyboardType="email-address"
      />

      <TextInput
        className="border border-gray-300 rounded-lg p-4 mb-6"
        placeholder="Password"
        value={password}
        onChangeText={setPassword}
        secureTextEntry
      />

      <TouchableOpacity
        onPress={handleSubmit}
        disabled={isLoading}
        className={`bg-primary rounded-lg p-4 mb-4 ${isLoading ? "opacity-50" : ""}`}
      >
        <Text className="text-white font-bold text-center">
          {isLoading ? "Loading..." : isLogin ? "Login" : "Register"}
        </Text>
      </TouchableOpacity>

      <TouchableOpacity onPress={() => setIsLogin(!isLogin)}>
        <Text className="text-center text-gray-600">
          {isLogin ? "Need an account? Register" : "Have an account? Login"}
        </Text>
      </TouchableOpacity>
    </View>
  );
};
