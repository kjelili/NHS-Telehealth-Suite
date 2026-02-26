#!/bin/bash

# Script to run all services locally for development

echo "Starting NHS Telehealth Suite Services..."

# Function to run a service
run_service() {
    service_name=$1
    port=$2
    echo "Starting $service_name on port $port..."
    cd "services/$service_name"
    uvicorn src.main:app --reload --port $port &
    cd ../..
    sleep 2
}

# Start all services
run_service "cdss" 8001
run_service "virtual-consultation" 8002
run_service "virtual-ward" 8003
run_service "rpm-dashboard" 8004
run_service "patient-app-backend" 8005
run_service "notification-engine" 8006

echo ""
echo "All services started!"
echo ""
echo "Service URLs:"
echo "  CDSS: http://localhost:8001/docs"
echo "  Virtual Consultation: http://localhost:8002/docs"
echo "  Virtual Ward: http://localhost:8003/docs"
echo "  RPM Dashboard: http://localhost:8004/docs"
echo "  Patient Backend: http://localhost:8005/docs"
echo "  Notification Engine: http://localhost:8006/docs"
echo ""
echo "To start Streamlit app, run:"
echo "  streamlit run streamlit_app/main.py"
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for user interrupt
wait
