# Local Development Guide

Complete guide for running and testing the AI-Powered KAM Platform locally.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Initial Setup](#initial-setup)
3. [Running the Application](#running-the-application)
4. [Testing the Application](#testing-the-application)
5. [Database Management](#database-management)
6. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before you begin, ensure you have the following installed:

### Required Software
- **Python 3.9+** - Check with `python3 --version` or `python --version`
- **Node.js 18+** - Check with `node --version`
- **npm** - Usually comes with Node.js, check with `npm --version`

### Installation Links
- Python: https://www.python.org/downloads/
- Node.js: https://nodejs.org/

---

## Initial Setup

### Option 1: Automated Setup (Recommended)

Run the automated setup script:

```bash
cd /Users/mac/kam-platform
chmod +x setup.sh
./setup.sh
```

This script will:
- Check for Python and Node.js
- Create a virtual environment for the backend
- Install all Python dependencies
- Install all Node.js dependencies
- Create `.env` file (if `.env.example` exists)
- Seed the database with sample data

### Option 2: Manual Setup

#### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd /Users/mac/kam-platform/backend
   ```

2. **Create and activate virtual environment:**
   ```bash
   # On macOS/Linux:
   python3 -m venv venv
   source venv/bin/activate
   
   # On Windows:
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create environment file (if needed):**
   ```bash
   # Create .env file with basic configuration
   cat > .env << EOF
   DATABASE_URL=sqlite+aiosqlite:///./kam_platform.db
   CORS_ORIGINS=http://localhost:3000
   SECRET_KEY=your-secret-key-here
   EOF
   ```

5. **Seed the database:**
   ```bash
   python -m app.db.seed_data
   ```

#### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd /Users/mac/kam-platform/frontend
   ```

2. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

---

## Running the Application

You need **two terminal windows** to run both backend and frontend simultaneously.

### Terminal 1: Backend Server

```bash
cd /Users/mac/kam-platform/backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn app.main:app --reload --port 8000
```

**Expected Output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**Backend URLs:**
- API: `http://localhost:8000`
- API Documentation (Swagger): `http://localhost:8000/docs`
- ReDoc Documentation: `http://localhost:8000/redoc`
- Health Check: `http://localhost:8000/health`

### Terminal 2: Frontend Server

```bash
cd /Users/mac/kam-platform/frontend
npm run dev
```

**Expected Output:**
```
  VITE v5.0.8  ready in XXX ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```

**Frontend URL:**
- Application: `http://localhost:3000`

### Verify Everything Works

1. **Check backend health:**
   ```bash
   curl http://localhost:8000/health
   # Should return: {"status":"healthy"}
   ```

2. **Check backend API:**
   ```bash
   curl http://localhost:8000/
   # Should return API information
   ```

3. **Open browser:**
   - Navigate to `http://localhost:3000`
   - You should see the Executive Dashboard
   - The frontend will proxy API requests to `http://localhost:8000`

---

## Testing the Application

### Backend Testing

#### Using pytest (Recommended)

The backend uses `pytest` for testing. Tests are located in the `backend/tests/` directory.

**Run all tests:**
```bash
cd /Users/mac/kam-platform/backend
source venv/bin/activate
pytest
```

**Run tests with verbose output:**
```bash
pytest -v
```

**Run specific test file:**
```bash
pytest tests/test_accounts.py
```

**Run specific test:**
```bash
pytest tests/test_accounts.py::test_get_account
```

**Run tests with coverage:**
```bash
# First install coverage
pip install pytest-cov

# Run with coverage report
pytest --cov=app --cov-report=html
```

#### Manual API Testing

1. **Using Swagger UI (Recommended):**
   - Start the backend server
   - Open `http://localhost:8000/docs`
   - Use the interactive API documentation to test endpoints
   - Click "Try it out" on any endpoint
   - Execute requests directly from the browser

2. **Using curl:**

   **Health Check:**
   ```bash
   curl http://localhost:8000/health
   ```

   **Get Dashboard Stats:**
   ```bash
   curl http://localhost:8000/api/dashboard/stats
   ```

   **Get All Accounts:**
   ```bash
   curl http://localhost:8000/api/accounts
   ```

   **Get Account by ID:**
   ```bash
   curl http://localhost:8000/api/accounts/1
   ```

   **With Authentication (if required):**
   ```bash
   # First login to get token
   curl -X POST "http://localhost:8000/api/auth/token" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=admin&password=admin"

   # Use token in subsequent requests
   curl http://localhost:8000/api/accounts \
     -H "Authorization: Bearer YOUR_TOKEN_HERE"
   ```

3. **Using httpie (Alternative to curl):**
   ```bash
   # Install httpie: pip install httpie

   http GET http://localhost:8000/api/dashboard/stats
   http GET http://localhost:8000/api/accounts
   ```

#### Integration Testing

Test the full API flow:

```bash
# 1. Check health
curl http://localhost:8000/health

# 2. Get dashboard stats
curl http://localhost:8000/api/dashboard/stats

# 3. Get accounts list
curl http://localhost:8000/api/accounts

# 4. Get specific account
curl http://localhost:8000/api/accounts/1

# 5. Get alerts
curl http://localhost:8000/api/alerts

# 6. Get opportunities
curl http://localhost:8000/api/opportunities

# 7. Get ML model performance
curl http://localhost:8000/api/ml/performance
```

### Frontend Testing

#### Linting

**Run ESLint:**
```bash
cd /Users/mac/kam-platform/frontend
npm run lint
```

**Fix auto-fixable issues:**
```bash
npm run lint -- --fix
```

#### Manual Testing

1. **Start both servers** (backend and frontend)

2. **Open browser developer tools:**
   - Chrome/Edge: Press `F12` or `Cmd+Option+I` (Mac) / `Ctrl+Shift+I` (Windows)
   - Firefox: Press `F12` or `Cmd+Option+I` (Mac) / `Ctrl+Shift+I` (Windows)
   - Safari: Press `Cmd+Option+I`

3. **Check Console:**
   - Open the Console tab
   - Look for any JavaScript errors
   - Check Network tab for API call failures

4. **Test Key Features:**
   - Navigate to Dashboard - should show portfolio overview
   - Click on Accounts - should list all accounts
   - Click on an account - should show detailed view
   - Check Alerts page - should show account alerts
   - Check Opportunities page - should show opportunities
   - Check Reports page - should show portfolio reports

5. **Test API Integration:**
   - Open Network tab in dev tools
   - Navigate through the app
   - Verify API calls are made to `http://localhost:8000/api/*`
   - Check responses are successful (status 200)

#### Browser Testing

Test in multiple browsers:
- Chrome/Chromium
- Firefox
- Safari (macOS)
- Edge (Windows)

---

## Database Management

### Database Location

By default, the database is SQLite located at:
```
/Users/mac/kam-platform/backend/kam_platform.db
```

### Resetting the Database

**Delete and reseed:**
```bash
cd /Users/mac/kam-platform/backend
rm kam_platform.db  # Delete existing database
source venv/bin/activate
python -m app.db.seed_data  # Create new database with sample data
```

### Viewing Database Contents

**Using SQLite CLI:**
```bash
cd /Users/mac/kam-platform/backend
sqlite3 kam_platform.db

# In SQLite prompt:
.tables  # List all tables
.schema accounts  # View table schema
SELECT * FROM accounts LIMIT 5;  # View sample data
.quit  # Exit
```

**Using a GUI tool:**
- DB Browser for SQLite: https://sqlitebrowser.org/
- TablePlus: https://tableplus.com/
- DBeaver: https://dbeaver.io/

### Database Schema

The application uses the following main tables:
- `accounts` - Account information
- `users` - User authentication
- `interactions` - Account interactions
- `usage_metrics` - Account usage data
- `alerts` - Account alerts
- `opportunities` - Identified opportunities

---

## Troubleshooting

### Backend Issues

#### Port 8000 Already in Use

**Error:** `Address already in use`

**Solution:**
```bash
# Find process using port 8000
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Kill the process or use a different port:
uvicorn app.main:app --reload --port 8001
```

#### Module Not Found Errors

**Error:** `ModuleNotFoundError: No module named 'app'`

**Solution:**
```bash
cd /Users/mac/kam-platform/backend
source venv/bin/activate
pip install -r requirements.txt
```

#### Database Errors

**Error:** `Database locked` or `Table doesn't exist`

**Solution:**
```bash
cd /Users/mac/kam-platform/backend
rm kam_platform.db  # Delete database
source venv/bin/activate
python -m app.db.seed_data  # Recreate database
```

#### Import Errors

**Error:** `ImportError: cannot import name 'X' from 'Y'`

**Solution:**
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`
- Check Python version: `python --version` (should be 3.9+)

### Frontend Issues

#### Port 3000 Already in Use

**Error:** `Port 3000 is in use`

**Solution:**
```bash
# Find and kill process on port 3000
lsof -ti:3000 | xargs kill -9  # macOS/Linux
netstat -ano | findstr :3000  # Windows (then kill PID)

# Or use different port:
VITE_PORT=3001 npm run dev
```

#### Module Not Found / Dependency Errors

**Error:** `Cannot find module 'X'`

**Solution:**
```bash
cd /Users/mac/kam-platform/frontend
rm -rf node_modules package-lock.json
npm install
```

#### CORS Errors

**Error:** `Access-Control-Allow-Origin` or CORS policy errors

**Solution:**
1. Ensure backend is running on `http://localhost:8000`
2. Check `.env` file in backend has: `CORS_ORIGINS=http://localhost:3000`
3. Restart backend server

#### API Connection Errors

**Error:** `Network Error` or `Failed to fetch`

**Solution:**
1. Verify backend is running: `curl http://localhost:8000/health`
2. Check frontend `vite.config.ts` proxy configuration
3. Ensure API base URL is correct in `frontend/src/services/api.ts`

### General Issues

#### Virtual Environment Not Activating

**macOS/Linux:**
```bash
cd /Users/mac/kam-platform/backend
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
cd C:\Users\mac\kam-platform\backend
python -m venv venv
venv\Scripts\activate
```

#### Permission Denied Errors

**macOS/Linux:**
```bash
chmod +x setup.sh
```

#### Python/Node Version Issues

**Check versions:**
```bash
python3 --version  # Should be 3.9+
node --version     # Should be 18+
npm --version
```

**Update if needed:**
- Python: Use `pyenv` or download from python.org
- Node.js: Use `nvm` or download from nodejs.org

---

## Development Workflow

### Making Changes

1. **Backend Changes:**
   - Edit files in `backend/app/`
   - Backend server with `--reload` flag auto-reloads on save
   - Check terminal for errors
   - Test via Swagger UI or curl

2. **Frontend Changes:**
   - Edit files in `frontend/src/`
   - Vite auto-reloads browser on save
   - Check browser console for errors

### Code Quality

**Backend:**
- Follow PEP 8 style guide
- Use type hints where possible
- Write docstrings for functions and classes

**Frontend:**
- Follow ESLint rules
- Use TypeScript types
- Keep components small and focused

### Git Workflow

```bash
# Before committing
cd /Users/mac/kam-platform/backend
source venv/bin/activate
pytest  # Run tests

cd /Users/mac/kam-platform/frontend
npm run lint  # Check linting

# Commit changes
git add .
git commit -m "Your commit message"
```

---

## Next Steps

After successfully running the application locally:

1. **Explore the API:**
   - Visit `http://localhost:8000/docs` for interactive API documentation
   - Try different endpoints and parameters

2. **Explore the Frontend:**
   - Navigate through all pages
   - Test different features
   - Check account details and health scores

3. **Review the Code:**
   - Understand the architecture
   - Read through API endpoints
   - Explore React components

4. **Create Tests:**
   - Add unit tests for backend functions
   - Add integration tests for API endpoints
   - Add component tests for React components

5. **Enhance Features:**
   - Add new API endpoints
   - Create new frontend components
   - Improve ML models

---

## Additional Resources

- **Backend API Docs:** http://localhost:8000/docs (when running)
- **FastAPI Documentation:** https://fastapi.tiangolo.com/
- **React Documentation:** https://react.dev/
- **TypeScript Documentation:** https://www.typescriptlang.org/
- **Tailwind CSS:** https://tailwindcss.com/

---

**Happy Coding! 🚀**

