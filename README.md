# AI Nutrition & Health Assistant - Production MVP

A comprehensive cross-platform React Native (Expo) mobile app with FastAPI backend for personalized nutrition planning, meal tracking, gamification, and food ordering integration.

## 🏗️ Architecture

### Monorepo Structure
```
ai-nutrition/
├── apps/
│   ├── mobile/          # React Native (Expo) mobile app
│   │   ├── src/
│   │   │   ├── components/    # Reusable UI components
│   │   │   ├── screens/       # App screens
│   │   │   ├── stores/        # Zustand state management
│   │   │   └── lib/           # API client, utilities
│   │   ├── App.tsx            # Main app entry
│   │   └── package.json
│   └── server/          # FastAPI backend
│       ├── app/
│       │   ├── routers/       # API endpoints
│       │   ├── services/      # Business logic
│       │   ├── models.py      # SQLAlchemy models
│       │   └── main.py        # FastAPI app
│       ├── alembic/           # Database migrations
│       ├── scripts/           # Seed & utility scripts
│       └── requirements.txt
└── packages/
    └── shared/          # Shared TypeScript/Pydantic schemas
        └── src/
            ├── schemas.ts          # Zod schemas
            └── pydantic_schemas.py # Pydantic schemas
```

## 🚀 Features

### MVP Features
✅ **Onboarding Interview** - Multi-step wizard for profile and goals
✅ **Daily Plan Screen** - Meal cards, macro rings, hydration tracker
✅ **Recipe Database** - 10+ demo recipes with search/filters
✅ **Smart Swap** - Replace meals while maintaining macros (±10%)
✅ **Gamification** - Points, streaks, badges (6 types)
✅ **Order Integration** - Deep links to Wolt/TenBis
✅ **Offline-Ready** - SQLite caching (TODO: implement storage layer)
✅ **Notifications** - Local reminders (TODO: implement scheduler)

### Tech Stack
- **Mobile**: React Native (Expo 50), TypeScript, React Navigation, Zustand, React Query, NativeWind
- **Backend**: FastAPI, Python 3.11, PostgreSQL, SQLAlchemy, Alembic
- **Shared**: Zod & Pydantic schemas for type safety
- **AI Layer**: Deterministic meal planner + RAG-like recipe search (LLM-ready interface)
- **Ordering**: Deep-link provider + partner API stubs

## 📋 Prerequisites

- **Node.js** >= 18.0.0
- **pnpm** >= 8.0.0
- **Python** >= 3.11
- **PostgreSQL** >= 14
- **Expo CLI** (optional, for native builds)

## 🔧 Setup Instructions

### 1. Clone and Install Dependencies

```bash
cd ai-nutrition
pnpm install
```

### 2. Database Setup

```bash
# Create PostgreSQL database
createdb ai_nutrition_db

# Or use psql:
psql -U postgres
CREATE DATABASE ai_nutrition_db;
CREATE USER nutrition_user WITH PASSWORD 'nutrition_pass';
GRANT ALL PRIVILEGES ON DATABASE ai_nutrition_db TO nutrition_user;
\q
```

### 3. Backend Setup

```bash
cd apps/server

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Edit .env with your database URL and secret key
nano .env

# Run migrations
alembic upgrade head

# Seed database with demo data
python scripts/seed.py
```

**Demo Users** (created by seed script):
- `demo@example.com` / `demo1234`
- `vegan@example.com` / `vegan1234`
- `athlete@example.com` / `athlete1234`

### 4. Mobile App Setup

```bash
cd apps/mobile

# Copy environment file
cp .env.example .env

# Edit .env with your API URL
nano .env

# Install Expo CLI globally (optional)
npm install -g expo-cli
```

### 5. Start Development

**Terminal 1 - Backend:**
```bash
cd apps/server
source venv/bin/activate
pnpm dev
# Server runs on http://localhost:8000
# API docs at http://localhost:8000/docs
```

**Terminal 2 - Mobile:**
```bash
cd apps/mobile
pnpm dev
# Scan QR code with Expo Go app (iOS/Android)
# Or press 'i' for iOS simulator, 'a' for Android emulator
```

## 📱 Mobile App Usage

### First Time Setup
1. **Register/Login** - Create account or use demo credentials
2. **Onboarding** - Complete 2-step profile & goals wizard
3. **Plan Generation** - 3-day meal plan generated automatically
4. **Daily Use** - Track meals, hydration, earn points

### Key Screens
- **Plan** - Today's meals with macro rings and hydration
- **Recipes** - Browse/search recipe database
- **Progress** - View points, streaks, badges
- **Settings** - Edit profile, preferences, logout

## 🔌 API Endpoints

### Authentication
```
POST   /api/v1/auth/register
POST   /api/v1/auth/login
GET    /api/v1/auth/me
```

### Profile & Goals
```
GET    /api/v1/profile
POST   /api/v1/profile
PUT    /api/v1/profile
GET    /api/v1/goals
POST   /api/v1/goals
PUT    /api/v1/goals
```

### Meal Plans
```
POST   /api/v1/plan/generate
GET    /api/v1/plan/:date
PUT    /api/v1/plan/:id/hydration
PUT    /api/v1/plan/:id/meals/:meal_id/complete
```

### Recipes
```
GET    /api/v1/recipes?query=&tag=&cuisine=&max_time=
GET    /api/v1/recipes/:id
POST   /api/v1/recipes/swap
```

### Gamification
```
POST   /api/v1/game/event
GET    /api/v1/game/summary
```

### Ordering
```
POST   /api/v1/ordering/suggest
```

