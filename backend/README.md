# Backend - AI-Powered KAM Platform

FastAPI backend for the AI-Powered Key Account Management Platform.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file:
```bash
cp .env.example .env
```

4. Seed the database:
```bash
python -m app.db.seed_data
```

5. Run the server:
```bash
uvicorn app.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Database

The platform uses SQLite by default for development. To use PostgreSQL:

1. Install PostgreSQL
2. Update `DATABASE_URL` in `.env`:
```
DATABASE_URL=postgresql+asyncpg://user:password@localhost/kam_platform
```

3. Run migrations (when Alembic is configured):
```bash
alembic upgrade head
```

## ML Models

The platform includes simplified implementations of:
- Churn Prediction (Classification)
- Health Score Calculation (Regression)
- Opportunity Identification (Clustering)
- Sentiment Analysis (NLP)
- Revenue Forecasting (Time Series)

For production, these should be replaced with trained models using real data.

