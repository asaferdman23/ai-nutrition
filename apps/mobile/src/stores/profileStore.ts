/**
 * User profile and goals store
 */
import { create } from "zustand";
import type { Profile, Goal } from "@ai-nutrition/shared";
import { api } from "../lib/api";

interface ProfileState {
  profile: Profile | null;
  goal: Goal | null;
  isLoading: boolean;
  error: string | null;
  hasCompletedOnboarding: boolean;

  // Actions
  loadProfile: () => Promise<void>;
  loadGoal: () => Promise<void>;
  saveProfile: (data: any) => Promise<void>;
  saveGoal: (data: any) => Promise<void>;
  checkOnboardingStatus: () => Promise<void>;
}

export const useProfileStore = create<ProfileState>((set, get) => ({
  profile: null,
  goal: null,
  isLoading: false,
  error: null,
  hasCompletedOnboarding: false,

  loadProfile: async () => {
    set({ isLoading: true });
    try {
      const profile = await api.getProfile();
      set({ profile, isLoading: false });
    } catch (error: any) {
      if (error.response?.status !== 404) {
        set({ error: "Failed to load profile", isLoading: false });
      } else {
        set({ isLoading: false });
      }
    }
  },

  loadGoal: async () => {
    set({ isLoading: true });
    try {
      const goal = await api.getGoal();
      set({ goal, isLoading: false });
    } catch (error: any) {
      if (error.response?.status !== 404) {
        set({ error: "Failed to load goal", isLoading: false });
      } else {
        set({ isLoading: false });
      }
    }
  },

  saveProfile: async (data: any) => {
    set({ isLoading: true, error: null });
    try {
      const profile = get().profile
        ? await api.updateProfile(data)
        : await api.createProfile(data);
      set({ profile, isLoading: false });
    } catch (error: any) {
      set({
        error: error.response?.data?.detail || "Failed to save profile",
        isLoading: false,
      });
      throw error;
    }
  },

  saveGoal: async (data: any) => {
    set({ isLoading: true, error: null });
    try {
      const goal = get().goal ? await api.updateGoal(data) : await api.createGoal(data);
      set({ goal, isLoading: false });
    } catch (error: any) {
      set({
        error: error.response?.data?.detail || "Failed to save goal",
        isLoading: false,
      });
      throw error;
    }
  },

  checkOnboardingStatus: async () => {
    await get().loadProfile();
    await get().loadGoal();
    const hasCompleted = !!(get().profile && get().goal);
    set({ hasCompletedOnboarding: hasCompleted });
  },
}));