## 🎮 Gamification System

### Point System
- **Meal Completed**: 10 points
- **Hydration Goal Met**: 5 points
- **Protein Target Met**: 15 points
- **Recipe Tried**: 8 points
- **Order Placed**: 5 points
- **Plan Generated**: 20 points
- **Streak Bonus**: +50% for 7+ day streaks

### Badges
- 💧 **Hydration Hero** - 30+ hydration goals met
- 💪 **Protein Pro** - 50+ protein targets met
- 🔥 **Streak Master** - 14+ day streak
- 🌅 **Early Bird** - 20+ on-time meals
- 👨‍🍳 **Meal Prep Champion** - 100+ meals completed
- 🌈 **Variety Seeker** - 30+ recipes tried

## 🤖 AI & ML Integration Points

### Current Implementation
- **Deterministic Planner**: Rule-based meal plan generation
- **RAG-like Search**: Cosine similarity for recipe matching
- **Macro Matching**: ±10% tolerance for recipe swaps

### Future LLM Integration
See `apps/server/app/services/planner.py` for `LLMPlannerInterface`:
```python
class LLMPlannerInterface:
    """
    TODO: Integrate with OpenAI, Claude, or custom LLM
    - Format user profile & goals as prompt
    - Use structured output (JSON mode)
    - Validate with pydantic schemas
    """
    def generate_plan_with_llm(...)
```

For semantic recipe search, implement embeddings in `apps/server/app/services/recipe_search.py`.

## 🛒 Ordering Integration

### Deep Link Provider (Active)
Generates URL schemes for Wolt and TenBis:
- Opens app with pre-filled search
- Estimates macros based on targets
- Returns 2-3 suggestions per request

### Partner API Stubs (TODO)
- `WoltPartnerProvider` - See TODOs in `apps/server/app/services/ordering.py`
- `TenBisPartnerProvider` - Requires official API access

**Implementation steps**:
1. Obtain partner API credentials
2. Implement menu fetching
3. Match dishes to macro targets
4. Return precise nutritional data

## 🗄️ Database Migrations

```bash
# Create new migration
cd apps/server
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

## 🧪 Testing

### Backend Tests
```bash
cd apps/server
pytest
```

### Mobile Tests
```bash
cd apps/mobile
pnpm test
```

**TODO**: Implement test suites (see `tests/` directories)

## 📦 Production Deployment

### Backend (FastAPI)
```bash
# Build container
docker build -t ai-nutrition-api .

# Deploy to cloud (AWS/GCP/Azure)
# Use managed PostgreSQL
# Set environment variables
# Enable HTTPS
```

### Mobile (React Native)
```bash
cd apps/mobile

# iOS
eas build --platform ios

# Android
eas build --platform android

# Submit to stores
eas submit
```

## 🔐 Security & Privacy

### Authentication
- JWT tokens with configurable expiration
- Secure storage on mobile (Expo SecureStore)
- Password hashing with bcrypt

### Data Protection
- No sensitive data in logs
- SQL injection protection (SQLAlchemy ORM)
- CORS configured for mobile origins
- Environment variables for secrets

**See `DISCLAIMER.md` for full privacy policy**

## 📚 Additional Documentation

- **API Docs**: http://localhost:8000/docs (when server running)
- **Shared Schemas**: `packages/shared/src/schemas.ts`
- **Database Models**: `apps/server/app/models.py`

## 🛠️ Development Scripts

```bash
# Root level
pnpm dev              # Start all apps in parallel
pnpm build            # Build all packages
pnpm test             # Run all tests
pnpm lint             # Lint all code
pnpm format           # Format with Prettier
pnpm type-check       # TypeScript & MyPy checks

# Backend only
pnpm dev:server       # Start FastAPI server
pnpm db:migrate       # Run migrations
pnpm db:seed          # Seed database

# Mobile only
pnpm dev:mobile       # Start Expo dev server
```

## 🐛 Troubleshooting

### Database Connection Errors
- Check PostgreSQL is running: `pg_isready`
- Verify DATABASE_URL in `.env`
- Ensure database exists: `psql -l`

### Mobile Can't Connect to API
- Update `API_URL` in `apps/mobile/.env`
- For physical devices, use your computer's IP: `http://192.168.1.100:8000/api/v1`
- Check firewall allows port 8000

### Migration Errors
- Reset: `alembic downgrade base && alembic upgrade head`
- Check for circular dependencies in models
- Verify PostgreSQL user permissions

## 📝 TODOs & Future Enhancements

### High Priority
- [ ] Implement SQLite offline storage layer
- [ ] Add notification scheduler with meal reminders
- [ ] Complete recipe swap modal UI
- [ ] Implement order suggestion modal
- [ ] Add comprehensive test coverage

### Medium Priority
- [ ] LLM integration for smart planning
- [ ] pgvector for semantic recipe search
- [ ] Wolt/TenBis partner API integration
- [ ] Social features (share recipes, challenges)
- [ ] Barcode scanner for food logging

### Low Priority
- [ ] Web dashboard (React)
- [ ] Apple Health / Google Fit sync
- [ ] Meal prep mode
- [ ] Shopping list generation
- [ ] Multiple language support

## 👥 Contributing

This is a production MVP. For contributions:
1. Fork the repository
2. Create a feature branch
3. Follow TypeScript/Python style guides
4. Add tests for new features
5. Submit pull request

## 📄 License

Proprietary - All rights reserved

## 📧 Support

For issues and questions:
- Open an issue on GitHub
- Email: support@ainutrition.example

---

**Built with ❤️ using React Native, FastAPI, and modern best practices**
