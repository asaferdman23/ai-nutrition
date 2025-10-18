import { z } from "zod";

// ========================================
// User & Auth
// ========================================

export const UserSchema = z.object({
  id: z.string().uuid(),
  email: z.string().email(),
  password_hash: z.string().optional(), // Only on server
  created_at: z.string().datetime(),
  updated_at: z.string().datetime(),
});

export const RegisterSchema = z.object({
  email: z.string().email(),
  password: z.string().min(8),
});

export const LoginSchema = z.object({
  email: z.string().email(),
  password: z.string(),
});

export const TokenResponseSchema = z.object({
  access_token: z.string(),
  token_type: z.string(),
  user: UserSchema.omit({ password_hash: true }),
});

// ========================================
// Profile & Goals
// ========================================

export const ActivityLevelSchema = z.enum([
  "sedentary",
  "lightly_active",
  "moderately_active",
  "very_active",
  "extra_active",
]);

export const GoalTypeSchema = z.enum(["lose_weight", "maintain", "gain_muscle", "improve_health"]);

export const DietaryRestrictionSchema = z.enum([
  "none",
  "vegetarian",
  "vegan",
  "gluten_free",
  "dairy_free",
  "keto",
  "paleo",
  "halal",
  "kosher",
]);

export const ProfileSchema = z.object({
  id: z.string().uuid(),
  user_id: z.string().uuid(),
  name: z.string().min(1),
  age: z.number().int().min(13).max(120),
  gender: z.enum(["male", "female", "other"]),
  height_cm: z.number().positive(),
  weight_kg: z.number().positive(),
  activity_level: ActivityLevelSchema,
  dietary_restrictions: z.array(DietaryRestrictionSchema),
  allergies: z.array(z.string()),
  cuisine_preferences: z.array(z.string()),
  budget_per_day: z.number().positive().optional(),
  location: z.string().optional(),
  timezone: z.string().optional(),
  created_at: z.string().datetime(),
  updated_at: z.string().datetime(),
});

export const GoalSchema = z.object({
  id: z.string().uuid(),
  user_id: z.string().uuid(),
  goal_type: GoalTypeSchema,
  target_weight_kg: z.number().positive().optional(),
  target_date: z.string().datetime().optional(),
  daily_calorie_target: z.number().positive(),
  macro_protein_g: z.number().nonnegative(),
  macro_carbs_g: z.number().nonnegative(),
  macro_fat_g: z.number().nonnegative(),
  hydration_target_ml: z.number().positive().default(2000),
  meal_count_per_day: z.number().int().min(2).max(6).default(3),
  training_days_per_week: z.number().int().min(0).max(7).default(0),
  created_at: z.string().datetime(),
  updated_at: z.string().datetime(),
});

export const ProfileInputSchema = ProfileSchema.omit({
  id: true,
  user_id: true,
  created_at: true,
  updated_at: true,
});

export const GoalInputSchema = GoalSchema.omit({
  id: true,
  user_id: true,
  created_at: true,
  updated_at: true,
});

// ========================================
// Recipe
// ========================================

export const RecipeSchema = z.object({
  id: z.string().uuid(),
  name: z.string(),
  description: z.string(),
  ingredients: z.array(
    z.object({
      name: z.string(),
      amount: z.string(),
      unit: z.string(),
    })
  ),
  instructions: z.array(z.string()),
  prep_time_minutes: z.number().int().nonnegative(),
  cook_time_minutes: z.number().int().nonnegative(),
  servings: z.number().int().positive(),
  calories_per_serving: z.number().nonnegative(),
  protein_g: z.number().nonnegative(),
  carbs_g: z.number().nonnegative(),
  fat_g: z.number().nonnegative(),
  fiber_g: z.number().nonnegative().optional(),
  tags: z.array(z.string()),
  cuisine: z.string(),
  difficulty: z.enum(["easy", "medium", "hard"]),
  image_url: z.string().url().optional(),
  source_url: z.string().url().optional(),
  created_at: z.string().datetime(),
});

export const RecipeQuerySchema = z.object({
  query: z.string().optional(),
  tag: z.string().optional(),
  cuisine: z.string().optional(),
  max_time: z.number().int().positive().optional(),
  max_calories: z.number().positive().optional(),
  dietary_restrictions: z.array(DietaryRestrictionSchema).optional(),
  limit: z.number().int().positive().default(20),
  offset: z.number().int().nonnegative().default(0),
});

// ========================================
// Meal Plan
// ========================================

export const MealTypeSchema = z.enum(["breakfast", "lunch", "dinner", "snack"]);

export const MealRefSchema = z.object({
  id: z.string().uuid(),
  meal_type: MealTypeSchema,
  recipe_id: z.string().uuid(),
  scheduled_time: z.string(), // HH:MM format
  servings: z.number().positive().default(1),
  completed: z.boolean().default(false),
  completed_at: z.string().datetime().optional(),
});

export const MealPlanSchema = z.object({
  id: z.string().uuid(),
  user_id: z.string().uuid(),
  date: z.string(), // YYYY-MM-DD
  meals: z.array(MealRefSchema),
  total_calories: z.number().nonnegative(),
  total_protein_g: z.number().nonnegative(),
  total_carbs_g: z.number().nonnegative(),
  total_fat_g: z.number().nonnegative(),
  hydration_consumed_ml: z.number().nonnegative().default(0),
  notes: z.string().optional(),
  created_at: z.string().datetime(),
  updated_at: z.string().datetime(),
});

