# Complete Project Structure

## Directory Tree

```
ai-nutrition/
├── package.json                          # Root workspace config
├── pnpm-workspace.yaml                   # pnpm workspace definition
├── tsconfig.json                         # Base TypeScript config
├── .prettierrc                           # Prettier config
├── .gitignore                            # Git ignore rules
├── README.md                             # Main documentation
├── DISCLAIMER.md                         # Legal & privacy
├── PROJECT_STRUCTURE.md                  # This file
│
├── packages/
│   └── shared/                           # Shared types & schemas
│       ├── package.json
│       ├── tsconfig.json
│       └── src/
│           ├── index.ts                  # Main export
│           ├── schemas.ts                # Zod schemas (TypeScript)
│           └── pydantic_schemas.py       # Pydantic schemas (Python)
│
├── apps/
│   ├── server/                           # FastAPI backend
│   │   ├── package.json
│   │   ├── requirements.txt              # Python dependencies
│   │   ├── pyproject.toml                # Ruff, MyPy config
│   │   ├── alembic.ini                   # Alembic config
│   │   ├── .env.example                  # Environment template
│   │   │
│   │   ├── app/
│   │   │   ├── __init__.py
│   │   │   ├── main.py                   # FastAPI app entry
│   │   │   ├── config.py                 # Settings (pydantic-settings)
│   │   │   ├── database.py               # DB connection & session
│   │   │   ├── models.py                 # SQLAlchemy ORM models
│   │   │   ├── auth.py                   # JWT & password hashing
│   │   │   │
│   │   │   ├── routers/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── auth.py               # /auth/register, /auth/login, /auth/me
│   │   │   │   ├── profile.py            # GET/POST/PUT /profile
│   │   │   │   ├── goals.py              # GET/POST/PUT /goals
│   │   │   │   ├── recipes.py            # GET /recipes, /recipes/:id, POST /recipes/swap
│   │   │   │   ├── plan.py               # POST /plan/generate, GET /plan/:date
│   │   │   │   ├── gamification.py       # POST /game/event, GET /game/summary
│   │   │   │   └── ordering.py           # POST /ordering/suggest
│   │   │   │
│   │   │   └── services/
│   │   │       ├── __init__.py
│   │   │       ├── planner.py            # MealPlannerService (deterministic + LLM interface)
│   │   │       ├── recipe_search.py      # RecipeSearchService (RAG-like cosine similarity)
│   │   │       └── ordering.py           # DeepLinkProvider, WoltPartnerProvider, TenBisPartnerProvider
│   │   │
│   │   ├── alembic/
│   │   │   ├── env.py                    # Alembic environment
│   │   │   ├── script.py.mako            # Migration template
│   │   │   └── versions/
│   │   │       └── 001_initial_migration.py  # Initial schema
│   │   │
│   │   ├── scripts/
│   │   │   └── seed.py                   # Database seed script (10 recipes, 3 users)
│   │   │
│   │   └── tests/
│   │       └── (TODO: implement PyTest tests)
│   │
│   └── mobile/                           # React Native (Expo) app
│       ├── package.json
│       ├── tsconfig.json
│       ├── app.json                      # Expo config
│       ├── tailwind.config.js            # NativeWind config
│       ├── .env.example                  # Environment template
│       ├── App.tsx                       # Main app entry with navigation
│       │
│       ├── assets/                       # Images, icons (TODO: add assets)
│       │
│       ├── src/
│       │   ├── lib/
│       │   │   └── api.ts                # API client (Axios + SecureStore)
│       │   │
│       │   ├── stores/                   # Zustand state management
│       │   │   ├── userStore.ts          # Auth state (login, register, logout)
│       │   │   ├── profileStore.ts       # Profile & goals state
│       │   │   ├── planStore.ts          # Meal plans state
│       │   │   └── gameStore.ts          # Gamification state
│       │   │
│       │   ├── components/               # Reusable UI components
│       │   │   ├── MacroRings.tsx        # Circular progress rings for macros
│       │   │   ├── HydrationTracker.tsx  # Water glass visualization
│       │   │   ├── MealCard.tsx          # Meal display with actions
│       │   │   └── BadgeRow.tsx          # Horizontal badge scroller
│       │   │
│       │   ├── screens/                  # App screens
│       │   │   ├── LoginScreen.tsx       # Login/Register
│       │   │   ├── OnboardingScreen.tsx  # Multi-step wizard
│       │   │   ├── PlanScreen.tsx        # Daily plan (main screen)
│       │   │   ├── RecipesScreen.tsx     # Recipe browser (stub)
│       │   │   ├── ProgressScreen.tsx    # Gamification stats
│       │   │   └── SettingsScreen.tsx    # Settings & logout
│       │   │
│       │   └── (TODO: implement SQLite storage, notifications)
│       │
│       └── tests/
│           └── (TODO: implement Jest tests)
│
└── (TODO: optional additions)
    ├── .github/workflows/                # CI/CD pipelines
    ├── docker-compose.yml                # Local development stack
    └── Dockerfile                        # Production container
```

