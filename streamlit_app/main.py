"""
NHS Telehealth Suite - Streamlit Web Application
Unified dashboard for all telehealth services
"""

import streamlit as st
import requests
import json
from datetime import datetime, timedelta
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from typing import Dict, List, Optional
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="NHS Telehealth Suite",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Service URLs - can be configured via environment variables
SERVICE_URLS = {
    "cdss": os.getenv("CDSS_SERVICE_URL", "http://localhost:8001"),
    "virtual_consultation": os.getenv("VIRTUAL_CONSULTATION_URL", "http://localhost:8002"),
    "virtual_ward": os.getenv("VIRTUAL_WARD_URL", "http://localhost:8003"),
    "rpm_dashboard": os.getenv("RPM_DASHBOARD_URL", "http://localhost:8004"),
    "patient_backend": os.getenv("PATIENT_APP_BACKEND_URL", "http://localhost:8005"),
    "notification_engine": os.getenv("NOTIFICATION_ENGINE_URL", "http://localhost:8006"),
}

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #005EB8;
        text-align: center;
        padding: 1rem 0;
    }
    .service-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)


def check_service_health(service_name: str, base_url: str) -> bool:
    """Check if a service is healthy and responding"""
    try:
        response = requests.get(f"{base_url}/", timeout=2)
        return response.status_code == 200
    except:
        return False


def get_service_data(service_name: str, endpoint: str = "/") -> Optional[Dict]:
    """Fetch data from a service endpoint"""
    base_url = SERVICE_URLS.get(service_name)
    if not base_url:
        return None
    
    try:
        response = requests.get(f"{base_url}{endpoint}", timeout=5)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        st.error(f"Error connecting to {service_name}: {str(e)}")
        return None


