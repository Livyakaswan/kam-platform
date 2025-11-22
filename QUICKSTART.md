# Quick Start Guide

Get the AI-Powered KAM Platform up and running in minutes!

## Prerequisites

- Python 3.9+ installed
- Node.js 18+ installed
- Terminal/Command Prompt access

## Step 1: Backend Setup (5 minutes)

1. Open a terminal and navigate to the backend directory:
```bash
cd kam-platform/backend
```

2. Create and activate a virtual environment:
```bash
# On Mac/Linux:
python -m venv venv
source venv/bin/activate

# On Windows:
python -m venv venv
venv\Scripts\activate
```

3. Install Python dependencies:
```bash
pip install -r requirements.txt
```

4. Seed the database with sample data:
```bash
python -m app.db.seed_data
```

5. Start the backend server:
```bash
uvicorn app.main:app --reload --port 8000
```

✅ Backend is now running at `http://localhost:8000`
📚 API docs available at `http://localhost:8000/docs`

## Step 2: Frontend Setup (3 minutes)

1. Open a **new terminal window** and navigate to the frontend directory:
```bash
cd kam-platform/frontend
```

2. Install Node dependencies:
```bash
npm install
```

3. Start the frontend development server:
```bash
npm run dev
```

✅ Frontend is now running at `http://localhost:3000`

## Step 3: Access the Platform

1. Open your browser and go to: `http://localhost:3000`
2. You should see the Executive Dashboard
3. Explore:
   - **Dashboard**: Portfolio overview with KPIs
   - **Accounts**: List all accounts with health scores
   - **Alerts**: View and manage account alerts
   - **Opportunities**: AI-identified upsell/cross-sell opportunities
   - **Reports**: Portfolio summary and analytics

## Sample Accounts

The seed script creates 15 sample accounts with:
- Realistic health scores and churn probabilities
- Recent interactions with sentiment analysis
- Usage metrics over the past 30 days
- Alerts for at-risk accounts
- Opportunities for expansion

## Troubleshooting

### Backend won't start
- Make sure port 8000 is not in use
- Verify Python 3.9+ is installed: `python --version`
- Check if dependencies installed: `pip list`

### Frontend won't start
- Make sure port 3000 is not in use
- Verify Node.js 18+ is installed: `node --version`
- Check if dependencies installed: `ls node_modules`

### No data showing
- Make sure the seed script ran successfully
- Check backend is running at `http://localhost:8000`
- Verify database file exists: `backend/kam_platform.db`

### CORS errors
- Ensure backend is running before frontend
- Check `.env` file has correct CORS_ORIGINS setting

## Next Steps

1. **Explore the Dashboard**: See portfolio health at a glance
2. **View Account Details**: Click on any account to see detailed health analysis
3. **Check Alerts**: Review at-risk accounts that need attention
4. **Discover Opportunities**: Run opportunity analysis to find expansion potential
5. **Generate Reports**: Create portfolio summaries for stakeholders

## Development

### Backend API Testing
- Swagger UI: `http://localhost:8000/docs`
- Test endpoints directly in the browser
- Try different queries and filters

### Frontend Development
- Hot reload is enabled
- Changes will automatically refresh
- Check browser console for errors

## Production Deployment

For production deployment:
1. Set up PostgreSQL database
2. Update `.env` with production settings
3. Configure authentication (SSO/OAuth)
4. Deploy trained ML models
5. Set up CI/CD pipeline
6. Configure monitoring and logging

---

**Need help?** Check the main README.md for detailed documentation.

