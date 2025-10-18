# Quick Start Guide

Get the AI Nutrition Assistant MVP running in 10 minutes.

## Prerequisites

✅ Node.js 18+ and pnpm 8+
✅ Python 3.11+
✅ PostgreSQL 14+
✅ Expo Go app (iOS/Android) or simulator

## 5-Step Setup

### 1. Install Dependencies

```bash
cd ai-nutrition
pnpm install
```

### 2. Setup Database

```bash
# Create database
createdb ai_nutrition_db

# Or with psql:
psql -U postgres -c "CREATE DATABASE ai_nutrition_db;"
```

### 3. Setup Backend

```bash
cd apps/server

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cat > .env << EOF
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ai_nutrition_db
SECRET_KEY=$(python -c 'import secrets; print(secrets.token_urlsafe(32))')
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080
API_V1_PREFIX=/api/v1
DEBUG=true
DEMO_MODE=false
ALLOWED_ORIGINS=http://localhost:8081,exp://
EOF

# Run migrations
alembic upgrade head

# Seed database
python scripts/seed.py
```

### 4. Setup Mobile App

```bash
cd apps/mobile

# Create .env file
echo "API_URL=http://localhost:8000/api/v1" > .env

# For physical device, use your IP instead:
# echo "API_URL=http://192.168.1.100:8000/api/v1" > .env
```

### 5. Start Development

**Terminal 1 - Backend:**
```bash
cd apps/server
source venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Mobile:**
```bash
cd apps/mobile
pnpm dev
```

Scan the QR code with Expo Go app!

## Test It Out

### Login with Demo User
- Email: `demo@example.com`
- Password: `demo1234`

### Or Create New Account
1. Click "Need an account? Register"
2. Enter email and password (min 8 chars)
3. Complete onboarding wizard
4. View your generated meal plan!

## Common Issues

### ❌ "Database connection failed"
- Ensure PostgreSQL is running: `pg_isready`
- Check DATABASE_URL in `apps/server/.env`

### ❌ "Mobile can't connect to API"
- For physical devices, use your computer's IP not localhost
- Find IP: `ifconfig | grep inet` (Mac/Linux) or `ipconfig` (Windows)
- Update `API_URL` in `apps/mobile/.env`
- Restart Expo server

### ❌ "Module not found"
- Run `pnpm install` in root directory
- Backend: activate venv and `pip install -r requirements.txt`

### ❌ "Migration error"
- Reset: `alembic downgrade base && alembic upgrade head`
- Check PostgreSQL user has CREATE privileges

## What's Next?

🎯 **Explore Features:**
- View today's plan with macro rings
- Track hydration (tap +250ml / +500ml)
- Complete meals (click "Cook")
- Check progress and badges

📖 **Read Documentation:**
- Full README: `README.md`
- Project structure: `PROJECT_STRUCTURE.md`
- API docs: http://localhost:8000/docs

🔨 **Customize:**
- Edit meal planner logic: `apps/server/app/services/planner.py`
- Modify UI components: `apps/mobile/src/components/`
- Add new recipes: Update `apps/server/scripts/seed.py`

🚀 **Deploy:**
- Backend: Use Docker + cloud provider (AWS/GCP/Azure)
- Mobile: Build with EAS: `eas build --platform all`

## Need Help?

- Check full README for detailed documentation
- Review `DISCLAIMER.md` for important legal info
- Open GitHub issue for bugs/features

---

**Happy Coding! 🎉**
