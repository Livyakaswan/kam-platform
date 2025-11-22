"""
Sample Data Seeding Script
"""
import asyncio
from datetime import datetime, timedelta
import random
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import AsyncSessionLocal, engine, Base
from app.models.account import Account, User, Interaction, UsageMetric, Alert, Opportunity
from app.services.ml_service import ml_service

# Sample data
ACCOUNT_NAMES = [
    "Acme Corporation", "TechStart Inc", "Global Industries", "Digital Solutions LLC",
    "Enterprise Systems", "Innovation Labs", "NextGen Technologies", "Cloud Ventures",
    "Data Dynamics", "Smart Solutions Inc", "Future Corp", "Advanced Systems",
    "Strategic Partners", "Visionary Enterprises", "Premier Technologies"
]

TIERS = ["Enterprise", "Standard", "Growth"]
INDUSTRIES = ["Technology", "Finance", "Healthcare", "Retail", "Manufacturing", "Services"]
LOCATIONS = ["San Francisco, CA", "New York, NY", "Austin, TX", "Seattle, WA", "Boston, MA"]

async def seed_database():
    """Seed the database with sample data"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    async with AsyncSessionLocal() as session:
        # Create admin user
        admin_user = User(
            email="admin@kamplatform.com",
            name="Admin User",
            hashed_password="$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW",  # secret
            role="admin",
            is_active=True
        )
        session.add(admin_user)
        await session.flush()
        
        # Create account manager
        manager = User(
            email="manager@kamplatform.com",
            name="Account Manager",
            hashed_password="$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW",  # secret
            role="account_manager",
            is_active=True
        )
        session.add(manager)
        await session.flush()
        
        # Create accounts
        accounts = []
        for i, name in enumerate(ACCOUNT_NAMES):
            contract_start = datetime.now() - timedelta(days=random.randint(90, 730))
            contract_end = contract_start + timedelta(days=365)
            
            # Generate initial metrics
            base_health = random.uniform(0.3, 0.95)
            base_sentiment = random.uniform(-0.5, 0.8)
            base_engagement = random.uniform(0.3, 0.9)
            
            account = Account(
                name=name,
                tier=random.choice(TIERS),
                account_owner_id=manager.id,
                arr=random.uniform(50000, 500000),
                contract_start_date=contract_start,
                contract_end_date=contract_end,
                industry=random.choice(INDUSTRIES),
                employee_count=random.randint(50, 5000),
                location=random.choice(LOCATIONS),
                health_score=base_health,
                churn_probability=random.uniform(0.0, 0.6),
                engagement_score=base_engagement,
                sentiment_score=base_sentiment
            )
            session.add(account)
            accounts.append(account)
        
        await session.flush()
        
        # Create interactions for each account
        interaction_types = ["email", "meeting", "support", "call"]
        sentiment_samples = [
            ("Great progress on the project!", "positive"),
            ("We need to discuss some concerns", "negative"),
            ("Scheduled follow-up meeting", "neutral"),
            ("Thank you for your support", "positive"),
            ("Having issues with the platform", "negative"),
        ]
        
        for account in accounts:
            # Create 5-15 interactions per account
            num_interactions = random.randint(5, 15)
            for _ in range(num_interactions):
                days_ago = random.randint(0, 90)
                interaction_date = datetime.now() - timedelta(days=days_ago)
                
                content_text, sentiment_label = random.choice(sentiment_samples)
                sentiment_score = random.uniform(-0.5, 0.8) if sentiment_label == "positive" else random.uniform(-0.8, 0.3)
                
                interaction = Interaction(
                    account_id=account.id,
                    channel=random.choice(interaction_types),
                    title=f"Interaction with {account.name}",
                    content=content_text,
                    interaction_date=interaction_date,
                    sentiment_score=sentiment_score,
                    sentiment_label=sentiment_label,
                    key_phrases=["project", "platform", "support"]
                )
                session.add(interaction)
            
            # Create usage metrics (last 30 days)
            for day in range(30):
                metric_date = datetime.now() - timedelta(days=day)
                metric = UsageMetric(
                    account_id=account.id,
                    metric_date=metric_date,
                    feature_name=random.choice(["Dashboard", "API", "Analytics", "Reports", "Integrations"]),
                    usage_count=random.randint(10, 1000),
                    active_users=random.randint(5, 200),
                    api_calls=random.randint(100, 10000),
                    storage_gb=random.uniform(1.0, 500.0)
                )
                session.add(metric)
        
        await session.flush()
        
        # Create alerts for at-risk accounts
        at_risk_accounts = [acc for acc in accounts if acc.churn_probability > 0.4 or acc.health_score < 0.5]
        alert_types = ["churn_risk", "sentiment_negative", "usage_drop", "renewal_upcoming"]
        severities = ["critical", "high", "medium", "low"]
        
        for account in at_risk_accounts[:5]:  # Limit to 5 alerts
            alert = Alert(
                account_id=account.id,
                severity=random.choice(severities),
                alert_type=random.choice(alert_types),
                title=f"Alert for {account.name}",
                description=f"Risk indicator detected: {random.choice(alert_types)}",
                source_model=random.choice(["churn_model", "sentiment_model", "health_model"]),
                is_resolved=random.choice([True, False])
            )
            session.add(alert)
        
        await session.flush()
        
        # Create opportunities
        high_value_accounts = sorted(accounts, key=lambda x: x.arr, reverse=True)[:5]
        for account in high_value_accounts:
            opportunity = Opportunity(
                account_id=account.id,
                type=random.choice(["upsell", "cross_sell", "expansion"]),
                product_module=random.choice(["Analytics Pro", "API Access", "Advanced Security", "Custom Integrations"]),
                predicted_value=account.arr * random.uniform(0.1, 0.4),
                probability=random.uniform(0.5, 0.9),
                cluster_label=random.choice(["high_expansion_potential", "growth_segment", "feature_trialers"]),
                rationale=f"High engagement and usage suggest readiness for additional modules",
                status="identified"
            )
            session.add(opportunity)
        
        await session.commit()
        print(f"✅ Seeded database with {len(accounts)} accounts, users, interactions, and metrics")

if __name__ == "__main__":
    asyncio.run(seed_database())

