from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="Virtual Ward Service", version="1.0.0")

class AdmissionRequest(BaseModel):
    patient_id: str
    admission_reason: str
    admission_date: str
    expected_discharge: Optional[str] = None
    care_level: str  # Low, Medium, High, Critical

class Patient(BaseModel):
    patient_id: str
    name: str
    admission_date: str
    care_level: str
    status: str

class VitalSigns(BaseModel):
    patient_id: str
    heart_rate: int
    blood_pressure: str
    temperature: float
    o2_saturation: int
    timestamp: str

@app.get('/')
def read_root():
    return {"service": "virtual-ward", "status": "operational", "version": "1.0.0"}

@app.get('/health')
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get('/patients')
def list_patients(care_level: Optional[str] = None):
    """List patients in virtual ward"""
    patients = [
        {
            "patient_id": "P001",
            "name": "John Doe",
            "admission_date": "2024-01-10",
            "care_level": "High",
            "status": "Stable"
        },
        {
            "patient_id": "P002",
            "name": "Jane Smith",
            "admission_date": "2024-01-12",
            "care_level": "Medium",
            "status": "Improving"
        },
        {
            "patient_id": "P003",
            "name": "Bob Johnson",
            "admission_date": "2024-01-13",
            "care_level": "Low",
            "status": "Stable"
        }
    ]
    
    if care_level:
        patients = [p for p in patients if p["care_level"].lower() == care_level.lower()]
    
    return {"patients": patients, "count": len(patients)}

@app.post('/admissions')
def admit_patient(request: AdmissionRequest):
    """Admit a patient to virtual ward"""
    admission = {
        "patient_id": request.patient_id,
        "admission_reason": request.admission_reason,
        "admission_date": request.admission_date,
        "expected_discharge": request.expected_discharge,
        "care_level": request.care_level,
        "status": "Admitted",
        "admitted_at": datetime.now().isoformat()
    }
    return {"message": "Patient admitted successfully", "admission": admission}

@app.get('/vitals/{patient_id}')
def get_vital_signs(patient_id: str):
    """Get patient vital signs"""
    # In production, query database for historical data
    vitals = [
        {
            "patient_id": patient_id,
            "heart_rate": 72,
            "blood_pressure": "120/80",
            "temperature": 36.5,
            "o2_saturation": 98,
            "timestamp": datetime.now().isoformat()
        }
    ]
    return {"vitals": vitals}

@app.post('/vitals')
def record_vital_signs(vitals: VitalSigns):
    """Record new vital signs"""
    return {"message": "Vital signs recorded", "vitals": vitals.dict()}

@app.post('/care-plans')
def create_care_plan(patient_id: str, plan_details: dict):
    """Create or update care plan"""
    care_plan = {
        "id": f"CP{datetime.now().strftime('%Y%m%d%H%M%S')}",
        "patient_id": patient_id,
        "details": plan_details,
        "created_at": datetime.now().isoformat()
    }
    return {"message": "Care plan created", "care_plan": care_plan}

@app.post('/discharge/{patient_id}')
def discharge_patient(patient_id: str):
    """Discharge patient from virtual ward"""
    return {
        "message": f"Patient {patient_id} discharged",
        "discharge_date": datetime.now().isoformat()
    }