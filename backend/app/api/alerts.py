"""
Alerts API Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from typing import List, Optional
from datetime import datetime

from app.db.database import get_db
from app.models.account import Alert, Account
from pydantic import BaseModel

router = APIRouter()

class AlertResponse(BaseModel):
    id: int
    account_id: int
    account_name: str
    severity: str
    alert_type: str
    title: str
    description: Optional[str]
    source_model: Optional[str]
    is_resolved: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

@router.get("", response_model=List[AlertResponse])
async def get_alerts(
    account_id: Optional[int] = Query(None),
    severity: Optional[str] = Query(None),
    is_resolved: Optional[bool] = Query(None),
    limit: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db)
):
    """Get alerts with optional filters"""
    query = select(Alert)
    
    if account_id:
        query = query.where(Alert.account_id == account_id)
    if severity:
        query = query.where(Alert.severity == severity)
    if is_resolved is not None:
        query = query.where(Alert.is_resolved == is_resolved)
    
    result = await db.execute(
        query.order_by(desc(Alert.created_at)).limit(limit)
    )
    alerts = result.scalars().all()
    
    # Load account names
    alerts_with_accounts = []
    for alert in alerts:
        account_result = await db.execute(
            select(Account).where(Account.id == alert.account_id)
        )
        account = account_result.scalar_one_or_none()
        alerts_with_accounts.append({
            **alert.__dict__,
            "account_name": account.name if account else "Unknown"
        })
    
    return alerts_with_accounts

@router.post("/{alert_id}/resolve")
async def resolve_alert(
    alert_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Mark an alert as resolved"""
    result = await db.execute(
        select(Alert).where(Alert.id == alert_id)
    )
    alert = result.scalar_one_or_none()
    
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    
    alert.is_resolved = True
    alert.resolved_at = datetime.now()
    await db.commit()
    
    return {"message": "Alert resolved", "alert_id": alert_id}

