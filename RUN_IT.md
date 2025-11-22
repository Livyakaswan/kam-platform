# Quick Start - Running Your KAM Platform

## ✅ Setup Complete!

Your platform is ready to run. Here's how:

## 🚀 Quick Start

### Option 1: Use the Start Scripts (Recommended)

**Terminal 1 - Backend:**
```bash
./start-backend.sh
```

**Terminal 2 - Frontend:**
```bash
./start-frontend.sh
```

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm install  # First time only
npm run dev
```

## 📍 Access URLs

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs

## ✅ What's Already Done

1. ✅ Backend virtual environment created
2. ✅ Dependencies installed
3. ✅ `.env` file configured
4. ✅ Database seeded with 15 sample accounts
5. ✅ Models properly exported

## 🧪 Testing

### Test Backend API

```bash
# Health check
curl http://localhost:8000/health

# Get dashboard stats
curl http://localhost:8000/api/dashboard/stats

# Get all accounts
curl http://localhost:8000/api/accounts
```

### Test via Swagger UI

1. Start backend server
2. Open http://localhost:8000/docs
3. Try endpoints directly in the browser

## 📊 Sample Data

The database contains:
- 15 sample accounts
- 2 users (admin and manager)
- 5-15 interactions per account
- 30 days of usage metrics per account
- 5 alerts
- 5 opportunities

## 🔧 Troubleshooting

### Backend won't start?
- Check if port 8000 is in use: `lsof -i :8000`
- Make sure virtual environment is activated
- Verify database exists: `ls backend/kam_platform.db`

### Frontend won't start?
- Check if port 3000 is in use: `lsof -i :3000`
- Make sure Node.js is installed: `node --version`
- Run `npm install` in frontend directory

### Database issues?
```bash
cd backend
rm kam_platform.db
source venv/bin/activate
python -m app.db.seed_data
```

## 📚 Documentation

- Full guide: `LOCAL_DEVELOPMENT.md`
- Quick start: `QUICKSTART.md`
- Project overview: `README.md`

## 🎉 Ready to Go!

Start both servers and open http://localhost:3000 in your browser!

