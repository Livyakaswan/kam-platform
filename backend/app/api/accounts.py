"""
Account Management API Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, desc
from typing import List, Optional
from datetime import datetime, timedelta

from app.db.database import get_db
from app.models.account import Account, Interaction, UsageMetric
from app.services.ml_service import ml_service
from pydantic import BaseModel

router = APIRouter()

# Pydantic models for request/response
class AccountResponse(BaseModel):
    id: int
    name: str
    tier: str
    arr: float
    health_score: float
    churn_probability: float
    engagement_score: float
    sentiment_score: float
    contract_end_date: Optional[datetime]
    
    class Config:
        from_attributes = True

class AccountDetailResponse(AccountResponse):
    account_owner_id: Optional[int]
    contract_start_date: Optional[datetime]
    industry: Optional[str]
    location: Optional[str]
    recent_interactions: List[dict] = []
    usage_trend: Optional[dict] = None

class InteractionCreate(BaseModel):
    account_id: int
    channel: str
    title: str
    content: str

@router.get("", response_model=List[AccountResponse])
async def get_accounts(
    owner_id: Optional[int] = Query(None),
    tier: Optional[str] = Query(None),
    min_health: Optional[float] = Query(None),
    db: AsyncSession = Depends(get_db)
):
    """Get all accounts with optional filters"""
    query = select(Account)
    
    if owner_id:
        query = query.where(Account.account_owner_id == owner_id)
    if tier:
        query = query.where(Account.tier == tier)
    if min_health:
        query = query.where(Account.health_score >= min_health)
    
    result = await db.execute(query.order_by(desc(Account.health_score)))
    accounts = result.scalars().all()
    return accounts

@router.get("/{account_id}", response_model=AccountDetailResponse)
async def get_account_detail(
    account_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get detailed account information"""
    result = await db.execute(
        select(Account).where(Account.id == account_id)
    )
    account = result.scalar_one_or_none()
    
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    
    # Get recent interactions
    interactions_result = await db.execute(
        select(Interaction)
        .where(Interaction.account_id == account_id)
        .order_by(desc(Interaction.interaction_date))
        .limit(10)
    )
    interactions = interactions_result.scalars().all()
    
    # Get usage metrics for trend
    usage_result = await db.execute(
        select(UsageMetric)
        .where(UsageMetric.account_id == account_id)
        .order_by(desc(UsageMetric.metric_date))
        .limit(30)
    )
    usage_metrics = usage_result.scalars().all()
    
    # Calculate usage trend
    usage_trend = None
    if usage_metrics:
        recent_usage = sum([m.usage_count for m in usage_metrics[:7]])
        older_usage = sum([m.usage_count for m in usage_metrics[7:14]]) if len(usage_metrics) > 7 else recent_usage
        trend_value = (recent_usage - older_usage) / older_usage if older_usage > 0 else 0
        usage_trend = {"trend": trend_value, "recent_average": recent_usage / 7 if len(usage_metrics) >= 7 else 0}
    
    # Prepare account data for ML predictions
    account_data = {
        "id": account.id,
        "usage_trend": usage_trend["trend"] if usage_trend else 0,
        "sentiment_score": account.sentiment_score,
        "engagement_score": account.engagement_score,
        "health_score": account.health_score,
        "tenure_months": ((datetime.now() - account.contract_start_date).days / 30) if account.contract_start_date else 12,
        "unresolved_tickets": 0,  # Would be fetched from support system
        "revenue_stability": 0.8,  # Would be calculated from historical data
        "usage_intensity": account.engagement_score,
        "ticket_resolution_rate": 0.9,  # Would be from support system
        "contract_status_score": 0.9 if account.contract_end_date and account.contract_end_date > datetime.now() else 0.5
    }
    
    # Update predictions
    churn_pred = await ml_service.predict_churn(account_data)
    health_score = await ml_service.calculate_health_score(account_data)
    
    # Update account with new predictions
    account.churn_probability = churn_pred["churn_probability"]
    account.health_score = health_score["health_score"]
    await db.commit()
    
    return AccountDetailResponse(
        **account.__dict__,
        recent_interactions=[
            {
                "id": i.id,
                "channel": i.channel,
                "title": i.title,
                "date": i.interaction_date.isoformat() if i.interaction_date else None,
                "sentiment": i.sentiment_score
            }
            for i in interactions
        ],
        usage_trend=usage_trend
    )

@router.post("/{account_id}/interactions")
async def create_interaction(
    account_id: int,
    interaction: InteractionCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new interaction and analyze sentiment"""
    # Check account exists
    result = await db.execute(
        select(Account).where(Account.id == account_id)
    )
    account = result.scalar_one_or_none()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    
    # Analyze sentiment
    sentiment_analysis = await ml_service.analyze_sentiment(interaction.content)
    
    # Create interaction
    new_interaction = Interaction(
        account_id=account_id,
        channel=interaction.channel,
        title=interaction.title,
        content=interaction.content,
        sentiment_score=sentiment_analysis["sentiment_score"],
        sentiment_label=sentiment_analysis["sentiment_label"],
        key_phrases=sentiment_analysis["key_phrases"]
    )
    
    db.add(new_interaction)
    await db.flush()
    
    # Update account sentiment (average of recent interactions)
    interactions_result = await db.execute(
        select(Interaction)
        .where(Interaction.account_id == account_id)
        .order_by(desc(Interaction.interaction_date))
        .limit(10)
    )
    recent_interactions = interactions_result.scalars().all()
    
    if recent_interactions:
        avg_sentiment = sum([i.sentiment_score for i in recent_interactions]) / len(recent_interactions)
        account.sentiment_score = avg_sentiment
    
    await db.commit()
    
    return {
        "id": new_interaction.id,
        "sentiment_score": sentiment_analysis["sentiment_score"],
        "sentiment_label": sentiment_analysis["sentiment_label"]
    }

@router.get("/{account_id}/health-explanation")
async def get_health_explanation(
    account_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get explanation of health score and contributing factors"""
    result = await db.execute(
        select(Account).where(Account.id == account_id)
    )
    account = result.scalar_one_or_none()
    
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    
    account_data = {
        "health_score": account.health_score,
        "sentiment_score": account.sentiment_score,
        "engagement_score": account.engagement_score,
        "revenue_stability": 0.8,
        "usage_intensity": account.engagement_score,
        "ticket_resolution_rate": 0.9,
        "contract_status_score": 0.9
    }
    
    health_details = await ml_service.calculate_health_score(account_data)
    churn_details = await ml_service.predict_churn(account_data)
    
    return {
        "health_score": health_details["health_score"],
        "components": health_details["components"],
        "churn_risk": {
            "probability": churn_details["churn_probability"],
            "risk_level": churn_details["risk_level"],
            "contributing_factors": churn_details["contributing_factors"]
        }
    }

