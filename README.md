# NHS Telehealth Suite

A comprehensive telehealth platform for the NHS, providing integrated services for remote patient monitoring, virtual consultations, clinical decision support, and virtual ward management.

## 🏗️ Architecture Overview

The NHS Telehealth Suite is built as a microservices architecture with the following components:

### Core Services

1. **CDSS (Clinical Decision Support System)**
   - Provides evidence-based clinical recommendations
   - Supports healthcare professionals in decision-making
   - Integrates with patient data for personalized insights

2. **Virtual Consultation**
   - Enables remote video/audio consultations between patients and healthcare providers
   - Supports appointment scheduling and management
   - Includes secure communication channels

3. **Virtual Ward**
   - Manages remote patient monitoring and care
   - Tracks patient vitals and health metrics
   - Enables care team coordination

4. **RPM Dashboard (Remote Patient Monitoring)**
   - Real-time monitoring of patient health data
   - Visual analytics and reporting
   - Alert management for critical health events

5. **Patient App Backend**
   - RESTful API for patient-facing applications
   - Patient data management
   - Authentication and authorization

6. **Notification Engine**
   - Multi-channel notification delivery (SMS, Email, Push)
   - Appointment reminders
   - Health alerts and updates

### Technology Stack

- **Backend Services**: FastAPI (Python)
- **Web Interface**: Streamlit
- **Containerization**: Docker
- **Orchestration**: Kubernetes with Helm Charts
- **Language**: Python 3.9+

## 📁 Project Structure

```
NHS_Telehealth_Suite/
├── services/                    # Microservices
│   ├── cdss/                   # Clinical Decision Support System
│   ├── virtual-consultation/   # Virtual consultation service
│   ├── virtual-ward/           # Virtual ward management
│   ├── rpm-dashboard/          # Remote patient monitoring
│   ├── patient-app-backend/    # Patient API backend
│   └── notification-engine/    # Notification service
├── k8s/                        # Kubernetes configurations
│   └── helm-charts/           # Helm charts for each service
├── streamlit_app/              # Streamlit web application
└── docs/                       # Documentation
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- Docker (for containerized deployment)
- Kubernetes cluster (for production deployment)

### Option 1: Streamlit Cloud Deployment (Recommended)

The easiest way to deploy is using Streamlit Cloud:

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set main file path: `streamlit_app/main.py`
   - Click "Deploy"

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions.

### Option 2: Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd NHS_Telehealth_Suite
   ```

2. **Set up Python environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r streamlit_app/requirements.txt
   ```

4. **Run services** (choose one method):
   
   **Method A: Using Docker Compose** (Recommended)
   ```bash
   docker-compose up -d
   ```
   
   **Method B: Run services individually**
   ```bash
   # On Windows
   run_services.bat
   
   # On Linux/Mac
   chmod +x run_services.sh
   ./run_services.sh
   ```

5. **Run Streamlit application**
   ```bash
   streamlit run streamlit_app/main.py
   ```

6. **Access the application**
   - Streamlit App: `http://localhost:8501`
   - Service APIs: See individual service docs at `http://localhost:800X/docs`

### Running Individual Services

Each service can be run independently:

```bash
# Example: Run CDSS service
cd services/cdss
pip install -r requirements.txt
uvicorn src.main:app --reload --port 8001
```

## 🐳 Docker Deployment

### Build Services

```bash
# Build all services
docker-compose build

# Or build individual service
cd services/cdss
docker build -t nhs-cdss:latest .
```

### Run with Docker Compose

```bash
docker-compose up -d
```

## ☸️ Kubernetes Deployment

### Using Helm Charts

```bash
# Install all services
helm install cdss k8s/helm-charts/cdss/
helm install virtual-consultation k8s/helm-charts/virtual-consultation/
helm install virtual-ward k8s/helm-charts/virtual-ward/
helm install rpm-dashboard k8s/helm-charts/rpm-dashboard/
helm install patient-app-backend k8s/helm-charts/patient-app-backend/
helm install notification-engine k8s/helm-charts/notification-engine/
```

### Streamlit Cloud Deployment

The Streamlit application is ready for deployment on Streamlit Cloud:

1. Push your code to GitHub
2. Connect your repository to Streamlit Cloud
3. Set the main file path to `streamlit_app/main.py`
4. Deploy!

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
# Service URLs (for local development)
CDSS_SERVICE_URL=http://localhost:8001
VIRTUAL_CONSULTATION_URL=http://localhost:8002
VIRTUAL_WARD_URL=http://localhost:8003
RPM_DASHBOARD_URL=http://localhost:8004
PATIENT_APP_BACKEND_URL=http://localhost:8005
NOTIFICATION_ENGINE_URL=http://localhost:8006

# Database (if applicable)
DATABASE_URL=postgresql://user:password@localhost:5432/nhs_telehealth

# API Keys
API_KEY=your-api-key-here
```

## 📊 Features

### Streamlit Dashboard

- **Unified Interface**: Single dashboard for all telehealth services
- **Real-time Monitoring**: Live updates from all services
- **Patient Management**: View and manage patient records
- **Consultation Scheduling**: Book and manage virtual consultations
- **Clinical Insights**: Access CDSS recommendations
- **Notifications**: View and manage notifications
- **Analytics**: Health metrics and reporting

## 🧪 Testing

```bash
# Run tests for all services
pytest tests/

# Run tests for specific service
pytest tests/test_cdss.py
```

## 📝 API Documentation

Once services are running, API documentation is available at:
- CDSS: `http://localhost:8001/docs`
- Virtual Consultation: `http://localhost:8002/docs`
- Virtual Ward: `http://localhost:8003/docs`
- RPM Dashboard: `http://localhost:8004/docs`
- Patient App Backend: `http://localhost:8005/docs`
- Notification Engine: `http://localhost:8006/docs`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support, please open an issue in the GitHub repository or contact the development team.

## 🔐 Security

- All services use secure authentication
- Data encryption in transit and at rest
- GDPR compliant data handling
- Regular security audits

## 📈 Roadmap

- [ ] Enhanced AI/ML capabilities for CDSS
- [ ] Mobile application integration
- [ ] Advanced analytics and reporting
- [ ] Multi-language support
- [ ] Integration with NHS systems
