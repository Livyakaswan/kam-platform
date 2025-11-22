"""
Reports API Endpoints
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from datetime import datetime, timedelta

from app.db.database import get_db
from app.models.account import Account

router = APIRouter()

@router.get("/account-summary")
async def generate_account_summary(
    account_id: int,
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db)
):
    """Generate account summary report"""
    from sqlalchemy import select
    
    result = await db.execute(
        select(Account).where(Account.id == account_id)
    )
    account = result.scalar_one_or_none()
    
    if not account:
        return {"error": "Account not found"}
    
    # Parse dates or use defaults
    if not start_date:
        start_date_obj = datetime.now() - timedelta(days=90)
    else:
        start_date_obj = datetime.fromisoformat(start_date)
    
    if not end_date:
        end_date_obj = datetime.now()
    else:
        end_date_obj = datetime.fromisoformat(end_date)
    
    # Build summary report
    report = {
        "account_id": account.id,
        "account_name": account.name,
        "tier": account.tier,
        "arr": account.arr,
        "health_score": account.health_score,
        "churn_probability": account.churn_probability,
        "engagement_score": account.engagement_score,
        "sentiment_score": account.sentiment_score,
        "period": {
            "start": start_date_obj.isoformat(),
            "end": end_date_obj.isoformat()
        },
        "summary": {
            "health_status": "Excellent" if account.health_score >= 0.8 else "Good" if account.health_score >= 0.6 else "Fair" if account.health_score >= 0.4 else "Poor",
            "risk_level": "Critical" if account.churn_probability > 0.7 else "High" if account.churn_probability > 0.5 else "Medium" if account.churn_probability > 0.3 else "Low",
            "sentiment": "Positive" if account.sentiment_score > 0.3 else "Neutral" if account.sentiment_score > -0.3 else "Negative"
        }
    }
    
    return report

@router.get("/portfolio-summary")
async def generate_portfolio_summary(
    owner_id: Optional[int] = Query(None),
    db: AsyncSession = Depends(get_db)
):
    """Generate portfolio summary report"""
    from sqlalchemy import select
    
    query = select(Account)
    if owner_id:
        query = query.where(Account.account_owner_id == owner_id)
    
    result = await db.execute(query)
    accounts = result.scalars().all()
    
    if not accounts:
        return {"error": "No accounts found"}
    
    total_arr = sum(acc.arr for acc in accounts)
    avg_health = sum(acc.health_score for acc in accounts) / len(accounts)
    
    # Categorize accounts
    excellent = sum(1 for acc in accounts if acc.health_score >= 0.8)
    good = sum(1 for acc in accounts if 0.6 <= acc.health_score < 0.8)
    fair = sum(1 for acc in accounts if 0.4 <= acc.health_score < 0.6)
    poor = sum(1 for acc in accounts if acc.health_score < 0.4)
    
    at_risk = sum(1 for acc in accounts if acc.churn_probability > 0.5 or acc.health_score < 0.4)
    
    report = {
        "total_accounts": len(accounts),
        "total_arr": round(total_arr, 2),
        "average_health_score": round(avg_health, 3),
        "health_distribution": {
            "excellent": excellent,
            "good": good,
            "fair": fair,
            "poor": poor
        },
        "at_risk_accounts": at_risk,
        "at_risk_percentage": round((at_risk / len(accounts)) * 100, 1) if accounts else 0,
        "generated_at": datetime.now().isoformat()
    }
    
    return report

