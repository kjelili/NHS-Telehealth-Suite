from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

app = FastAPI(title="Patient App Backend", version="1.0.0")

class LoginRequest(BaseModel):
    patient_id: str
    password: str

class PatientProfile(BaseModel):
    patient_id: str
    nhs_number: str
    first_name: str
    last_name: str
    date_of_birth: str
    gender: str
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None

@app.get('/')
def read_root():
    return {"service": "patient-app-backend", "status": "operational", "version": "1.0.0"}

@app.get('/health')
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post('/auth/login')
def login(request: LoginRequest):
    """Patient login"""
    # In production, verify credentials against database
    if request.patient_id and request.password:
        return {
            "access_token": f"token_{request.patient_id}_{datetime.now().timestamp()}",
            "token_type": "bearer",
            "patient_id": request.patient_id
        }
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get('/profile')
def get_profile(patient_id: str):
    """Get patient profile"""
    # In production, query database
    return {
        "patient_id": patient_id,
        "nhs_number": "123 456 7890",
        "first_name": "John",
        "last_name": "Doe",
        "date_of_birth": "1980-01-15",
        "gender": "Male",
        "address": "123 Main St, London",
        "phone": "+44 20 1234 5678",
        "email": "john.doe@example.com"
    }

@app.put('/profile')
def update_profile(patient_id: str, profile: PatientProfile):
    """Update patient profile"""
    return {
        "message": "Profile updated successfully",
        "profile": profile.dict(),
        "updated_at": datetime.now().isoformat()
    }

@app.get('/health-data')
def get_health_data(patient_id: str):
    """Get patient health records"""
    return {
        "patient_id": patient_id,
        "consultations": 12,
        "prescriptions": 8,
        "admissions": 2,
        "last_visit": "2024-01-10",
        "records": [
            {
                "type": "Consultation",
                "date": "2024-01-10",
                "doctor": "Dr. Smith",
                "summary": "Routine checkup"
            },
            {
                "type": "Prescription",
                "date": "2024-01-10",
                "medication": "Paracetamol",
                "dosage": "500mg"
            }
        ]
    }