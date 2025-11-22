"""
Database Models for Accounts and Related Entities
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.database import Base

class Account(Base):
    __tablename__ = "accounts"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    tier = Column(String, default="Standard")  # Enterprise, Standard, Growth
    account_owner_id = Column(Integer, ForeignKey("users.id"))
    arr = Column(Float, default=0.0)  # Annual Recurring Revenue
    contract_start_date = Column(DateTime)
    contract_end_date = Column(DateTime)
    industry = Column(String)
    employee_count = Column(Integer)
    location = Column(String)
    
    # Health metrics (updated by ML models)
    health_score = Column(Float, default=0.5)
    churn_probability = Column(Float, default=0.0)
    engagement_score = Column(Float, default=0.5)
    sentiment_score = Column(Float, default=0.0)  # -1 to 1
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    owner = relationship("User", back_populates="accounts")
    interactions = relationship("Interaction", back_populates="account", cascade="all, delete-orphan")
    opportunities = relationship("Opportunity", back_populates="account")
    alerts = relationship("Alert", back_populates="account")
    usage_metrics = relationship("UsageMetric", back_populates="account")

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    hashed_password = Column(String)
    role = Column(String, default="account_manager")  # admin, account_manager, executive
    is_active = Column(Boolean, default=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    accounts = relationship("Account", back_populates="owner")

class Interaction(Base):
    __tablename__ = "interactions"
    
    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
    channel = Column(String, nullable=False)  # email, meeting, support, call
    title = Column(String)
    content = Column(Text)
    participant_ids = Column(JSON)  # List of user IDs
    sentiment_score = Column(Float)  # -1 to 1
    sentiment_label = Column(String)  # positive, neutral, negative
    key_phrases = Column(JSON)  # Extracted key phrases
    
    interaction_date = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    account = relationship("Account", back_populates="interactions")

class Opportunity(Base):
    __tablename__ = "opportunities"
    
    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
    type = Column(String, nullable=False)  # upsell, cross_sell, expansion
    product_module = Column(String)
    predicted_value = Column(Float)
    probability = Column(Float)  # 0 to 1
    cluster_label = Column(String)  # From clustering model
    rationale = Column(Text)
    
    status = Column(String, default="identified")  # identified, contacted, in_negotiation, won, lost
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    account = relationship("Account", back_populates="opportunities")

class Alert(Base):
    __tablename__ = "alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
    severity = Column(String, nullable=False)  # critical, high, medium, low
    alert_type = Column(String, nullable=False)  # churn_risk, sentiment_negative, usage_drop, renewal_upcoming
    title = Column(String, nullable=False)
    description = Column(Text)
    source_model = Column(String)  # churn_model, sentiment_model, etc.
    
    is_resolved = Column(Boolean, default=False)
    resolved_at = Column(DateTime(timezone=True))
    resolved_by_id = Column(Integer, ForeignKey("users.id"))
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    account = relationship("Account", back_populates="alerts")

class UsageMetric(Base):
    __tablename__ = "usage_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
    metric_date = Column(DateTime(timezone=True), nullable=False)
    feature_name = Column(String)
    usage_count = Column(Integer, default=0)
    active_users = Column(Integer, default=0)
    api_calls = Column(Integer, default=0)
    storage_gb = Column(Float, default=0.0)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    account = relationship("Account", back_populates="usage_metrics")

class MLModelRun(Base):
    __tablename__ = "ml_model_runs"
    
    id = Column(Integer, primary_key=True, index=True)
    model_name = Column(String, nullable=False)
    run_type = Column(String)  # prediction, training, evaluation
    status = Column(String)  # success, failed, running
    metrics = Column(JSON)  # Model performance metrics
    error_message = Column(Text)
    
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True))

