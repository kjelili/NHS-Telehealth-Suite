# Quick Start Guide - NHS Telehealth Suite

## 🚀 Get Started in 5 Minutes

### For Streamlit Cloud Deployment

1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Ready for deployment"
   git push
   ```

2. **Deploy on Streamlit Cloud**
   - Visit: https://share.streamlit.io
   - Connect GitHub repository
   - Set main file: `streamlit_app/main.py`
   - Deploy!

### For Local Testing

1. **Install dependencies**
   ```bash
   pip install -r streamlit_app/requirements.txt
   ```

2. **Run Streamlit app**
   ```bash
   streamlit run streamlit_app/main.py
   ```

3. **Open browser**
   - Navigate to: http://localhost:8501

### For Full Stack (Services + App)

**Using Docker Compose:**
```bash
docker-compose up -d
```

**Or manually:**
```bash
# Windows
run_services.bat

# Linux/Mac
./run_services.sh

# Then in another terminal
streamlit run streamlit_app/main.py
```

## 📋 What You Get

- ✅ Unified Streamlit dashboard
- ✅ 6 microservices (FastAPI)
- ✅ Docker support
- ✅ Kubernetes ready
- ✅ Production-ready configuration

## 🔗 Service URLs (when running locally)

- **Streamlit App**: http://localhost:8501
- **CDSS API**: http://localhost:8001/docs
- **Virtual Consultation API**: http://localhost:8002/docs
- **Virtual Ward API**: http://localhost:8003/docs
- **RPM Dashboard API**: http://localhost:8004/docs
- **Patient Backend API**: http://localhost:8005/docs
- **Notification Engine API**: http://localhost:8006/docs

## 📚 Next Steps

- Read [README.md](README.md) for full documentation
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for deployment options
- Review [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for system design
- See [docs/BUILD_STRATEGY.md](docs/BUILD_STRATEGY.md) for build process

## ❓ Need Help?

- Check service logs: `docker-compose logs [service-name]`
- Verify services are running: `docker-compose ps`
- Review environment variables in `.env` file
