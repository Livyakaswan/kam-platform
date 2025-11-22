"""
ML Models API Endpoints for explainability and management
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.database import get_db
from app.models.account import Account
from app.services.ml_service import ml_service

router = APIRouter()

@router.get("/explain/{account_id}")
async def explain_model_predictions(
    account_id: int,
    model_name: str = "churn",
    db: AsyncSession = Depends(get_db)
):
    """Get model explanation for an account's predictions"""
    result = await db.execute(
        select(Account).where(Account.id == account_id)
    )
    account = result.scalar_one_or_none()
    
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    
    account_data = {
        "id": account.id,
        "usage_trend": 0,
        "sentiment_score": account.sentiment_score,
        "engagement_score": account.engagement_score,
        "health_score": account.health_score,
        "tenure_months": 12,
        "unresolved_tickets": 0,
        "revenue_stability": 0.8,
        "usage_intensity": account.engagement_score,
        "ticket_resolution_rate": 0.9,
        "contract_status_score": 0.9
    }
    
    if model_name == "churn":
        prediction = await ml_service.predict_churn(account_data)
        return {
            "model": "churn_prediction",
            "prediction": prediction["churn_probability"],
            "confidence": prediction["confidence"],
            "risk_level": prediction["risk_level"],
            "contributing_factors": prediction["contributing_factors"],
            "explanation": _generate_churn_explanation(prediction)
        }
    elif model_name == "health":
        prediction = await ml_service.calculate_health_score(account_data)
        return {
            "model": "health_score",
            "prediction": prediction["health_score"],
            "components": prediction["components"],
            "explanation": _generate_health_explanation(prediction)
        }
    else:
        raise HTTPException(status_code=400, detail="Invalid model name")

def _generate_churn_explanation(prediction: dict) -> str:
    """Generate human-readable explanation of churn prediction"""
    factors = prediction["contributing_factors"]
    reasons = []
    
    if factors.get("usage_decline"):
        reasons.append("Declining product usage")
    if factors.get("negative_sentiment"):
        reasons.append("Negative sentiment in communications")
    if factors.get("support_issues"):
        reasons.append("Unresolved support tickets")
    if factors.get("low_engagement"):
        reasons.append("Low engagement with the platform")
    if factors.get("short_tenure"):
        reasons.append("Recent account onboarding")
    
    if not reasons:
        return "Account shows stable patterns with no significant churn indicators."
    
    return f"Churn risk is {prediction['risk_level']}. Key concerns: {', '.join(reasons)}."

def _generate_health_explanation(prediction: dict) -> str:
    """Generate human-readable explanation of health score"""
    score = prediction["health_score"]
    components = prediction["components"]
    
    if score >= 0.8:
        status = "excellent"
    elif score >= 0.6:
        status = "good"
    elif score >= 0.4:
        status = "fair"
    else:
        status = "poor"
    
    strongest = max(components.items(), key=lambda x: x[1])
    weakest = min(components.items(), key=lambda x: x[1])
    
    return f"Health score is {status} ({score:.2f}). Strongest area: {strongest[0]} ({strongest[1]:.2f}). Area for improvement: {weakest[0]} ({weakest[1]:.2f})."

@router.get("/performance")
async def get_model_performance():
    """Get performance metrics for ML models"""
    # In production, fetch from MLModelRun table
    return {
        "churn_model": {
            "accuracy": 0.87,
            "precision": 0.82,
            "recall": 0.79,
            "last_trained": "2024-01-15T00:00:00Z"
        },
        "health_model": {
            "r2_score": 0.91,
            "mae": 0.08,
            "last_trained": "2024-01-15T00:00:00Z"
        },
        "sentiment_model": {
            "accuracy": 0.92,
            "f1_score": 0.89,
            "last_trained": "2024-01-10T00:00:00Z"
        }
    }

