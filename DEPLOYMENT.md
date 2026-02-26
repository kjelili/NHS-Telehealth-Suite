# NHS Telehealth Suite - Deployment Guide

## Quick Deployment Options

### Option 1: Streamlit Cloud (Easiest - Recommended)

The Streamlit application is ready for immediate deployment on Streamlit Cloud.

#### Steps:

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

3. **Configure Environment Variables** (in Streamlit Cloud dashboard)
   ```
   CDSS_SERVICE_URL=https://your-cdss-service.com
   VIRTUAL_CONSULTATION_URL=https://your-consultation-service.com
   VIRTUAL_WARD_URL=https://your-ward-service.com
   RPM_DASHBOARD_URL=https://your-rpm-service.com
   PATIENT_APP_BACKEND_URL=https://your-patient-backend.com
   NOTIFICATION_ENGINE_URL=https://your-notification-service.com
   ```

### Option 2: Docker Compose (Local/Staging)

#### Prerequisites:
- Docker Desktop installed
- Docker Compose installed

#### Steps:

1. **Build and start all services**
   ```bash
   docker-compose up -d --build
   ```

2. **Check service status**
   ```bash
   docker-compose ps
   ```

3. **View logs**
   ```bash
   docker-compose logs -f streamlit-app
   ```

4. **Access the application**
   - Streamlit App: http://localhost:8501
   - CDSS Service: http://localhost:8001/docs
   - Virtual Consultation: http://localhost:8002/docs
   - Virtual Ward: http://localhost:8003/docs
   - RPM Dashboard: http://localhost:8004/docs
   - Patient Backend: http://localhost:8005/docs
   - Notification Engine: http://localhost:8006/docs

5. **Stop services**
   ```bash
   docker-compose down
   ```

### Option 3: Kubernetes (Production)

#### Prerequisites:
- Kubernetes cluster (local or cloud)
- kubectl configured
- Helm 3 installed

#### Steps:

1. **Build and push Docker images**
   ```bash
   # Build images
   docker build -t your-registry/nhs-cdss:latest ./services/cdss/
   docker build -t your-registry/nhs-virtual-consultation:latest ./services/virtual-consultation/
   docker build -t your-registry/nhs-virtual-ward:latest ./services/virtual-ward/
   docker build -t your-registry/nhs-rpm-dashboard:latest ./services/rpm-dashboard/
   docker build -t your-registry/nhs-patient-backend:latest ./services/patient-app-backend/
   docker build -t your-registry/nhs-notification-engine:latest ./services/notification-engine/
   docker build -t your-registry/nhs-streamlit:latest ./streamlit_app/

   # Push to registry
   docker push your-registry/nhs-cdss:latest
   docker push your-registry/nhs-virtual-consultation:latest
   docker push your-registry/nhs-virtual-ward:latest
   docker push your-registry/nhs-rpm-dashboard:latest
   docker push your-registry/nhs-patient-backend:latest
   docker push your-registry/nhs-notification-engine:latest
   docker push your-registry/nhs-streamlit:latest
   ```

2. **Update Helm chart values**
   Edit `k8s/helm-charts/*/values.yaml` files with your image registry URLs.

3. **Deploy with Helm**
   ```bash
   helm install cdss k8s/helm-charts/cdss/
   helm install virtual-consultation k8s/helm-charts/virtual-consultation/
   helm install virtual-ward k8s/helm-charts/virtual-ward/
   helm install rpm-dashboard k8s/helm-charts/rpm-dashboard/
   helm install patient-backend k8s/helm-charts/patient-app-backend/
   helm install notification-engine k8s/helm-charts/notification-engine/
   helm install streamlit k8s/helm-charts/streamlit/
   ```

4. **Verify deployment**
   ```bash
   kubectl get pods
   kubectl get services
   ```

## Local Development Setup

### Without Docker

1. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

2. **Install Streamlit app dependencies**
   ```bash
   pip install -r streamlit_app/requirements.txt
   ```

3. **Run Streamlit app**
   ```bash
   streamlit run streamlit_app/main.py
   ```

4. **Run services individually** (in separate terminals)
   ```bash
   # Terminal 1 - CDSS
   cd services/cdss
   pip install -r requirements.txt
   uvicorn src.main:app --reload --port 8001

   # Terminal 2 - Virtual Consultation
   cd services/virtual-consultation
   pip install -r requirements.txt
   uvicorn src.main:app --reload --port 8002

   # ... repeat for other services
   ```

## Environment Configuration

### Create `.env` file

Create a `.env` file in the root directory:

```env
# Service URLs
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

## Troubleshooting

### Service Connection Issues

If services are not connecting:

1. **Check service health**
   ```bash
   curl http://localhost:8001/health
   ```

2. **Verify environment variables**
   - Check `.env` file exists
   - Verify service URLs are correct
   - Ensure services are running

3. **Check Docker logs**
   ```bash
   docker-compose logs [service-name]
   ```

### Port Conflicts

If ports are already in use:

1. **Find process using port**
   ```bash
   # Windows
   netstat -ano | findstr :8501
   
   # Linux/Mac
   lsof -i :8501
   ```

2. **Change ports in docker-compose.yml** or stop conflicting services

### Streamlit Cloud Issues

1. **Check deployment logs** in Streamlit Cloud dashboard
2. **Verify main file path** is `streamlit_app/main.py`
3. **Check requirements.txt** is in `streamlit_app/` directory
4. **Verify environment variables** are set correctly

## Production Checklist

- [ ] All environment variables configured
- [ ] Database connections tested
- [ ] SSL/TLS certificates configured
- [ ] Monitoring and logging set up
- [ ] Backup strategy implemented
- [ ] Security audit completed
- [ ] Load testing performed
- [ ] Documentation updated
- [ ] Team trained on deployment process

## Support

For deployment issues:
1. Check logs: `docker-compose logs` or `kubectl logs [pod-name]`
2. Review documentation in `docs/` directory
3. Open an issue on GitHub