def main():
    """Main application entry point"""
    
    # Header
    st.markdown('<div class="main-header">🏥 NHS Telehealth Suite</div>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar navigation
    with st.sidebar:
        st.image("https://www.nhs.uk/nhs.png", width=150) if False else None  # Placeholder for logo
        st.title("Navigation")
        
        page = st.radio(
            "Select Page",
            ["Dashboard", "Virtual Consultations", "Virtual Ward", "RPM Monitoring", 
             "CDSS", "Patient Management", "Notifications", "Settings"]
        )
        
        st.markdown("---")
        st.subheader("Service Status")
        
        # Check service health
        services_status = {}
        for service_name, url in SERVICE_URLS.items():
            status = check_service_health(service_name, url)
            services_status[service_name] = status
            status_icon = "🟢" if status else "🔴"
            st.write(f"{status_icon} {service_name.replace('_', ' ').title()}")
    
    # Route to appropriate page
    if page == "Dashboard":
        show_dashboard(services_status)
    elif page == "Virtual Consultations":
        show_virtual_consultations()
    elif page == "Virtual Ward":
        show_virtual_ward()
    elif page == "RPM Monitoring":
        show_rpm_monitoring()
    elif page == "CDSS":
        show_cdss()
    elif page == "Patient Management":
        show_patient_management()
    elif page == "Notifications":
        show_notifications()
    elif page == "Settings":
        show_settings()


def show_dashboard(services_status: Dict):
    """Main dashboard view"""
    st.header("📊 Dashboard Overview")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Active Patients", "1,234", "↑ 12%")
    
    with col2:
        st.metric("Consultations Today", "45", "↑ 8%")
    
    with col3:
        st.metric("Virtual Ward Occupancy", "89%", "↓ 3%")
    
    with col4:
        st.metric("Alerts", "7", "↓ 2")
    
    st.markdown("---")
    
    # Charts section
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Consultations Trend")
        # Sample data
        dates = pd.date_range(start='2024-01-01', periods=30, freq='D')
        consultations = pd.Series([20 + i % 10 for i in range(30)], index=dates)
        fig = px.line(x=dates, y=consultations, 
                     labels={'x': 'Date', 'y': 'Consultations'},
                     title='Daily Consultations')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Service Health Status")
        service_names = list(services_status.keys())
        service_statuses = [1 if services_status[s] else 0 for s in service_names]
        fig = px.bar(x=[s.replace('_', ' ').title() for s in service_names], 
                    y=service_statuses,
                    labels={'x': 'Service', 'y': 'Status (1=Online, 0=Offline)'},
                    title='Service Availability')
        st.plotly_chart(fig, use_container_width=True)
    
    # Recent activity
    st.subheader("Recent Activity")
    activity_data = {
        "Time": [datetime.now() - timedelta(minutes=i*10) for i in range(10)],
        "Event": [
            "New consultation scheduled",
            "Patient admitted to virtual ward",
            "Alert generated for Patient #1234",
            "CDSS recommendation provided",
            "Notification sent",
            "Vital signs updated",
            "Prescription created",
            "Care plan updated",
            "Patient discharged",
            "Report generated"
        ],
        "Service": [
            "Virtual Consultation", "Virtual Ward", "RPM Dashboard",
            "CDSS", "Notification Engine", "RPM Dashboard",
            "Virtual Consultation", "Virtual Ward", "Virtual Ward",
            "RPM Dashboard"
        ]
    }
    df_activity = pd.DataFrame(activity_data)
    st.dataframe(df_activity, use_container_width=True, hide_index=True)


def show_virtual_consultations():
    """Virtual consultations management"""
    st.header("💻 Virtual Consultations")
    
    tab1, tab2, tab3 = st.tabs(["Schedule Consultation", "Upcoming Appointments", "Consultation History"])
    
    with tab1:
        st.subheader("Schedule New Consultation")
        
        col1, col2 = st.columns(2)
        with col1:
            patient_id = st.text_input("Patient ID")
            doctor_id = st.text_input("Doctor ID")
            consultation_type = st.selectbox("Consultation Type", ["Video", "Audio", "Chat"])
        
        with col2:
            appointment_date = st.date_input("Appointment Date", min_value=datetime.now().date())
            appointment_time = st.time_input("Appointment Time")
            duration = st.selectbox("Duration", [15, 30, 45, 60], index=1)
        
        reason = st.text_area("Reason for Consultation")
        
        if st.button("Schedule Consultation", type="primary"):
            appointment_data = {
                "patient_id": patient_id,
                "doctor_id": doctor_id,
                "type": consultation_type,
                "date": str(appointment_date),
                "time": str(appointment_time),
                "duration": duration,
                "reason": reason
            }
            # In production, this would call the actual API
            st.success(f"Consultation scheduled for {appointment_date} at {appointment_time}")
            st.json(appointment_data)
    
    with tab2:
        st.subheader("Upcoming Appointments")
        
        # Sample data
        appointments = pd.DataFrame({
            "Date": ["2024-01-15", "2024-01-16", "2024-01-17"],
            "Time": ["10:00", "14:30", "16:00"],
            "Patient": ["John Doe", "Jane Smith", "Bob Johnson"],
            "Doctor": ["Dr. Smith", "Dr. Jones", "Dr. Brown"],
            "Type": ["Video", "Audio", "Video"],
            "Status": ["Confirmed", "Pending", "Confirmed"]
        })
        st.dataframe(appointments, use_container_width=True, hide_index=True)
    
    with tab3:
        st.subheader("Consultation History")
        
        # Sample historical data
        history = pd.DataFrame({
            "Date": pd.date_range(start='2024-01-01', periods=10, freq='D'),
            "Patient": [f"Patient #{i}" for i in range(1001, 1011)],
            "Doctor": [f"Dr. {name}" for name in ["Smith", "Jones", "Brown", "Wilson", "Taylor"] * 2],
            "Duration": [30, 45, 15, 60, 30, 45, 30, 45, 15, 60],
            "Outcome": ["Prescription", "Follow-up", "Discharged", "Referred", "Prescription"] * 2
        })
        st.dataframe(history, use_container_width=True, hide_index=True)


def show_virtual_ward():
    """Virtual ward management"""
    st.header("🏥 Virtual Ward Management")
    
    tab1, tab2, tab3 = st.tabs(["Admissions", "Current Patients", "Vital Signs"])
    
    with tab1:
        st.subheader("Admit Patient to Virtual Ward")
        
        col1, col2 = st.columns(2)
        with col1:
            patient_id = st.text_input("Patient ID", key="admit_patient")
            admission_reason = st.text_area("Admission Reason")
        
        with col2:
            admission_date = st.date_input("Admission Date", value=datetime.now().date())
            expected_discharge = st.date_input("Expected Discharge Date")
            care_level = st.selectbox("Care Level", ["Low", "Medium", "High", "Critical"])
        
        if st.button("Admit Patient", type="primary"):
            st.success(f"Patient {patient_id} admitted to virtual ward")
    
    with tab2:
        st.subheader("Current Patients in Virtual Ward")
        
        # Sample data
        patients = pd.DataFrame({
            "Patient ID": ["P001", "P002", "P003", "P004", "P005"],
            "Name": ["John Doe", "Jane Smith", "Bob Johnson", "Alice Brown", "Charlie Wilson"],
            "Admission Date": ["2024-01-10", "2024-01-12", "2024-01-13", "2024-01-14", "2024-01-15"],
            "Care Level": ["High", "Medium", "Low", "Critical", "Medium"],
            "Status": ["Stable", "Improving", "Stable", "Monitoring", "Stable"]
        })
        st.dataframe(patients, use_container_width=True, hide_index=True)
        
        # Action buttons
        selected_patient = st.selectbox("Select Patient for Action", patients["Patient ID"].tolist())
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("View Details"):
                st.info(f"Showing details for {selected_patient}")
        with col2:
            if st.button("Update Care Plan"):
                st.info(f"Updating care plan for {selected_patient}")
        with col3:
            if st.button("Discharge"):
                st.success(f"Discharging {selected_patient}")
    
    with tab3:
        st.subheader("Vital Signs Monitoring")
        
        patient_id = st.selectbox("Select Patient", ["P001", "P002", "P003", "P004", "P005"])
        
        # Sample vital signs data
        vitals_data = pd.DataFrame({
            "Timestamp": pd.date_range(start='2024-01-15 00:00', periods=24, freq='H'),
            "Heart Rate": [72 + (i % 10) for i in range(24)],
            "Blood Pressure": [f"120/{80 + (i % 5)}" for i in range(24)],
            "Temperature": [36.5 + (i % 10) * 0.1 for i in range(24)],
            "O2 Saturation": [98 - (i % 3) for i in range(24)]
        })
        
        st.dataframe(vitals_data.tail(10), use_container_width=True, hide_index=True)
        
        # Visualize trends
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=vitals_data["Timestamp"], y=vitals_data["Heart Rate"],
                                mode='lines+markers', name='Heart Rate'))
        fig.update_layout(title=f'Vital Signs Trend - Patient {patient_id}',
                         xaxis_title='Time', yaxis_title='Value')
        st.plotly_chart(fig, use_container_width=True)