## Key Files Breakdown

### Backend API (`apps/server/`)

#### Core Files
- **`main.py`**: FastAPI app initialization, CORS, router registration
- **`config.py`**: Environment variables using pydantic-settings
- **`database.py`**: SQLAlchemy engine, session factory, Base
- **`models.py`**: ORM models (User, Profile, Goal, Recipe, MealPlan, Gamification)
- **`auth.py`**: JWT token creation/validation, password hashing, get_current_user dependency

#### Routers (API Endpoints)
Each router handles a specific domain:
- **`auth.py`**: User registration, login, token generation
- **`profile.py`**: CRUD operations for user profiles
- **`goals.py`**: CRUD operations for nutrition goals
- **`recipes.py`**: Recipe search with filters, smart swap endpoint
- **`plan.py`**: Meal plan generation, retrieval, hydration/meal completion updates
- **`gamification.py`**: Process game events, calculate badges, return summary
- **`ordering.py`**: Generate food ordering suggestions

#### Services (Business Logic)
- **`planner.py`**:
  - `MealPlannerService`: Deterministic meal plan generation
  - `LLMPlannerInterface`: Stub for LLM integration (TODO)

- **`recipe_search.py`**:
  - `RecipeSearchService`: RAG-like similarity matching using cosine distance
  - `search_by_embedding()`: Placeholder for semantic search (TODO)

- **`ordering.py`**:
  - `DeepLinkProvider`: Generates deep links for Wolt/TenBis
  - `WoltPartnerProvider`: Stub for official API (TODO)
  - `TenBisPartnerProvider`: Stub for official API (TODO)

#### Database
- **Migrations**: Alembic manages schema changes
- **Seed Script**: Creates 10 recipes and 3 demo users
- **Models**: PostgreSQL with JSON/ARRAY columns for flexible data

### Mobile App (`apps/mobile/`)

#### App Structure
- **`App.tsx`**: Main entry point with NavigationContainer and conditional routing
- **Navigation Flow**: Login → Onboarding → Tab Navigator (Plan/Recipes/Progress/Settings)

#### State Management (Zustand)
Each store handles a slice of global state:
- **`userStore`**: Auth state (user, token, login/logout methods)
- **`profileStore`**: Profile & goal state, onboarding check
- **`planStore`**: Meal plans cache (Map by date), CRUD methods
- **`gameStore`**: Gamification state, event processing

#### Components
- **`MacroRings`**: SVG circular progress indicators for protein/carbs/fat/calories
- **`HydrationTracker`**: Water glass fill visualization + increment buttons
- **`MealCard`**: Displays meal with recipe info, completion status, action buttons
- **`BadgeRow`**: Horizontal scroll of earned badges with emoji icons

#### Screens
- **`LoginScreen`**: Email/password auth with toggle between login/register
- **`OnboardingScreen`**: 2-step wizard (profile → goals) with validation
- **`PlanScreen`**: Main daily view with MacroRings, HydrationTracker, meal list
- **`RecipesScreen`**: Recipe browser (stub - TODO: implement search UI)
- **`ProgressScreen`**: Displays points, streaks, counters, badges
- **`SettingsScreen`**: Profile/goal editing, preferences, logout

#### API Client
- **`api.ts`**: Axios client with JWT interceptor, typed methods for all endpoints
- Uses Expo SecureStore for token persistence
- Auto-refreshes on 401 errors

