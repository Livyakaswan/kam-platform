# AI-Powered Key Account Management (KAM) Platform

A full-scale, production-ready AI-powered Key Account Management platform designed to improve client retention, forecast growth opportunities, automate reporting, and strengthen relationship management for B2B organizations.

## Project Overview

This platform implements the comprehensive KAM solution described in the research report, featuring:

- **Real-time Account Dashboards** with unified views of engagement, KPIs, and predictive scores
- **Churn Prediction Models** to identify at-risk accounts early
- **Customer Health Index** for composite account health scoring
- **Opportunity Identification** using clustering to discover upsell/cross-sell opportunities
- **Sentiment Analysis** powered by NLP to monitor client communication
- **Revenue Forecasting** for renewal predictions and revenue projections
- **Automated Reporting** with weekly and monthly updates
- **Alert System** for proactive intervention

## Architecture

### Backend (FastAPI + Python)

- **Framework**: FastAPI with async/await support
- **Database**: SQLAlchemy with async support (SQLite for dev, PostgreSQL for production)
- **ML Models**: Custom implementations with scikit-learn, XGBoost, and NLP transformers
- **API**: RESTful API with OpenAPI documentation

### Frontend (React + TypeScript)

- **Framework**: React 18 with TypeScript
- **Styling**: Tailwind CSS
- **Charts**: Recharts for data visualization
- **Routing**: React Router v6
- **Build Tool**: Vite

### ML Models

1. **Churn Prediction Model** - Classification model predicting account churn risk
2. **Health Score Model** - Regression model calculating composite health scores
3. **Opportunity Clustering** - Unsupervised learning for segment identification
4. **Sentiment Analysis** - NLP-based sentiment scoring from communication logs
5. **Revenue Forecasting** - Time-series prediction for renewals and revenue

## Features

### Core Functionality

- ✅ Account management with detailed profiles
- ✅ Real-time health scoring and churn prediction
- ✅ Sentiment analysis from interactions
- ✅ Opportunity identification and recommendations
- ✅ Alert system with severity levels
- ✅ Portfolio-level analytics and reporting
- ✅ Model explainability and transparency
- ✅ Responsive design for desktop and mobile

### AI/ML Capabilities

- ✅ Predictive churn detection
- ✅ Composite health scoring
- ✅ Behavioral clustering for opportunity identification
- ✅ NLP-based sentiment analysis
- ✅ Revenue and renewal forecasting
- ✅ Feature importance and model explanations

## Getting Started

> **📖 For the simplest steps, see [SIMPLE_START.md](SIMPLE_START.md)**

### Quick Start (Already Set Up)

If you've already run the setup, simply start both servers:

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

Then open **http://localhost:3000** in your browser.

### Prerequisites

- Python 3.9+
- Node.js 18+
- npm or yarn

### Initial Setup (First Time Only)

1. **Backend Setup:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m app.db.seed_data
```

2. **Frontend Setup:**
```bash
cd frontend
npm install
```

### Running the Application

**Backend:** `http://localhost:8000`  
**Frontend:** `http://localhost:3000`  
**API Docs:** `http://localhost:8000/docs`

## Project Structure

```
kam-platform/
├── backend/
│   ├── app/
│   │   ├── api/              # API endpoints
│   │   │   ├── accounts.py
│   │   │   ├── alerts.py
│   │   │   ├── dashboard.py
│   │   │   ├── opportunities.py
│   │   │   ├── reports.py
│   │   │   ├── ml_models.py
│   │   │   └── auth.py
│   │   ├── db/               # Database configuration
│   │   │   ├── database.py
│   │   │   └── seed_data.py
│   │   ├── models/           # Database models
│   │   │   └── account.py
│   │   ├── services/         # Business logic
│   │   │   └── ml_service.py
│   │   └── main.py          # FastAPI app
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   │   ├── Layout.tsx
│   │   │   ├── HealthScore.tsx
│   │   │   ├── KPICard.tsx
│   │   │   ├── RiskTile.tsx
│   │   │   └── Gauge.tsx
│   │   ├── pages/           # Page components
│   │   │   ├── Dashboard.tsx
│   │   │   ├── AccountDetail.tsx
│   │   │   ├── AccountsList.tsx
│   │   │   ├── Alerts.tsx
│   │   │   ├── Opportunities.tsx
│   │   │   └── Reports.tsx
│   │   ├── services/        # API client
│   │   │   └── api.ts
│   │   ├── types/           # TypeScript types
│   │   │   └── index.ts
│   │   └── App.tsx
│   └── package.json
│
└── README.md
```

