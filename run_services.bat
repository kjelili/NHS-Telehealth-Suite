@echo off
REM Script to run all services locally for development on Windows

echo Starting NHS Telehealth Suite Services...

REM Start services in separate windows
start "CDSS Service" cmd /k "cd services\cdss && pip install -r requirements.txt && uvicorn src.main:app --reload --port 8001"
timeout /t 2 /nobreak >nul

start "Virtual Consultation Service" cmd /k "cd services\virtual-consultation && pip install -r requirements.txt && uvicorn src.main:app --reload --port 8002"
timeout /t 2 /nobreak >nul

start "Virtual Ward Service" cmd /k "cd services\virtual-ward && pip install -r requirements.txt && uvicorn src.main:app --reload --port 8003"
timeout /t 2 /nobreak >nul

start "RPM Dashboard Service" cmd /k "cd services\rpm-dashboard && pip install -r requirements.txt && uvicorn src.main:app --reload --port 8004"
timeout /t 2 /nobreak >nul

start "Patient Backend Service" cmd /k "cd services\patient-app-backend && pip install -r requirements.txt && uvicorn src.main:app --reload --port 8005"
timeout /t 2 /nobreak >nul

start "Notification Engine Service" cmd /k "cd services\notification-engine && pip install -r requirements.txt && uvicorn src.main:app --reload --port 8006"
timeout /t 2 /nobreak >nul

echo.
echo All services started in separate windows!
echo.
echo Service URLs:
echo   CDSS: http://localhost:8001/docs
echo   Virtual Consultation: http://localhost:8002/docs
echo   Virtual Ward: http://localhost:8003/docs
echo   RPM Dashboard: http://localhost:8004/docs
echo   Patient Backend: http://localhost:8005/docs
echo   Notification Engine: http://localhost:8006/docs
echo.
echo To start Streamlit app, run:
echo   streamlit run streamlit_app\main.py
echo.
pause
