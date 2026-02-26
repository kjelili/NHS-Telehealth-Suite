from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum

app = FastAPI(title="Notification Engine", version="1.0.0")

class NotificationType(str, Enum):
    SMS = "SMS"
    EMAIL = "Email"
    PUSH = "Push"

class NotificationRequest(BaseModel):
    notification_type: NotificationType
    recipient_type: str  # Patient, Doctor, Care Team
    recipient_id: str
    subject: str
    message: str
    priority: str = "Medium"  # Low, Medium, High, Urgent
    scheduled_time: Optional[str] = None

class Notification(BaseModel):
    id: str
    notification_type: str
    recipient_id: str
    subject: str
    message: str
    status: str  # Pending, Sent, Delivered, Failed
    timestamp: str

@app.get('/')
def read_root():
    return {"service": "notification-engine", "status": "operational", "version": "1.0.0"}

@app.get('/health')
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post('/notifications/send')
def send_notification(request: NotificationRequest):
    """Send a notification"""
    notification_id = f"NOT{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    notification = {
        "id": notification_id,
        "notification_type": request.notification_type.value,
        "recipient_type": request.recipient_type,
        "recipient_id": request.recipient_id,
        "subject": request.subject,
        "message": request.message,
        "priority": request.priority,
        "status": "Sent" if not request.scheduled_time else "Scheduled",
        "timestamp": datetime.now().isoformat(),
        "scheduled_time": request.scheduled_time
    }
    
    return {
        "message": "Notification sent successfully",
        "notification": notification
    }

@app.get('/notifications/{notification_id}')
def get_notification_status(notification_id: str):
    """Get notification status"""
    return {
        "id": notification_id,
        "status": "Delivered",
        "delivered_at": datetime.now().isoformat(),
        "recipient_id": "P001"
    }

@app.get('/templates')
def list_templates():
    """List notification templates"""
    templates = [
        {
            "id": "TMP001",
            "type": "Appointment Reminder",
            "subject": "Appointment Reminder",
            "message": "Your appointment is scheduled for {date} at {time}.",
            "variables": ["date", "time"]
        },
        {
            "id": "TMP002",
            "type": "Test Results",
            "subject": "Test Results Available",
            "message": "Your test results are now available. Please log in to view them.",
            "variables": []
        },
        {
            "id": "TMP003",
            "type": "Medication Alert",
            "subject": "Medication Reminder",
            "message": "Reminder: Please take your medication {medication_name}.",
            "variables": ["medication_name"]
        }
    ]
    return {"templates": templates, "count": len(templates)}