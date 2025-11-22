"""
ML Model Service - Orchestrates all ML models
"""
import numpy as np
import pandas as pd
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import joblib
import os
from pathlib import Path

# Initialize model storage
MODEL_DIR = Path(__file__).parent.parent.parent / "models"
MODEL_DIR.mkdir(exist_ok=True)

class MLService:
    """Service for managing and running ML models"""
    
    def __init__(self):
        self.models = {}
        self.load_models()
    
    def load_models(self):
        """Load or initialize ML models"""
        # In production, load trained models from disk
        # For now, we'll use placeholder implementations
        pass
    
    async def predict_churn(self, account_data: Dict) -> Dict:
        """
        Predict churn probability for an account
        
        Features:
        - usage_frequency (decline indicator)
        - support_tickets_unresolved
        - meeting_participation_rate
        - sentiment_score
        - contract_tenure_months
        - renewal_history
        """
        # Simplified churn prediction logic
        usage_trend = account_data.get("usage_trend", 0)  # -1 to 1
        sentiment = account_data.get("sentiment_score", 0)
        unresolved_tickets = account_data.get("unresolved_tickets", 0)
        engagement = account_data.get("engagement_score", 0.5)
        tenure_months = account_data.get("tenure_months", 12)
        
        # Risk factors (higher values = higher churn risk)
        risk_score = 0.0
        
        # Negative usage trend increases risk
        if usage_trend < -0.2:
            risk_score += 0.3
        
        # Negative sentiment increases risk
        if sentiment < -0.3:
            risk_score += 0.25
        
        # High unresolved tickets
        if unresolved_tickets > 3:
            risk_score += 0.2
        
        # Low engagement
        if engagement < 0.3:
            risk_score += 0.15
        
        # Recent accounts (less than 6 months) are riskier
        if tenure_months < 6:
            risk_score += 0.1
        
        churn_prob = min(risk_score, 0.95)
        
        return {
            "churn_probability": round(churn_prob, 3),
            "confidence": 0.85,
            "contributing_factors": {
                "usage_decline": usage_trend < -0.2,
                "negative_sentiment": sentiment < -0.3,
                "support_issues": unresolved_tickets > 3,
                "low_engagement": engagement < 0.3,
                "short_tenure": tenure_months < 6
            },
            "risk_level": "critical" if churn_prob > 0.7 else "high" if churn_prob > 0.5 else "medium" if churn_prob > 0.3 else "low"
        }
    
    async def calculate_health_score(self, account_data: Dict) -> Dict:
        """
        Calculate composite health score (0 to 1)
        
        Factors:
        - Revenue stability
        - Engagement level
        - Product usage
        - Support ticket resolution
        - Sentiment
        - Contract status
        """
        revenue_stability = account_data.get("revenue_stability", 0.5)  # 0 to 1
        engagement = account_data.get("engagement_score", 0.5)  # 0 to 1
        usage_intensity = account_data.get("usage_intensity", 0.5)  # 0 to 1
        ticket_resolution_rate = account_data.get("ticket_resolution_rate", 0.8)  # 0 to 1
        sentiment = (account_data.get("sentiment_score", 0) + 1) / 2  # Normalize -1 to 1 -> 0 to 1
        contract_status = account_data.get("contract_status_score", 0.8)  # 0 to 1
        
        # Weighted average
        weights = {
            "revenue_stability": 0.25,
            "engagement": 0.20,
            "usage_intensity": 0.15,
            "ticket_resolution": 0.15,
            "sentiment": 0.15,
            "contract_status": 0.10
        }
        
        health_score = (
            revenue_stability * weights["revenue_stability"] +
            engagement * weights["engagement"] +
            usage_intensity * weights["usage_intensity"] +
            ticket_resolution_rate * weights["ticket_resolution"] +
            sentiment * weights["sentiment"] +
            contract_status * weights["contract_status"]
        )
        
        return {
            "health_score": round(health_score, 3),
            "components": {
                "revenue_stability": round(revenue_stability, 3),
                "engagement": round(engagement, 3),
                "usage_intensity": round(usage_intensity, 3),
                "ticket_resolution": round(ticket_resolution_rate, 3),
                "sentiment": round(sentiment, 3),
                "contract_status": round(contract_status, 3)
            },
            "trend": account_data.get("health_trend", "stable")  # improving, stable, declining
        }
    
    async def identify_opportunities(self, accounts_data: List[Dict]) -> List[Dict]:
        """
        Cluster accounts and identify upsell/cross-sell opportunities
        
        Uses clustering to segment accounts based on:
        - Product adoption patterns
        - Feature usage intensity
        - Historical purchase cycles
        - Engagement with marketing content
        """
        opportunities = []
        
        for acc in accounts_data:
            # Simplified opportunity detection
            usage_intensity = acc.get("usage_intensity", 0.5)
            feature_adoption = acc.get("feature_adoption_rate", 0.5)
            engagement = acc.get("engagement_score", 0.5)
            current_modules = acc.get("current_modules", [])
            
            # High usage + engagement = expansion potential
            if usage_intensity > 0.7 and engagement > 0.6:
                # Check for unused premium modules
                all_modules = ["Analytics Pro", "API Access", "Advanced Security", "Custom Integrations", "Priority Support"]
                unused_modules = [m for m in all_modules if m not in current_modules]
                
                if unused_modules:
                    opportunities.append({
                        "account_id": acc["id"],
                        "type": "upsell",
                        "product_module": unused_modules[0],
                        "predicted_value": acc.get("arr", 0) * 0.3,  # 30% expansion
                        "probability": 0.7,
                        "cluster_label": "high_expansion_potential",
                        "rationale": f"High usage and engagement indicate readiness for {unused_modules[0]}"
                    })
            
            # Moderate usage but growing = cross-sell
            elif 0.4 < usage_intensity < 0.7 and acc.get("growth_rate", 0) > 0.1:
                opportunities.append({
                    "account_id": acc["id"],
                    "type": "cross_sell",
                    "product_module": "Analytics Pro",
                    "predicted_value": acc.get("arr", 0) * 0.2,
                    "probability": 0.5,
                    "cluster_label": "growth_segment",
                    "rationale": "Growing usage pattern suggests readiness for additional modules"
                })
        
        return opportunities
    
    async def analyze_sentiment(self, text: str) -> Dict:
        """
        Analyze sentiment from text using NLP
        
        Returns sentiment score (-1 to 1) and label
        """
        if not text:
            return {"sentiment_score": 0.0, "sentiment_label": "neutral", "confidence": 0.5}
        
        # Simplified sentiment analysis
        # In production, use BERT or similar transformer model
        text_lower = text.lower()
        
        positive_words = ["great", "excellent", "love", "thank", "happy", "satisfied", "awesome", "amazing"]
        negative_words = ["bad", "terrible", "hate", "disappointed", "frustrated", "problem", "issue", "broken", "slow"]
        
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        total = positive_count + negative_count
        if total == 0:
            sentiment_score = 0.0
            sentiment_label = "neutral"
        elif positive_count > negative_count:
            sentiment_score = min(0.5 + (positive_count / len(text.split())) * 2, 1.0)
            sentiment_label = "positive"
        else:
            sentiment_score = max(-0.5 - (negative_count / len(text.split())) * 2, -1.0)
            sentiment_label = "negative"
        
        confidence = abs(sentiment_score) * 0.8 + 0.2  # Higher confidence for stronger sentiment
        
        return {
            "sentiment_score": round(sentiment_score, 3),
            "sentiment_label": sentiment_label,
            "confidence": round(confidence, 3),
            "key_phrases": self._extract_key_phrases(text)
        }
    
    def _extract_key_phrases(self, text: str, max_phrases: int = 5) -> List[str]:
        """Extract key phrases from text (simplified)"""
        # In production, use spaCy or similar NLP library
        words = text.lower().split()
        important_words = [w for w in words if len(w) > 4][:max_phrases]
        return important_words
    
    async def forecast_revenue(self, historical_data: List[Dict], months_ahead: int = 6) -> Dict:
        """
        Forecast revenue and renewal probability using time series
        
        Returns forecasted revenue and renewal dates
        """
        if not historical_data or len(historical_data) < 3:
            return {
                "forecasted_revenue": historical_data[-1]["revenue"] if historical_data else 0,
                "renewal_probability": 0.5,
                "forecast_confidence": 0.3
            }
        
        # Simple trend-based forecasting
        revenues = [d["revenue"] for d in historical_data[-6:]]  # Last 6 months
        trend = (revenues[-1] - revenues[0]) / len(revenues) if len(revenues) > 1 else 0
        
        last_revenue = revenues[-1]
        forecasted_revenue = last_revenue + (trend * months_ahead)
        
        # Renewal probability based on trend
        if trend > 0:
            renewal_probability = 0.8
        elif trend == 0:
            renewal_probability = 0.6
        else:
            renewal_probability = 0.4
        
        return {
            "forecasted_revenue": round(max(forecasted_revenue, 0), 2),
            "renewal_probability": round(renewal_probability, 3),
            "forecast_confidence": 0.7,
            "trend": "increasing" if trend > 0 else "decreasing" if trend < 0 else "stable",
            "forecasted_months": months_ahead
        }

# Global instance
ml_service = MLService()