export const GeneratePlanRequestSchema = z.object({
  date_range: z.object({
    start_date: z.string(), // YYYY-MM-DD
    end_date: z.string(), // YYYY-MM-DD
  }),
  constraints: z
    .object({
      excluded_ingredients: z.array(z.string()).optional(),
      preferred_cuisines: z.array(z.string()).optional(),
      max_prep_time: z.number().int().positive().optional(),
    })
    .optional(),
});

export const SwapRecipeRequestSchema = z.object({
  meal_plan_id: z.string().uuid(),
  meal_ref_id: z.string().uuid(),
  target_macros: z
    .object({
      protein_g: z.number().nonnegative(),
      carbs_g: z.number().nonnegative(),
      fat_g: z.number().nonnegative(),
      calories: z.number().nonnegative(),
    })
    .optional(),
});

// ========================================
// Gamification
// ========================================

export const BadgeTypeSchema = z.enum([
  "hydration_hero",
  "protein_pro",
  "streak_master",
  "early_bird",
  "meal_prep_champion",
  "variety_seeker",
]);

export const GamificationSchema = z.object({
  id: z.string().uuid(),
  user_id: z.string().uuid(),
  total_points: z.number().int().nonnegative().default(0),
  streak_days: z.number().int().nonnegative().default(0),
  last_activity_date: z.string().optional(), // YYYY-MM-DD
  counters: z.object({
    on_time_meals: z.number().int().nonnegative().default(0),
    hydration_goals_met: z.number().int().nonnegative().default(0),
    protein_targets_met: z.number().int().nonnegative().default(0),
    recipes_tried: z.number().int().nonnegative().default(0),
    orders_placed: z.number().int().nonnegative().default(0),
  }),
  badges: z.array(BadgeTypeSchema),
  created_at: z.string().datetime(),
  updated_at: z.string().datetime(),
});

export const GameEventSchema = z.object({
  type: z.enum([
    "meal_completed",
    "hydration_goal_met",
    "protein_target_met",
    "recipe_tried",
    "order_placed",
    "plan_generated",
  ]),
  metadata: z.record(z.unknown()).optional(),
});

// ========================================
// Ordering
// ========================================

export const ProviderTypeSchema = z.enum(["wolt", "tenbis", "uber_eats"]);

export const OrderSuggestionSchema = z.object({
  provider: ProviderTypeSchema,
  deeplink_url: z.string().url(),
  restaurant_name: z.string().optional(),
  dish_name: z.string().optional(),
  estimated_macros: z.object({
    calories: z.number().nonnegative(),
    protein_g: z.number().nonnegative(),
    carbs_g: z.number().nonnegative(),
    fat_g: z.number().nonnegative(),
  }),
  price_estimate: z.number().positive().optional(),
  currency: z.string().optional(),
  delivery_time_minutes: z.number().int().positive().optional(),
});

export const OrderSuggestRequestSchema = z.object({
  location: z.string(), // Address or lat,lng
  budget: z.number().positive().optional(),
  macro_targets: z.object({
    calories: z.number().nonnegative(),
    protein_g: z.number().nonnegative(),
    carbs_g: z.number().nonnegative(),
    fat_g: z.number().nonnegative(),
  }),
  cuisine_preferences: z.array(z.string()).optional(),
  meal_type: MealTypeSchema.optional(),
});

// ========================================
// API Response Wrappers
// ========================================

export const ApiErrorSchema = z.object({
  detail: z.string(),
  code: z.string().optional(),
});

export const PaginatedResponseSchema = <T extends z.ZodTypeAny>(itemSchema: T) =>
  z.object({
    items: z.array(itemSchema),
    total: z.number().int().nonnegative(),
    limit: z.number().int().positive(),
    offset: z.number().int().nonnegative(),
  });

// ========================================
// Type Exports
// ========================================

export type User = z.infer<typeof UserSchema>;
export type RegisterInput = z.infer<typeof RegisterSchema>;
export type LoginInput = z.infer<typeof LoginSchema>;
export type TokenResponse = z.infer<typeof TokenResponseSchema>;

export type ActivityLevel = z.infer<typeof ActivityLevelSchema>;
export type GoalType = z.infer<typeof GoalTypeSchema>;
export type DietaryRestriction = z.infer<typeof DietaryRestrictionSchema>;

export type Profile = z.infer<typeof ProfileSchema>;
export type ProfileInput = z.infer<typeof ProfileInputSchema>;
export type Goal = z.infer<typeof GoalSchema>;
export type GoalInput = z.infer<typeof GoalInputSchema>;

export type Recipe = z.infer<typeof RecipeSchema>;
export type RecipeQuery = z.infer<typeof RecipeQuerySchema>;

export type MealType = z.infer<typeof MealTypeSchema>;
export type MealRef = z.infer<typeof MealRefSchema>;
export type MealPlan = z.infer<typeof MealPlanSchema>;
export type GeneratePlanRequest = z.infer<typeof GeneratePlanRequestSchema>;
export type SwapRecipeRequest = z.infer<typeof SwapRecipeRequestSchema>;

export type BadgeType = z.infer<typeof BadgeTypeSchema>;
export type Gamification = z.infer<typeof GamificationSchema>;
export type GameEvent = z.infer<typeof GameEventSchema>;

export type ProviderType = z.infer<typeof ProviderTypeSchema>;
export type OrderSuggestion = z.infer<typeof OrderSuggestionSchema>;
export type OrderSuggestRequest = z.infer<typeof OrderSuggestRequestSchema>;

export type ApiError = z.infer<typeof ApiErrorSchema>;
