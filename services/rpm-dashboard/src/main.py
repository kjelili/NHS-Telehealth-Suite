from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta

app = FastAPI(title="RPM Dashboard Service", version="1.0.0")

class Alert(BaseModel):
    id: str
    patient_id: str
    alert_type: str
    severity: str  # Low, Medium, High
    message: str
    timestamp: str
    status: str  # Active, Acknowledged, Resolved

class Metric(BaseModel):
    patient_id: str
    heart_rate: Optional[int] = None
    blood_pressure: Optional[str] = None
    temperature: Optional[float] = None
    o2_saturation: Optional[int] = None
    timestamp: str

@app.get('/')
def read_root():
    return {"service": "rpm-dashboard", "status": "operational", "version": "1.0.0"}

@app.get('/health')
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get('/metrics')
def get_metrics(patient_id: Optional[str] = None):
    """Get health metrics"""
    metrics = [
        {
            "patient_id": "P001",
            "heart_rate": 72,
            "blood_pressure": "120/80",
            "temperature": 36.5,
            "o2_saturation": 98,
            "timestamp": datetime.now().isoformat()
        },
        {
            "patient_id": "P002",
            "heart_rate": 85,
            "blood_pressure": "135/90",
            "temperature": 37.2,
            "o2_saturation": 96,
            "timestamp": datetime.now().isoformat()
        }
    ]
    
    if patient_id:
        metrics = [m for m in metrics if m["patient_id"] == patient_id]
    
    return {"metrics": metrics, "count": len(metrics)}

@app.get('/alerts')
def list_alerts(status: Optional[str] = None, severity: Optional[str] = None):
    """List active alerts"""
    alerts = [
        {
            "id": "ALT001",
            "patient_id": "P001",
            "alert_type": "High BP",
            "severity": "High",
            "message": "Blood pressure above threshold",
            "timestamp": (datetime.now() - timedelta(hours=1)).isoformat(),
            "status": "Active"
        },
        {
            "id": "ALT002",
            "patient_id": "P002",
            "alert_type": "Low O2",
            "severity": "Medium",
            "message": "Oxygen saturation below threshold",
            "timestamp": (datetime.now() - timedelta(hours=2)).isoformat(),
            "status": "Active"
        }
    ]
    
    if status:
        alerts = [a for a in alerts if a["status"].lower() == status.lower()]
    if severity:
        alerts = [a for a in alerts if a["severity"].lower() == severity.lower()]
    
    return {"alerts": alerts, "count": len(alerts)}

@app.get('/trends/{patient_id}')
def get_trends(patient_id: str, days: int = 7):
    """Get patient trends over time"""
    # In production, query historical data
    trends = {
        "patient_id": patient_id,
        "period_days": days,
        "heart_rate_trend": [72 + (i % 10) for i in range(days)],
        "temperature_trend": [36.5 + (i % 10) * 0.1 for i in range(days)],
        "dates": [(datetime.now() - timedelta(days=days-i)).isoformat() for i in range(days)]
    }
    return trends

@app.post('/reports')
def generate_report(report_type: str, date_from: str, date_to: str):
    """Generate monitoring report"""
    report = {
        "id": f"RPT{datetime.now().strftime('%Y%m%d%H%M%S')}",
        "type": report_type,
        "date_from": date_from,
        "date_to": date_to,
        "generated_at": datetime.now().isoformat(),
        "summary": {
            "total_patients": 156,
            "total_alerts": 7,
            "data_points": 2340
        }
    }
    return {"message": "Report generated", "report": report}