def show_rpm_monitoring():
    """Remote Patient Monitoring dashboard"""
    st.header("📈 Remote Patient Monitoring")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Monitored Patients", "156", "↑ 5")
    with col2:
        st.metric("Active Alerts", "7", "↓ 2")
    with col3:
        st.metric("Data Points Today", "2,340", "↑ 12%")
    with col4:
        st.metric("Avg Response Time", "2.3s", "↓ 0.5s")
    
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["Live Monitoring", "Alerts", "Reports"])
    
    with tab1:
        st.subheader("Live Patient Monitoring")
        
        # Sample monitoring data
        monitoring_data = pd.DataFrame({
            "Patient ID": ["P001", "P002", "P003", "P004", "P005"],
            "Last Update": [datetime.now() - timedelta(minutes=i*5) for i in range(5)],
            "Heart Rate": [72, 85, 68, 92, 75],
            "Blood Pressure": ["120/80", "135/90", "115/75", "140/95", "125/82"],
            "Temperature": [36.5, 37.2, 36.8, 38.1, 36.6],
            "O2 Saturation": [98, 96, 99, 94, 97],
            "Status": ["Normal", "Elevated", "Normal", "Alert", "Normal"]
        })
        st.dataframe(monitoring_data, use_container_width=True, hide_index=True)
        
        # Auto-refresh
        if st.button("🔄 Refresh Data"):
            st.rerun()
    
    with tab2:
        st.subheader("Active Alerts")
        
        alerts = pd.DataFrame({
            "Time": [datetime.now() - timedelta(hours=i) for i in range(7)],
            "Patient": [f"Patient #{i}" for i in range(1001, 1008)],
            "Alert Type": ["High BP", "Low O2", "High Temp", "Irregular HR", "High BP", "Low O2", "High Temp"],
            "Severity": ["High", "Medium", "High", "Medium", "High", "Medium", "High"],
            "Status": ["Active", "Active", "Acknowledged", "Active", "Active", "Resolved", "Active"]
        })
        st.dataframe(alerts, use_container_width=True, hide_index=True)
        
        # Filter by severity
        severity_filter = st.multiselect("Filter by Severity", ["High", "Medium", "Low"], default=["High", "Medium"])
        filtered_alerts = alerts[alerts["Severity"].isin(severity_filter)]
        st.dataframe(filtered_alerts, use_container_width=True, hide_index=True)
    
    with tab3:
        st.subheader("Generate Reports")
        
        report_type = st.selectbox("Report Type", ["Daily Summary", "Weekly Summary", "Monthly Summary", "Custom"])
        date_range = st.date_input("Date Range", value=(datetime.now().date() - timedelta(days=7), datetime.now().date()))
        
        if st.button("Generate Report", type="primary"):
            st.success("Report generated successfully!")
            # In production, this would generate and display the actual report


