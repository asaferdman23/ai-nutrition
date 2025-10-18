/**
 * Meal plan store
 */
import { create } from "zustand";
import type { MealPlan } from "@ai-nutrition/shared";
import { api } from "../lib/api";
import { format } from "date-fns";

interface PlanState {
  currentPlan: MealPlan | null;
  plans: Map<string, MealPlan>;
  isLoading: boolean;
  error: string | null;

  // Actions
  loadPlan: (date: string) => Promise<void>;
  generatePlans: (startDate: Date, endDate: Date) => Promise<void>;
  updateHydration: (planId: string, ml: number) => Promise<void>;
  completeMeal: (planId: string, mealId: string) => Promise<void>;
  getTodayPlan: () => Promise<void>;
}

export const usePlanStore = create<PlanState>((set, get) => ({
  currentPlan: null,
  plans: new Map(),
  isLoading: false,
  error: null,

  loadPlan: async (date: string) => {
    set({ isLoading: true, error: null });
    try {
      const plan = await api.getPlan(date);
      const plans = new Map(get().plans);
      plans.set(date, plan);
      set({
        currentPlan: plan,
        plans,
        isLoading: false,
      });
    } catch (error: any) {
      set({
        error: error.response?.data?.detail || "Failed to load plan",
        isLoading: false,
      });
    }
  },

  generatePlans: async (startDate: Date, endDate: Date) => {
    set({ isLoading: true, error: null });
    try {
      const plans = await api.generatePlan({
        date_range: {
          start_date: format(startDate, "yyyy-MM-dd"),
          end_date: format(endDate, "yyyy-MM-dd"),
        },
      });

      const plansMap = new Map(get().plans);
      plans.forEach((plan) => {
        plansMap.set(plan.date, plan);
      });

      set({
        plans: plansMap,
        isLoading: false,
      });
    } catch (error: any) {
      set({
        error: error.response?.data?.detail || "Failed to generate plans",
        isLoading: false,
      });
      throw error;
    }
  },

  updateHydration: async (planId: string, ml: number) => {
    try {
      const updatedPlan = await api.updateHydration(planId, ml);
      const plans = new Map(get().plans);
      plans.set(updatedPlan.date, updatedPlan);
      set({
        currentPlan: updatedPlan,
        plans,
      });
    } catch (error: any) {
      set({ error: "Failed to update hydration" });
    }
  },

  completeMeal: async (planId: string, mealId: string) => {
    try {
      const updatedPlan = await api.completeMeal(planId, mealId);
      const plans = new Map(get().plans);
      plans.set(updatedPlan.date, updatedPlan);
      set({
        currentPlan: updatedPlan,
        plans,
      });
    } catch (error: any) {
      set({ error: "Failed to complete meal" });
    }
  },

  getTodayPlan: async () => {
    const today = format(new Date(), "yyyy-MM-dd");
    await get().loadPlan(today);
  },
}));