## API Endpoints

### Authentication
- `POST /api/auth/token` - Login and get JWT token
- `GET /api/auth/me` - Get current user

### Accounts
- `GET /api/accounts` - List all accounts
- `GET /api/accounts/{id}` - Get account details
- `GET /api/accounts/{id}/health-explanation` - Get health score explanation
- `POST /api/accounts/{id}/interactions` - Create interaction

### Dashboard
- `GET /api/dashboard/stats` - Get dashboard statistics
- `GET /api/dashboard/at-risk` - Get at-risk accounts
- `GET /api/dashboard/health-distribution` - Get health distribution
- `GET /api/dashboard/recent-activity` - Get recent activity

### Alerts
- `GET /api/alerts` - List alerts
- `POST /api/alerts/{id}/resolve` - Resolve alert

### Opportunities
- `GET /api/opportunities` - List opportunities
- `POST /api/opportunities/identify` - Run opportunity identification

### Reports
- `GET /api/reports/portfolio-summary` - Get portfolio summary
- `GET /api/reports/account-summary` - Get account summary

### ML Models
- `GET /api/ml/explain/{account_id}` - Get model explanations
- `GET /api/ml/performance` - Get model performance metrics

## Sample Data

The platform includes a seed script that generates:
- 15 sample accounts across different tiers
- 5-15 interactions per account
- 30 days of usage metrics per account
- Alerts for at-risk accounts
- Opportunities for high-value accounts

Run the seed script:
```bash
cd backend
python -m app.db.seed_data
```

## Model Explanations

The platform includes model explainability features:
- **Feature importance** for churn predictions
- **Component breakdown** for health scores
- **Contributing factors** highlighting risk indicators
- **Confidence intervals** for all predictions

## Development

### Running Tests

Backend tests:
```bash
cd backend
pytest
```

Frontend linting:
```bash
cd frontend
npm run lint
```

### Building for Production

Backend:
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Frontend:
```bash
cd frontend
npm run build
npm run preview
```

## Technology Stack

### Backend
- FastAPI - Modern Python web framework
- SQLAlchemy - ORM with async support
- Pydantic - Data validation
- scikit-learn - Machine learning algorithms
- XGBoost - Gradient boosting
- Transformers - NLP models (BERT/RoBERTa)
- Prophet - Time series forecasting

### Frontend
- React 18 - UI library
- TypeScript - Type safety
- Tailwind CSS - Utility-first CSS
- Recharts - Charting library
- React Router - Client-side routing
- Vite - Build tool
- Axios - HTTP client

## Limitations & Future Improvements

### Current Limitations
1. Simplified ML models (production would require trained models with real data)
2. Basic sentiment analysis (can be enhanced with fine-tuned BERT models)
3. SQLite for development (should use PostgreSQL in production)
4. Mock authentication (should integrate with SSO/OAuth in production)

### Future Enhancements
1. Real-time WebSocket updates for alerts
2. Advanced ML model training pipeline
3. Integration with CRM systems (Salesforce, HubSpot)
4. Automated email campaigns
5. Advanced analytics and custom report builder
6. Mobile app (React Native)
7. Multi-tenant support
8. Advanced permission system

## Contributing

This is a demonstration project. For production use:
1. Add comprehensive error handling
2. Implement proper authentication/authorization
3. Add unit and integration tests
4. Set up CI/CD pipeline
5. Configure production database
6. Deploy trained ML models
7. Add monitoring and logging
8. Implement caching strategies

## License

This project is provided as-is for educational and demonstration purposes.

## References

- Gartner. (2024). AI in B2B sales and marketing. Gartner Research.
- McKinsey & Company. (2023). The state of AI in 2023.
- BCG. (2024). AI-driven customer engagement in B2B.
- Kumar, V., & Reinartz, W. (2018). Customer Relationship Management. Springer.

---

**Built with ❤️ using FastAPI, React, and modern AI/ML technologies**