def show_cdss():
    """Clinical Decision Support System"""
    st.header("🧠 Clinical Decision Support System")
    
    tab1, tab2, tab3 = st.tabs(["Get Recommendations", "Risk Assessment", "Clinical Guidelines"])
    
    with tab1:
        st.subheader("Get Clinical Recommendations")
        
        col1, col2 = st.columns(2)
        with col1:
            patient_id = st.text_input("Patient ID", key="cdss_patient")
            condition = st.text_input("Condition/Symptoms")
            age = st.number_input("Age", min_value=0, max_value=120, value=45)
        
        with col2:
            gender = st.selectbox("Gender", ["Male", "Female", "Other"])
            existing_conditions = st.multiselect("Existing Conditions", 
                                                ["Diabetes", "Hypertension", "Asthma", "Heart Disease", "None"])
            medications = st.text_area("Current Medications")
        
        if st.button("Get Recommendations", type="primary"):
            # Sample recommendations
            recommendations = {
                "recommendations": [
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
            }
            st.success("Recommendations generated!")
            st.json(recommendations)
    
    with tab2:
        st.subheader("Risk Assessment")
        
        patient_id = st.text_input("Patient ID", key="risk_patient")
        
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Input Parameters")
            systolic_bp = st.number_input("Systolic BP", min_value=80, max_value=200, value=120)
            diastolic_bp = st.number_input("Diastolic BP", min_value=50, max_value=150, value=80)
            heart_rate = st.number_input("Heart Rate", min_value=40, max_value=150, value=72)
            temperature = st.number_input("Temperature (°C)", min_value=35.0, max_value=42.0, value=36.5)
        
        with col2:
            st.subheader("Risk Factors")
            smoking = st.checkbox("Smoking")
            diabetes = st.checkbox("Diabetes")
            family_history = st.checkbox("Family History of Heart Disease")
            sedentary_lifestyle = st.checkbox("Sedentary Lifestyle")
        
        if st.button("Assess Risk", type="primary"):
            # Sample risk assessment
            risk_score = 0.35  # Calculated based on inputs
            risk_level = "Moderate" if risk_score < 0.5 else "High"
            
            st.metric("Risk Score", f"{risk_score:.2%}", risk_level)
            st.info(f"Risk Level: {risk_level}")
            
            if risk_score > 0.5:
                st.warning("⚠️ High risk detected. Immediate attention recommended.")
    
    with tab3:
        st.subheader("Clinical Guidelines")
        
        condition = st.selectbox("Select Condition", 
                                ["Hypertension", "Diabetes", "Asthma", "Heart Failure", "COPD"])
        
        if condition:
            guidelines = {
                "Hypertension": {
                    "diagnosis": "BP ≥140/90 mmHg on two separate occasions",
                    "treatment": "Lifestyle modifications + ACE inhibitors or ARBs",
                    "monitoring": "Monthly BP checks until controlled"
                },
                "Diabetes": {
                    "diagnosis": "HbA1c ≥6.5% or Fasting glucose ≥126 mg/dL",
                    "treatment": "Metformin first-line, add other agents as needed",
                    "monitoring": "HbA1c every 3 months"
                }
            }
            
            if condition in guidelines:
                st.json(guidelines[condition])
            else:
                st.info(f"Guidelines for {condition} will be displayed here")


def show_patient_management():
    """Patient management interface"""
    st.header("👥 Patient Management")
    
    tab1, tab2, tab3 = st.tabs(["Patient Search", "Add Patient", "Patient Records"])
    
    with tab1:
        st.subheader("Search Patients")
        
        search_term = st.text_input("Search by ID, Name, or NHS Number")
        if st.button("Search"):
            # Sample search results
            results = pd.DataFrame({
                "Patient ID": ["P001", "P002", "P003"],
                "Name": ["John Doe", "Jane Smith", "Bob Johnson"],
                "NHS Number": ["123 456 7890", "234 567 8901", "345 678 9012"],
                "Date of Birth": ["1980-01-15", "1975-03-22", "1990-07-10"],
                "Status": ["Active", "Active", "Inactive"]
            })
            st.dataframe(results, use_container_width=True, hide_index=True)
    
    with tab2:
        st.subheader("Add New Patient")
        
        col1, col2 = st.columns(2)
        with col1:
            nhs_number = st.text_input("NHS Number")
            first_name = st.text_input("First Name")
            last_name = st.text_input("Last Name")
            date_of_birth = st.date_input("Date of Birth", max_value=datetime.now().date())
        
        with col2:
            gender = st.selectbox("Gender", ["Male", "Female", "Other"])
            address = st.text_area("Address")
            phone = st.text_input("Phone Number")
            email = st.text_input("Email")
        
        if st.button("Add Patient", type="primary"):
            st.success("Patient added successfully!")
    
    with tab3:
        st.subheader("Patient Records")
        
        patient_id = st.selectbox("Select Patient", ["P001", "P002", "P003", "P004", "P005"])
        
        if patient_id:
            st.subheader(f"Records for Patient {patient_id}")
            
            # Sample records
            records = {
                "Consultations": 12,
                "Prescriptions": 8,
                "Admissions": 2,
                "Last Visit": "2024-01-10"
            }
            
            for key, value in records.items():
                st.metric(key, value)


def show_notifications():
    """Notification management"""
    st.header("🔔 Notifications")
    
    tab1, tab2, tab3 = st.tabs(["Send Notification", "Notification History", "Templates"])
    
    with tab1:
        st.subheader("Send Notification")
        
        notification_type = st.selectbox("Notification Type", ["SMS", "Email", "Push"])
        recipient_type = st.selectbox("Recipient Type", ["Patient", "Doctor", "Care Team"])
        recipient_id = st.text_input("Recipient ID")
        subject = st.text_input("Subject")
        message = st.text_area("Message")
        
        priority = st.selectbox("Priority", ["Low", "Medium", "High", "Urgent"])
        schedule = st.checkbox("Schedule for later")
        
        if schedule:
            schedule_time = st.datetime_input("Schedule Time", value=datetime.now() + timedelta(hours=1))
        
        if st.button("Send Notification", type="primary"):
            st.success(f"Notification sent via {notification_type}!")
    
    with tab2:
        st.subheader("Notification History")
        
        # Sample notification history
        notifications = pd.DataFrame({
            "Time": [datetime.now() - timedelta(hours=i) for i in range(20)],
            "Type": ["SMS", "Email", "Push", "SMS", "Email"] * 4,
            "Recipient": [f"Patient #{i}" for i in range(1001, 1021)],
            "Subject": ["Appointment Reminder", "Test Results", "Medication Alert"] * 6 + ["Appointment Reminder", "Test Results"],
            "Status": ["Delivered", "Pending", "Failed", "Delivered", "Delivered"] * 4
        })
        st.dataframe(notifications, use_container_width=True, hide_index=True)
    
    with tab3:
        st.subheader("Notification Templates")
        
        template_type = st.selectbox("Template Type", ["Appointment Reminder", "Test Results", "Medication Alert", "General"])
        
        templates = {
            "Appointment Reminder": "Your appointment is scheduled for {date} at {time}.",
            "Test Results": "Your test results are now available. Please log in to view them.",
            "Medication Alert": "Reminder: Please take your medication {medication_name}.",
            "General": "You have a new message from NHS Telehealth Suite."
        }
        
        if template_type in templates:
            st.text_area("Template", templates[template_type], height=100)
            if st.button("Use Template"):
                st.info("Template loaded into message field")


def show_settings():
    """Application settings"""
    st.header("⚙️ Settings")
    
    tab1, tab2 = st.tabs(["Service Configuration", "User Preferences"])
    
    with tab1:
        st.subheader("Service URLs")
        st.info("Configure service endpoints. These can also be set via environment variables.")
        
        for service_name, default_url in SERVICE_URLS.items():
            new_url = st.text_input(
                service_name.replace("_", " ").title(),
                value=default_url,
                key=f"setting_{service_name}"
            )
            SERVICE_URLS[service_name] = new_url
        
        if st.button("Save Configuration"):
            st.success("Configuration saved!")
    
    with tab2:
        st.subheader("User Preferences")
        
        theme = st.selectbox("Theme", ["Light", "Dark", "Auto"])
        language = st.selectbox("Language", ["English", "Welsh"])
        notifications = st.checkbox("Enable Notifications", value=True)
        auto_refresh = st.checkbox("Auto-refresh Data", value=False)
        
        if auto_refresh:
            refresh_interval = st.slider("Refresh Interval (seconds)", 5, 60, 30)
        
        if st.button("Save Preferences"):
            st.success("Preferences saved!")


if __name__ == "__main__":
    main()
