# 🚀 START HERE - Run Your KAM Platform in 3 Steps

## ✅ Everything is already set up! Just follow these 3 simple steps:

---

## Step 1: Start Backend (Terminal 1)

Copy and paste this into your terminal:

```bash
cd /Users/mac/kam-platform/backend && source venv/bin/activate && uvicorn app.main:app --reload --port 8000
```

**Wait for:** `INFO: Uvicorn running on http://127.0.0.1:8000`

**Leave this terminal running!** 🟢

---

## Step 2: Start Frontend (Terminal 2)

Open a **new terminal window** and paste this:

```bash
cd /Users/mac/kam-platform/frontend && npm install && npm run dev
```

**Wait for:** `Local: http://localhost:3000/`

**Leave this terminal running!** 🟢

---

## Step 3: Open Browser

Go to: **http://localhost:3000**

**Done!** 🎉 You should see your dashboard!

---

## 📍 Where to Go

- **Dashboard:** http://localhost:3000
- **API Docs:** http://localhost:8000/docs
- **Backend API:** http://localhost:8000

---

## ⏹️ To Stop

Press `Ctrl + C` in both terminal windows.

---

## ❌ Having Issues?

### Backend not working?
```bash
cd /Users/mac/kam-platform/backend
source venv/bin/activate
pip install -r requirements.txt
```

### Frontend not working?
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

**That's it! For more details, see `SIMPLE_START.md` or `LOCAL_DEVELOPMENT.md`**

