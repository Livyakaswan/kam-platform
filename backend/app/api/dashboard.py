"""
Dashboard API Endpoints
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, desc
from typing import Optional
from datetime import datetime, timedelta

from app.db.database import get_db
from app.models.account import Account, Alert, Opportunity
from pydantic import BaseModel

router = APIRouter()

class DashboardStatsResponse(BaseModel):
    total_arr: float
    at_risk_arr: float
    renewal_next_90_days: float
    avg_health_score: float
    total_accounts: int
    at_risk_accounts: int

class AtRiskAccount(BaseModel):
    id: int
    name: str
    health_score: float
    churn_probability: float
    arr: float

@router.get("/stats", response_model=DashboardStatsResponse)
async def get_dashboard_stats(
    owner_id: Optional[int] = Query(None),
    db: AsyncSession = Depends(get_db)
):
    """Get executive dashboard statistics"""
    query = select(Account)
    if owner_id:
        query = query.where(Account.account_owner_id == owner_id)
    
    result = await db.execute(query)
    accounts = result.scalars().all()
    
    if not accounts:
        return DashboardStatsResponse(
            total_arr=0,
            at_risk_arr=0,
            renewal_next_90_days=0,
            avg_health_score=0,
            total_accounts=0,
            at_risk_accounts=0
        )
    
    total_arr = sum(acc.arr for acc in accounts)
    avg_health = sum(acc.health_score for acc in accounts) / len(accounts)
    
    # Calculate at-risk accounts (churn probability > 0.5 or health < 0.4)
    at_risk_accounts = [
        acc for acc in accounts 
        if acc.churn_probability > 0.5 or acc.health_score < 0.4
    ]
    at_risk_arr = sum(acc.arr for acc in at_risk_accounts)
    
    # Calculate renewals in next 90 days
    renewal_date = datetime.now() + timedelta(days=90)
    renewals = [
        acc for acc in accounts
        if acc.contract_end_date and acc.contract_end_date <= renewal_date
    ]
    renewal_arr = sum(acc.arr for acc in renewals)
    
    return DashboardStatsResponse(
        total_arr=round(total_arr, 2),
        at_risk_arr=round(at_risk_arr, 2),
        renewal_next_90_days=round(renewal_arr, 2),
        avg_health_score=round(avg_health, 3),
        total_accounts=len(accounts),
        at_risk_accounts=len(at_risk_accounts)
    )

@router.get("/at-risk", response_model=list[AtRiskAccount])
async def get_at_risk_accounts(
    limit: int = Query(5, ge=1, le=50),
    owner_id: Optional[int] = Query(None),
    db: AsyncSession = Depends(get_db)
):
    """Get top at-risk accounts"""
    query = select(Account).where(
        (Account.churn_probability > 0.3) | (Account.health_score < 0.5)
    )
    
    if owner_id:
        query = query.where(Account.account_owner_id == owner_id)
    
    result = await db.execute(
        query.order_by(desc(Account.churn_probability)).limit(limit)
    )
    accounts = result.scalars().all()
    
    return [
        AtRiskAccount(
            id=acc.id,
            name=acc.name,
            health_score=acc.health_score,
            churn_probability=acc.churn_probability,
            arr=acc.arr
        )
        for acc in accounts
    ]

@router.get("/health-distribution")
async def get_health_distribution(
    owner_id: Optional[int] = Query(None),
    db: AsyncSession = Depends(get_db)
):
    """Get distribution of account health scores"""
    query = select(Account)
    if owner_id:
        query = query.where(Account.account_owner_id == owner_id)
    
    result = await db.execute(query)
    accounts = result.scalars().all()
    
    # Categorize health scores
    distribution = {
        "excellent": 0,  # 0.8-1.0
        "good": 0,       # 0.6-0.8
        "fair": 0,       # 0.4-0.6
        "poor": 0        # 0-0.4
    }
    
    for acc in accounts:
        if acc.health_score >= 0.8:
            distribution["excellent"] += 1
        elif acc.health_score >= 0.6:
            distribution["good"] += 1
        elif acc.health_score >= 0.4:
            distribution["fair"] += 1
        else:
            distribution["poor"] += 1
    
    return distribution

@router.get("/recent-activity")
async def get_recent_activity(
    limit: int = Query(10, ge=1, le=50),
    db: AsyncSession = Depends(get_db)
):
    """Get recent activity across all accounts"""
    from app.models.account import Interaction
    
    result = await db.execute(
        select(Interaction)
        .order_by(desc(Interaction.interaction_date))
        .limit(limit)
    )
    interactions = result.scalars().all()
    
    return [
        {
            "id": i.id,
            "account_id": i.account_id,
            "account_name": i.account.name if i.account else None,
            "channel": i.channel,
            "title": i.title,
            "date": i.interaction_date.isoformat() if i.interaction_date else None,
            "sentiment": i.sentiment_label
        }
        for i in interactions
    ]

