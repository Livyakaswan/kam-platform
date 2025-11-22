"""
Opportunities API Endpoints
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from typing import List, Optional

from app.db.database import get_db
from app.models.account import Opportunity, Account
from app.services.ml_service import ml_service
from pydantic import BaseModel

router = APIRouter()

class OpportunityResponse(BaseModel):
    id: int
    account_id: int
    account_name: str
    type: str
    product_module: Optional[str]
    predicted_value: float
    probability: float
    cluster_label: Optional[str]
    rationale: Optional[str]
    status: str
    
    class Config:
        from_attributes = True

@router.get("", response_model=List[OpportunityResponse])
async def get_opportunities(
    account_id: Optional[int] = Query(None),
    type: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    limit: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db)
):
    """Get opportunities with optional filters"""
    query = select(Opportunity)
    
    if account_id:
        query = query.where(Opportunity.account_id == account_id)
    if type:
        query = query.where(Opportunity.type == type)
    if status:
        query = query.where(Opportunity.status == status)
    
    result = await db.execute(
        query.order_by(desc(Opportunity.probability)).limit(limit)
    )
    opportunities = result.scalars().all()
    
    # Load account names
    opps_with_accounts = []
    for opp in opportunities:
        account_result = await db.execute(
            select(Account).where(Account.id == opp.account_id)
        )
        account = account_result.scalar_one_or_none()
        opps_with_accounts.append({
            **opp.__dict__,
            "account_name": account.name if account else "Unknown"
        })
    
    return opps_with_accounts

@router.post("/identify")
async def identify_opportunities(
    account_id: Optional[int] = Query(None),
    db: AsyncSession = Depends(get_db)
):
    """Run opportunity identification model on accounts"""
    query = select(Account)
    if account_id:
        query = query.where(Account.id == account_id)
    
    result = await db.execute(query)
    accounts = result.scalars().all()
    
    # Prepare account data
    accounts_data = []
    for acc in accounts:
        accounts_data.append({
            "id": acc.id,
            "usage_intensity": acc.engagement_score,
            "feature_adoption_rate": acc.health_score,
            "engagement_score": acc.engagement_score,
            "arr": acc.arr,
            "current_modules": []  # Would be fetched from product system
        })
    
    # Run opportunity identification
    opportunities = await ml_service.identify_opportunities(accounts_data)
    
    # Save opportunities to database
    new_opportunities = []
    for opp_data in opportunities:
        existing_result = await db.execute(
            select(Opportunity).where(
                Opportunity.account_id == opp_data["account_id"],
                Opportunity.product_module == opp_data["product_module"],
                Opportunity.status == "identified"
            )
        )
        if not existing_result.scalar_one_or_none():
            new_opp = Opportunity(
                account_id=opp_data["account_id"],
                type=opp_data["type"],
                product_module=opp_data["product_module"],
                predicted_value=opp_data["predicted_value"],
                probability=opp_data["probability"],
                cluster_label=opp_data["cluster_label"],
                rationale=opp_data["rationale"]
            )
            db.add(new_opp)
            new_opportunities.append(new_opp)
    
    await db.commit()
    
    return {"message": f"Identified {len(opportunities)} opportunities", "count": len(opportunities)}

