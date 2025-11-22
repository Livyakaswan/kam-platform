# Simple Steps to Run Your KAM Platform

## Step 1: Start the Backend Server

Open a terminal and run:

```bash
cd /Users/mac/kam-platform/backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000
```

Wait until you see: `INFO: Uvicorn running on http://127.0.0.1:8000`

**✅ Backend is running!** Leave this terminal open.

---

## Step 2: Start the Frontend Server

Open a **NEW** terminal window and run:

```bash
cd /Users/mac/kam-platform/frontend
npm install
npm run dev
```

Wait until you see: `Local: http://localhost:3000/`

**✅ Frontend is running!** Leave this terminal open.

---

## Step 3: Open in Browser

Open your browser and go to:

**http://localhost:3000**

You should see the dashboard! 🎉

---

## That's It!

You now have:
- Backend API running on `http://localhost:8000`
- Frontend app running on `http://localhost:3000`
- API documentation at `http://localhost:8000/docs`

---

## Quick Tips

**To stop the servers:**
- Press `Ctrl + C` in each terminal window

**If something doesn't work:**
- Make sure both servers are running
- Check the terminal for error messages
- Try refreshing your browser

---

## Troubleshooting

### Backend won't start?
```bash
cd /Users/mac/kam-platform/backend
source venv/bin/activate
pip install -r requirements.txt
python -m app.db.seed_data
```

### Frontend won't start?
```bash
cd /Users/mac/kam-platform/frontend
npm install
```

### Database missing?
```bash
cd /Users/mac/kam-platform/backend
source venv/bin/activate
python -m app.db.seed_data
```

---

**Need help?** Check `LOCAL_DEVELOPMENT.md` for detailed information.