### Shared Package (`packages/shared/`)

#### Schema Files
- **`schemas.ts`**: Zod schemas for TypeScript (mobile)
- **`pydantic_schemas.py`**: Pydantic models for Python (server)

#### Key Schemas
- User, Profile, Goal, Recipe, MealPlan, MealRef, Gamification
- Request/response wrappers: `GeneratePlanRequest`, `SwapRecipeRequest`, `OrderSuggestRequest`
- Enums: `ActivityLevel`, `GoalType`, `DietaryRestriction`, `MealType`, `BadgeType`, `ProviderType`

**Important**: Keep Zod and Pydantic schemas in sync manually!

## Data Flow Examples

### 1. User Registration
```
Mobile (LoginScreen)
  → userStore.register(email, pass)
  → api.register(email, pass)
  → POST /api/v1/auth/register
  → FastAPI auth.register()
  → Create User + Gamification records
  → Return TokenResponse
  → Store token in SecureStore
  → Update userStore state
  → Navigate to Onboarding
```

### 2. Meal Plan Generation
```
Mobile (OnboardingScreen)
  → planStore.generatePlans(startDate, endDate)
  → api.generatePlan({ date_range, constraints })
  → POST /api/v1/plan/generate
  → FastAPI plan.generate_plan()
  → MealPlannerService.generate_plan()
    → Load user goal & profile
    → Filter recipes by restrictions
    → Distribute macros across meals
    → Select best-matching recipes
  → Save MealPlan records to DB
  → Return List[MealPlan]
  → Update planStore.plans Map
  → Navigate to PlanScreen
```

### 3. Meal Completion & Gamification
```
Mobile (PlanScreen)
  → User clicks "Cook" on MealCard
  → planStore.completeMeal(planId, mealId)
  → api.completeMeal(planId, mealId)
  → PUT /api/v1/plan/:planId/meals/:mealId/complete
  → Update meal.completed = true in DB
  → gameStore.processEvent({ type: "meal_completed" })
  → api.processGameEvent({ type: "meal_completed" })
  → POST /api/v1/game/event
  → FastAPI gamification.process_game_event()
    → Update streak_days
    → Increment counters.on_time_meals
    → Award 10 points
    → Calculate badges
  → Return updated Gamification
  → Update gameStore state
  → Update planStore state (meal marked complete)
```

### 4. Food Ordering
```
Mobile (PlanScreen)
  → User clicks "Order" on MealCard
  → Open OrderModal (TODO: implement UI)
  → api.getOrderSuggestions({ location, budget, macro_targets })
  → POST /api/v1/ordering/suggest
  → FastAPI ordering.get_order_suggestions()
  → DeepLinkProvider.get_suggestions()
    → Build search query from macros/preferences
    → Generate Wolt deep link
    → Generate TenBis deep link
    → Estimate macros (±10% of targets)
  → Return List[OrderSuggestion]
  → Display 2-3 options in modal
  → User selects option
  → Linking.openURL(deeplink_url)
  → Opens Wolt/TenBis app
```

## Environment Variables

### Backend (`.env`)
```bash
DATABASE_URL=postgresql://nutrition_user:nutrition_pass@localhost:5432/ai_nutrition_db
SECRET_KEY=your-secret-key-min-32-chars
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080
API_V1_PREFIX=/api/v1
DEBUG=true
DEMO_MODE=false
ALLOWED_ORIGINS=http://localhost:8081,exp://192.168.1.100:8081
OPENAI_API_KEY=          # Optional for LLM
WOLT_PARTNER_API_KEY=    # Optional for partner API
TENBIS_API_KEY=          # Optional for partner API
```

### Mobile (`.env`)
```bash
API_URL=http://localhost:8000/api/v1
DEMO_MODE=false
```

**For physical devices**, replace `localhost` with your computer's local IP:
```bash
API_URL=http://192.168.1.100:8000/api/v1
```

## Database Schema

