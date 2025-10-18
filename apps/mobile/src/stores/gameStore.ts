/**
 * Gamification store
 */
import { create } from "zustand";
import type { Gamification, GameEvent } from "@ai-nutrition/shared";
import { api } from "../lib/api";

interface GameState {
  gamification: Gamification | null;
  isLoading: boolean;
  error: string | null;

  // Actions
  loadGamification: () => Promise<void>;
  processEvent: (event: GameEvent) => Promise<void>;
}

export const useGameStore = create<GameState>((set) => ({
  gamification: null,
  isLoading: false,
  error: null,

  loadGamification: async () => {
    set({ isLoading: true });
    try {
      const gamification = await api.getGamificationSummary();
      set({ gamification, isLoading: false });
    } catch (error: any) {
      set({
        error: "Failed to load gamification data",
        isLoading: false,
      });
    }
  },

  processEvent: async (event: GameEvent) => {
    try {
      const gamification = await api.processGameEvent(event);
      set({ gamification });
    } catch (error: any) {
      set({ error: "Failed to process event" });
    }
  },
}));
