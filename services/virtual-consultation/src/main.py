from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, date, time

app = FastAPI(title="Virtual Consultation Service", version="1.0.0")

class AppointmentRequest(BaseModel):
    patient_id: str
    doctor_id: str
    type: str  # Video, Audio, Chat
    date: str
    time: str
    duration: int
    reason: Optional[str] = None

class Appointment(BaseModel):
    id: str
    patient_id: str
    doctor_id: str
    type: str
    date: str
    time: str
    duration: int
    status: str
    reason: Optional[str] = None

@app.get('/')
def read_root():
    return {"service": "virtual-consultation", "status": "operational", "version": "1.0.0"}

@app.get('/health')
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get('/appointments')
def list_appointments(patient_id: Optional[str] = None, doctor_id: Optional[str] = None):
    """List appointments with optional filtering"""
    # In production, this would query a database
    appointments = [
        {
            "id": "APT001",
            "patient_id": "P001",
            "doctor_id": "D001",
            "type": "Video",
            "date": "2024-01-15",
            "time": "10:00",
            "duration": 30,
            "status": "Confirmed"
        },
        {
            "id": "APT002",
            "patient_id": "P002",
            "doctor_id": "D002",
            "type": "Audio",
            "date": "2024-01-16",
            "time": "14:30",
            "duration": 45,
            "status": "Pending"
        }
    ]
    
    if patient_id:
        appointments = [a for a in appointments if a["patient_id"] == patient_id]
    if doctor_id:
        appointments = [a for a in appointments if a["doctor_id"] == doctor_id]
    
    return {"appointments": appointments, "count": len(appointments)}

@app.post('/appointments')
def create_appointment(request: AppointmentRequest):
    """Create a new appointment"""
    appointment_id = f"APT{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    appointment = {
        "id": appointment_id,
        "patient_id": request.patient_id,
        "doctor_id": request.doctor_id,
        "type": request.type,
        "date": request.date,
        "time": request.time,
        "duration": request.duration,
        "status": "Scheduled",
        "reason": request.reason,
        "created_at": datetime.now().isoformat()
    }
    
    return {"message": "Appointment created successfully", "appointment": appointment}

@app.get('/appointments/{appointment_id}')
def get_appointment(appointment_id: str):
    """Get appointment details"""
    # In production, query database
    return {
        "id": appointment_id,
        "patient_id": "P001",
        "doctor_id": "D001",
        "type": "Video",
        "date": "2024-01-15",
        "time": "10:00",
        "duration": 30,
        "status": "Confirmed"
    }

@app.post('/prescriptions')
def create_prescription(patient_id: str, medication: str, dosage: str, instructions: str):
    """Create a prescription"""
    prescription = {
        "id": f"PRES{datetime.now().strftime('%Y%m%d%H%M%S')}",
        "patient_id": patient_id,
        "medication": medication,
        "dosage": dosage,
        "instructions": instructions,
        "created_at": datetime.now().isoformat()
    }
    return {"message": "Prescription created", "prescription": prescription}