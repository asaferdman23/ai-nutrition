/**
 * API client for communicating with FastAPI backend
 */
import axios, { AxiosInstance } from "axios";
import * as SecureStore from "expo-secure-store";
import type {
  User,
  TokenResponse,
  Profile,
  ProfileInput,
  Goal,
  GoalInput,
  Recipe,
  MealPlan,
  GeneratePlanRequest,
  SwapRecipeRequest,
  Gamification,
  GameEvent,
  OrderSuggestion,
  OrderSuggestRequest,
} from "@ai-nutrition/shared";

const API_URL = process.env.API_URL || "http://localhost:8000/api/v1";

class ApiClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_URL,
      timeout: 30000,
      headers: {
        "Content-Type": "application/json",
      },
    });

    // Add request interceptor to inject auth token
    this.client.interceptors.request.use(
      async (config) => {
        const token = await this.getToken();
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Add response interceptor for error handling
    this.client.interceptors.response.use(
      (response) => response,
      async (error) => {
        if (error.response?.status === 401) {
          // Token expired or invalid - clear auth
          await this.clearToken();
        }
        return Promise.reject(error);
      }
    );
  }

  private async getToken(): Promise<string | null> {
    try {
      return await SecureStore.getItemAsync("auth_token");
    } catch {
      return null;
    }
  }

  private async setToken(token: string): Promise<void> {
    await SecureStore.setItemAsync("auth_token", token);
  }

  private async clearToken(): Promise<void> {
    await SecureStore.deleteItemAsync("auth_token");
  }

  // ========================================
  // Auth endpoints
  // ========================================

  async register(email: string, password: string): Promise<TokenResponse> {
    const response = await this.client.post<TokenResponse>("/auth/register", {
      email,
      password,
    });
    await this.setToken(response.data.access_token);
    return response.data;
  }

  async login(email: string, password: string): Promise<TokenResponse> {
    const response = await this.client.post<TokenResponse>("/auth/login", {
      email,
      password,
    });
    await this.setToken(response.data.access_token);
    return response.data;
  }

  async getMe(): Promise<User> {
    const response = await this.client.get<User>("/auth/me");
    return response.data;
  }

  async logout(): Promise<void> {
    await this.clearToken();
  }

  // ========================================
  // Profile endpoints
  // ========================================

  async getProfile(): Promise<Profile> {
    const response = await this.client.get<Profile>("/profile");
    return response.data;
  }

  async createProfile(data: ProfileInput): Promise<Profile> {
    const response = await this.client.post<Profile>("/profile", data);
    return response.data;
  }

  async updateProfile(data: ProfileInput): Promise<Profile> {
    const response = await this.client.put<Profile>("/profile", data);
    return response.data;
  }

  // ========================================
  // Goals endpoints
  // ========================================

  async getGoal(): Promise<Goal> {
    const response = await this.client.get<Goal>("/goals");
    return response.data;
  }

  async createGoal(data: GoalInput): Promise<Goal> {
    const response = await this.client.post<Goal>("/goals", data);
    return response.data;
  }

  async updateGoal(data: GoalInput): Promise<Goal> {
    const response = await this.client.put<Goal>("/goals", data);
    return response.data;
  }

  // ========================================
  // Recipes endpoints
  // ========================================

  async searchRecipes(params: {
    query?: string;
    tag?: string;
    cuisine?: string;
    max_time?: number;
    max_calories?: number;
    limit?: number;
    offset?: number;
  }): Promise<{ items: Recipe[]; total: number; limit: number; offset: number }> {
    const response = await this.client.get("/recipes", { params });
    return response.data;
  }

  async getRecipe(id: string): Promise<Recipe> {
    const response = await this.client.get<Recipe>(`/recipes/${id}`);
    return response.data;
  }

  async swapRecipe(data: SwapRecipeRequest): Promise<Recipe> {
    const response = await this.client.post<Recipe>("/recipes/swap", data);
    return response.data;
  }

  // ========================================
  // Meal Plan endpoints
  // ========================================

  async generatePlan(data: GeneratePlanRequest): Promise<MealPlan[]> {
    const response = await this.client.post<MealPlan[]>("/plan/generate", data);
    return response.data;
  }

  async getPlan(date: string): Promise<MealPlan> {
    const response = await this.client.get<MealPlan>(`/plan/${date}`);
    return response.data;
  }

  async updateHydration(planId: string, consumedMl: number): Promise<MealPlan> {
    const response = await this.client.put<MealPlan>(`/plan/${planId}/hydration`, null, {
      params: { consumed_ml: consumedMl },
    });
    return response.data;
  }

  async completeMeal(planId: string, mealId: string): Promise<MealPlan> {
    const response = await this.client.put<MealPlan>(`/plan/${planId}/meals/${mealId}/complete`);
    return response.data;
  }

  // ========================================
  // Gamification endpoints
  // ========================================

  async processGameEvent(event: GameEvent): Promise<Gamification> {
    const response = await this.client.post<Gamification>("/game/event", event);
    return response.data;
  }

  async getGamificationSummary(): Promise<Gamification> {
    const response = await this.client.get<Gamification>("/game/summary");
    return response.data;
  }

  // ========================================
  // Ordering endpoints
  // ========================================

  async getOrderSuggestions(data: OrderSuggestRequest): Promise<OrderSuggestion[]> {
    const response = await this.client.post<OrderSuggestion[]>("/ordering/suggest", data);
    return response.data;
  }
}

export const api = new ApiClient();
