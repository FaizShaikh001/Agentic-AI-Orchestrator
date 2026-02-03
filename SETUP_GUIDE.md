# SETUP_GUIDE.md

# 🚀 Complete Setup Guide - Agentic AI Task Orchestration System

## 📋 Prerequisites Checklist

- [ ] Python 3.11 or higher installed
- [ ] Docker and Docker Compose installed (optional but recommended)
- [ ] OpenAI API account and API key
- [ ] Pinecone account and API key
- [ ] Git installed
- [ ] 8GB+ RAM recommended

## 🔑 Getting API Keys

### OpenAI API Key

1. Go to https://platform.openai.com/
2. Sign up or log in
3. Navigate to API Keys section
4. Click "Create new secret key"
5. Copy and save the key (starts with `sk-`)

### Pinecone API Key

1. Go to https://www.pinecone.io/
2. Sign up for free tier
3. Create a new project
4. Go to API Keys section
5. Copy your API key and environment

## 📦 Installation Steps

### Option 1: Docker Setup (Recommended)

```bash
# 1. Clone repository
git clone https://github.com/yourusername/agentic-ai-orchestration.git
cd agentic-ai-orchestration

# 2. Create environment file
cp .env.example .env

# 3. Edit .env with your API keys
nano .env  # or use any text editor

# 4. Build and run with Docker
docker-compose up --build

# 5. Access the application
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Option 2: Manual Setup

```bash
# 1. Clone repository
git clone https://github.com/yourusername/agentic-ai-orchestration.git
cd agentic-ai-orchestration

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# 4. Install dependencies
cd backend
pip install -r requirements.txt

# 5. Create environment file
cp .env.example .env

# 6. Edit .env with your API keys
nano .env

# 7. Run the application
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## ⚙️ Environment Configuration

Edit your `.env` file:

```bash
# OpenAI Configuration
OPENAI_API_KEY=sk-your-actual-openai-key-here
LLM_MODEL=gpt-4
EMBEDDING_MODEL=text-embedding-3-small

# Pinecone Configuration
PINECONE_API_KEY=your-pinecone-api-key-here
PINECONE_INDEX=agentic-ai-memory
PINECONE_ENVIRONMENT=us-east-1

# API Configuration
CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]
MAX_RETRIES=3
TIMEOUT_SECONDS=300

# Logging
LOG_LEVEL=INFO
```

## 🧪 Testing the Installation

### Test 1: Health Check

```bash
curl http://localhost:8000/
```

Expected response:
```json
{
  "service": "Agentic AI Task Orchestration System",
  "status": "operational",
  "version": "1.0.0",
  "agents": ["planner", "researcher", "writer", "reviewer"]
}
```

### Test 2: Execute Sample Task

```bash
curl -X POST http://localhost:8000/api/tasks/execute \
  -H "Content-Type: application/json" \
  -d '{
    "task_description": "Write a brief overview of artificial intelligence",
    "context": {"length": "short"}
  }'
```

### Test 3: Check Task Result

```bash
# Use the task_id from previous response
curl http://localhost:8000/api/tasks/{task_id}
```

### Test 4: Run Python Tests

```bash
cd backend
pytest tests/ -v
```

## 📁 Project Structure Explanation

```
agentic-ai-orchestration/
│
├── backend/                          # FastAPI backend
│   ├── agents/                       # Agent implementations
│   │   ├── orchestrator.py           # LangGraph coordination
│   │   ├── planner.py                # Task decomposition
│   │   ├── researcher.py             # Information gathering
│   │   ├── writer.py                 # Content generation
│   │   └── reviewer.py               # Quality assessment
│   │
│   ├── memory/                       # Vector memory
│   │   └── vector_store.py           # Pinecone integration
│   │
│   ├── main.py                       # FastAPI app entry point
│   ├── config.py                     # Configuration management
│   ├── requirements.txt              # Python dependencies
│   └── Dockerfile                    # Docker image definition
│
├── tests/                            # Test suite
│   ├── test_orchestrator.py
│   ├── test_agents.py
│   └── test_memory.py
│
├── .env.example                      # Environment template
├── .gitignore                        # Git ignore rules
├── docker-compose.yml                # Docker orchestration
└── README.md                         # Documentation
```

## 🐛 Troubleshooting

### Issue: "Module not found" errors

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: Pinecone connection fails

**Solution:**
1. Verify API key is correct in `.env`
2. Check Pinecone environment matches your region
3. Ensure index name doesn't conflict with existing indexes

```python
# Test Pinecone connection
from pinecone import Pinecone
import os

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
print(pc.list_indexes())
```

### Issue: OpenAI API errors

**Solution:**
1. Verify API key is valid
2. Check account has credits
3. Ensure model name is correct (gpt-4 vs gpt-3.5-turbo)

### Issue: Docker container won't start

**Solution:**
```bash
# Check Docker logs
docker-compose logs -f backend

# Rebuild without cache
docker-compose build --no-cache

# Remove old containers
docker-compose down -v
docker-compose up --build
```

### Issue: Port 8000 already in use

**Solution:**
```bash
# Find process using port 8000
lsof -i :8000  # Mac/Linux
netstat -ano | findstr :8000  # Windows

# Kill the process or change port in docker-compose.yml
```

## 🚀 Quick Start Commands Cheat Sheet

```bash
# Start application
docker-compose up -d

# View logs
docker-compose logs -f

# Stop application
docker-compose down

# Restart backend only
docker-compose restart backend

# Execute tests
docker-compose exec backend pytest tests/

# Access backend shell
docker-compose exec backend /bin/bash

# View API documentation
open http://localhost:8000/docs
```

## 📊 Monitoring and Logs

### View Real-time Logs
```bash
docker-compose logs -f backend
```

### Check Metrics
```bash
curl http://localhost:8000/api/metrics
```

### Health Monitoring
```bash
# Continuous health check
watch -n 5 'curl -s http://localhost:8000/ | jq'
```

## 🔒 Security Best Practices

1. **Never commit `.env` file** - Already in `.gitignore`
2. **Rotate API keys regularly**
3. **Use environment-specific configurations**
4. **Enable HTTPS in production**
5. **Implement rate limiting** (add to main.py)
6. **Use secrets management** (AWS Secrets Manager, HashiCorp Vault)

## 🌐 Deployment to Production

### AWS ECS Deployment

```bash
# Build and tag
docker build -t agentic-ai-backend:latest ./backend

# Push to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com
docker tag agentic-ai-backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/agentic-ai:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/agentic-ai:latest
```

### Heroku Deployment

```bash
heroku login
heroku create agentic-ai-orchestration
heroku config:set OPENAI_API_KEY=your_key
heroku config:set PINECONE_API_KEY=your_key
git push heroku main
```

## 📈 Performance Optimization

1. **Enable caching**
2. **Use connection pooling**
3. **Implement request queuing**
4. **Monitor memory usage**
5. **Scale horizontally** with Docker Swarm or Kubernetes

## 🎓 Next Steps

1. ✅ Complete installation
2. ✅ Run test suite
3. ✅ Execute sample tasks
4. 📖 Read API documentation
5. 🔧 Customize agents for your use case
6. 🚀 Deploy to production
7. 📊 Set up monitoring and alerting

## 💬 Support

- **GitHub Issues**: Report bugs and request features
- **Documentation**: Check README.md and API docs
- **Community**: Join our Discord/Slack channel

---

**Happy orchestrating! 🤖✨**
