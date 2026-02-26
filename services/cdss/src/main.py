from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="CDSS Service", version="1.0.0")

class RecommendationRequest(BaseModel):
    patient_id: str
    condition: str
    age: int
    gender: str
    existing_conditions: List[str] = []
    medications: Optional[str] = None

class Recommendation(BaseModel):
    type: str
    suggestion: str
    confidence: float
    evidence_level: str

class RiskAssessmentRequest(BaseModel):
    patient_id: str
    systolic_bp: int
    diastolic_bp: int
    heart_rate: int
    temperature: float
    risk_factors: dict

@app.get('/')
def read_root():
    return {"service": "cdss", "status": "operational", "version": "1.0.0"}

@app.get('/health')
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post('/recommendations', response_model=List[Recommendation])
def get_recommendations(request: RecommendationRequest):
    """Get clinical recommendations based on patient data"""
    recommendations = [
        {
            "type": "Diagnostic",
            "suggestion": "Consider ordering blood tests for complete metabolic panel",
            "confidence": 0.85,
            "evidence_level": "A"
        },
        {
            "type": "Treatment",
            "suggestion": "Start with conservative management and monitor closely",
            "confidence": 0.78,
            "evidence_level": "B"
        },
        {
            "type": "Follow-up",
            "suggestion": "Schedule follow-up appointment in 2 weeks",
            "confidence": 0.92,
            "evidence_level": "A"
        }
    ]
    return recommendations

@app.post('/risk-assessment')
def risk_assessment(request: RiskAssessmentRequest):
    """Perform risk assessment based on vital signs and risk factors"""
    # Simple risk calculation (in production, use proper algorithms)
    risk_score = 0.0
    
    # Blood pressure risk
    if request.systolic_bp > 140 or request.diastolic_bp > 90:
        risk_score += 0.3
    
    # Heart rate risk
    if request.heart_rate > 100 or request.heart_rate < 60:
        risk_score += 0.2
    
    # Temperature risk
    if request.temperature > 37.5:
        risk_score += 0.2
    
    # Risk factors
    if request.risk_factors.get("smoking", False):
        risk_score += 0.15
    if request.risk_factors.get("diabetes", False):
        risk_score += 0.1
    
    risk_level = "Low" if risk_score < 0.3 else "Moderate" if risk_score < 0.6 else "High"
    
    return {
        "patient_id": request.patient_id,
        "risk_score": min(risk_score, 1.0),
        "risk_level": risk_level,
        "timestamp": datetime.now().isoformat()
    }

@app.get('/guidelines/{condition}')
def get_guidelines(condition: str):
    """Get clinical guidelines for a specific condition"""
    guidelines_db = {
        "hypertension": {
            "diagnosis": "BP ≥140/90 mmHg on two separate occasions",
            "treatment": "Lifestyle modifications + ACE inhibitors or ARBs",
            "monitoring": "Monthly BP checks until controlled"
        },
        "diabetes": {
            "diagnosis": "HbA1c ≥6.5% or Fasting glucose ≥126 mg/dL",
            "treatment": "Metformin first-line, add other agents as needed",
            "monitoring": "HbA1c every 3 months"
        },
        "asthma": {
            "diagnosis": "Clinical symptoms + spirometry confirmation",
            "treatment": "Inhaled corticosteroids + bronchodilators",
            "monitoring": "Peak flow monitoring daily"
        }
    }
    
    condition_lower = condition.lower()
    if condition_lower in guidelines_db:
        return guidelines_db[condition_lower]
    else:
        raise HTTPException(status_code=404, detail=f"Guidelines not found for condition: {condition}")