### Tables
1. **users**: id, email, password_hash, created_at, updated_at
2. **profiles**: id, user_id, name, age, gender, height_cm, weight_kg, activity_level, dietary_restrictions[], allergies[], cuisine_preferences[], budget_per_day, location, timezone
3. **goals**: id, user_id, goal_type, target_weight_kg, target_date, daily_calorie_target, macro_protein_g, macro_carbs_g, macro_fat_g, hydration_target_ml, meal_count_per_day, training_days_per_week
4. **recipes**: id, name, description, ingredients (JSON), instructions[], prep_time_minutes, cook_time_minutes, servings, calories_per_serving, protein_g, carbs_g, fat_g, fiber_g, tags[], cuisine, difficulty, image_url, source_url
5. **meal_plans**: id, user_id, date, meals (JSON), total_calories, total_protein_g, total_carbs_g, total_fat_g, hydration_consumed_ml, notes
6. **gamification**: id, user_id, total_points, streak_days, last_activity_date, counters (JSON), badges[]

### Relationships
- User 1:1 Profile
- User 1:1 Goal
- User 1:N MealPlans
- User 1:1 Gamification

## API Authentication

### Flow
1. User registers/logs in → receives JWT token
2. Token stored in Expo SecureStore (mobile) or httpOnly cookie (web)
3. All subsequent requests include `Authorization: Bearer <token>` header
4. FastAPI validates token using `get_current_user` dependency
5. Token expires after 7 days (configurable)

### Endpoints
- **Public**: `/auth/register`, `/auth/login`
- **Protected**: All other endpoints require valid JWT

## Testing Strategy (TODO)

### Backend Tests (PyTest)
```
tests/
├── test_auth.py           # Registration, login, token validation
├── test_profile.py        # Profile CRUD
├── test_goals.py          # Goals CRUD
├── test_recipes.py        # Recipe search, swap
├── test_plan.py           # Plan generation, updates
├── test_gamification.py   # Event processing, badge calculation
├── test_ordering.py       # Deep link generation
└── test_services.py       # Business logic unit tests
```

### Mobile Tests (Jest + React Native Testing Library)
```
tests/
├── stores/
│   ├── userStore.test.ts
│   ├── profileStore.test.ts
│   ├── planStore.test.ts
│   └── gameStore.test.ts
├── components/
│   ├── MacroRings.test.tsx
│   ├── HydrationTracker.test.tsx
│   ├── MealCard.test.tsx
│   └── BadgeRow.test.tsx
└── screens/
    ├── LoginScreen.test.tsx
    ├── OnboardingScreen.test.tsx
    └── PlanScreen.test.tsx
```

## Deployment Checklist

### Backend
- [ ] Set strong SECRET_KEY (32+ chars)
- [ ] Use managed PostgreSQL (AWS RDS, GCP Cloud SQL)
- [ ] Set DEBUG=false
- [ ] Configure CORS for production domains
- [ ] Enable HTTPS (SSL/TLS)
- [ ] Set up logging & monitoring
- [ ] Run migrations on production DB
- [ ] Set up backup strategy
- [ ] Configure rate limiting
- [ ] Review security headers

### Mobile
- [ ] Update API_URL to production
- [ ] Build production bundles (EAS Build)
- [ ] Configure app signing (iOS/Android)
- [ ] Set up analytics (optional)
- [ ] Test on physical devices
- [ ] Prepare store listings
- [ ] Submit to App Store / Play Store
- [ ] Set up crash reporting

## Future Enhancements

### High Priority
1. **SQLite Offline Storage**: Cache last 7 days of plans + recipes
2. **Notifications**: Schedule meal reminders using Expo Notifications
3. **Order Modal UI**: Rich suggestion display with photos
4. **Recipe Swap Modal**: Interactive swap with filters
5. **Test Coverage**: Achieve >80% code coverage

### Medium Priority
1. **LLM Integration**: Replace deterministic planner with GPT-4/Claude
2. **Semantic Search**: Use embeddings for recipe discovery
3. **Partner APIs**: Wolt/TenBis official integration
4. **Social Features**: Share recipes, compete on leaderboards
5. **Barcode Scanner**: Log packaged foods

### Low Priority
1. **Web Dashboard**: React web app (share code with mobile)
2. **Health Sync**: Apple Health / Google Fit integration
3. **Meal Prep Mode**: Batch cooking suggestions
4. **Shopping Lists**: Auto-generate from plans
5. **i18n**: Multi-language support

---

**This document provides a comprehensive overview of the entire codebase. Refer to individual files for implementation details.**
