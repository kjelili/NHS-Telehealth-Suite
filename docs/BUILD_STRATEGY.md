# NHS Telehealth Suite - Build & Deployment Strategy

## Build Strategy Overview

This document outlines the comprehensive build and deployment strategy for the NHS Telehealth Suite, ensuring a smooth path from development to production.

## Development Workflow

### 1. Local Development Setup

**Prerequisites**:
- Python 3.9+
- Docker Desktop (optional)
- Git

**Setup Steps**:
```bash
# Clone repository
git clone <repo-url>
cd NHS_Telehealth_Suite

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install Streamlit app dependencies
pip install -r streamlit_app/requirements.txt

# Install service dependencies (for local testing)
cd services/cdss && pip install -r requirements.txt
cd ../virtual-consultation && pip install -r requirements.txt
# ... repeat for other services
```

### 2. Development Best Practices

- **Code Standards**: Follow PEP 8 for Python code
- **Type Hints**: Use type hints for better code documentation
- **Testing**: Write unit tests for all services
- **Documentation**: Keep API documentation updated
- **Version Control**: Use semantic versioning (SemVer)

## Build Process

### Service Builds

Each service has its own Dockerfile for containerization:

```dockerfile
# Example structure
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Build Commands

```bash
# Build all services
docker-compose build

# Build specific service
docker build -t nhs-cdss:latest ./services/cdss/
docker build -t nhs-virtual-consultation:latest ./services/virtual-consultation/
docker build -t nhs-virtual-ward:latest ./services/virtual-ward/
docker build -t nhs-rpm-dashboard:latest ./services/rpm-dashboard/
docker build -t nhs-patient-backend:latest ./services/patient-app-backend/
docker build -t nhs-notification-engine:latest ./services/notification-engine/
```

## Deployment Strategies

### Strategy 1: Streamlit Cloud (Recommended for Web App)

**Advantages**:
- Zero infrastructure management
- Automatic HTTPS
- Easy GitHub integration
- Free tier available

**Steps**:
1. Push code to GitHub repository
2. Connect to Streamlit Cloud
3. Configure:
   - Main file: `streamlit_app/main.py`
   - Python version: 3.9
   - Dependencies: `streamlit_app/requirements.txt`
4. Set environment variables in Streamlit Cloud dashboard
5. Deploy!

**Configuration File**: `.streamlit/config.toml` (included in repo)

### Strategy 2: Docker Compose (Local/Staging)

**Use Case**: Local development, testing, or small-scale deployment

**docker-compose.yml**:
```yaml
version: '3.8'
services:
  cdss:
    build: ./services/cdss
    ports:
      - "8001:8000"
  
  virtual-consultation:
    build: ./services/virtual-consultation
    ports:
      - "8002:8000"
  
  # ... other services
  
  streamlit-app:
    build: ./streamlit_app
    ports:
      - "8501:8501"
    depends_on:
      - cdss
      - virtual-consultation
      # ... other services
```

**Deploy**:
```bash
docker-compose up -d
```

### Strategy 3: Kubernetes (Production)

**Use Case**: Production deployment with high availability

**Deployment Steps**:

1. **Build and Push Images**:
```bash
# Tag images
docker tag nhs-cdss:latest registry.example.com/nhs-cdss:v1.0.0
docker tag nhs-streamlit:latest registry.example.com/nhs-streamlit:v1.0.0

# Push to registry
docker push registry.example.com/nhs-cdss:v1.0.0
docker push registry.example.com/nhs-streamlit:v1.0.0
```

2. **Deploy with Helm**:
```bash
# Update values.yaml with image tags
helm install cdss k8s/helm-charts/cdss/ -f k8s/helm-charts/cdss/values.yaml
helm install streamlit k8s/helm-charts/streamlit/ -f k8s/helm-charts/streamlit/values.yaml
```

3. **Verify Deployment**:
```bash
kubectl get pods
kubectl get services
```

## CI/CD Pipeline

### GitHub Actions Workflow

**`.github/workflows/deploy.yml`**:
```yaml
name: Deploy NHS Telehealth Suite

on:
  push:
    branches: [main]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Build Docker images
        run: |
          docker-compose build
      - name: Run tests
        run: |
          pytest tests/
      - name: Push to registry
        run: |
          # Push images to container registry
```

### Deployment Pipeline Stages

1. **Build**: Compile and package services
2. **Test**: Run unit and integration tests
3. **Security Scan**: Vulnerability scanning
4. **Deploy to Staging**: Automatic deployment
5. **Integration Tests**: End-to-end testing
6. **Deploy to Production**: Manual approval required

## Environment Configuration

### Environment Variables

**Development** (`.env.development`):
```env
ENVIRONMENT=development
DEBUG=true
LOG_LEVEL=DEBUG
```

**Production** (`.env.production`):
```env
ENVIRONMENT=production
DEBUG=false
LOG_LEVEL=INFO
```

### Configuration Management

- Use environment variables for configuration
- Never commit secrets to repository
- Use secrets management (AWS Secrets Manager, HashiCorp Vault)
- Separate configs for dev/staging/prod

## Versioning Strategy

### Semantic Versioning

- **MAJOR**: Breaking changes
- **MINOR**: New features, backward compatible
- **PATCH**: Bug fixes, backward compatible

### Tagging

```bash
# Tag release
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0
```

## Rollback Strategy

### Kubernetes Rollback

```bash
# Rollback to previous version
kubectl rollout undo deployment/nhs-cdss
kubectl rollout undo deployment/nhs-streamlit
```

### Docker Compose Rollback

```bash
# Use previous docker-compose file
docker-compose -f docker-compose.previous.yml up -d
```

## Monitoring & Health Checks

### Health Check Endpoints

Each service should implement:
- `/health` - Basic health check
- `/ready` - Readiness probe
- `/metrics` - Prometheus metrics

### Monitoring Setup

1. **Prometheus**: Metrics collection
2. **Grafana**: Visualization and dashboards
3. **AlertManager**: Alert management
4. **ELK Stack**: Log aggregation

## Security Considerations

### Build Security

- Scan Docker images for vulnerabilities
- Use minimal base images
- Keep dependencies updated
- Implement security policies

### Deployment Security

- Use secrets management
- Enable TLS/SSL everywhere
- Implement network policies
- Regular security audits

## Performance Optimization

### Build Optimization

- Multi-stage Docker builds
- Layer caching
- Dependency optimization

### Runtime Optimization

- Resource limits in Kubernetes
- Auto-scaling configuration
- Caching strategies
- Database query optimization

## Troubleshooting

### Common Issues

1. **Port Conflicts**: Ensure ports are available
2. **Dependency Issues**: Check Python version compatibility
3. **Service Communication**: Verify network connectivity
4. **Resource Limits**: Check CPU/memory constraints

### Debug Commands

```bash
# Check service logs
docker-compose logs -f [service-name]
kubectl logs [pod-name]

# Check service status
docker-compose ps
kubectl get pods

# Test service endpoints
curl http://localhost:8001/health
```

## Next Steps

1. Set up CI/CD pipeline
2. Configure monitoring and alerting
3. Implement backup and disaster recovery
4. Performance testing and optimization
5. Security audit and penetration testing
