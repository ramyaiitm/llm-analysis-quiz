# LLM Quiz Solver - Remote Testing & Deployment Guide

## 🚀 QUICK START (Choose One)

### **A. Railway.app (30 seconds, Recommended)**

1. Visit https://railway.app
2. Click **"New Project"** → **"Deploy from GitHub repo"**
3. Select your repo
4. Go to **Variables tab** and add:
   ```
   OPENAI_API_KEY = sk-proj-your-actual-key
   LLM_API_URL = https://api.openai.com/v1/chat/completions
   ```
5. Click **"Deploy"**
6. Your URL will be: `https://your-project-name.up.railway.app`

**Test it:**
```bash
python test_remote.py https://your-project-name.up.railway.app
```

---

### **B. Render.com (2 minutes)**

1. Visit https://render.com/signup
2. Click **"New +"** → **"Web Service"**
3. Choose **"Public Git repository"** and paste your repo URL
4. Settings:
   - **Name**: llm-quiz-solver
   - **Runtime**: Docker
   - **Build Command**: (leave blank)
   - **Start Command**: (leave blank, uses Dockerfile)
5. Under **Environment**, add:
   ```
   OPENAI_API_KEY = sk-proj-your-actual-key
   LLM_API_URL = https://api.openai.com/v1/chat/completions
   ```
6. Click **"Create Web Service"**
7. Wait for build (2-3 minutes)

**Test it:**
```bash
python test_remote.py https://llm-quiz-solver.onrender.com
```

---

### **C. Heroku (3 minutes)**

```bash
# 1. Install Heroku CLI from https://devcenter.heroku.com/articles/heroku-cli

# 2. Login
heroku login

# 3. Create app
heroku create llm-quiz-solver

# 4. Set environment variables
heroku config:set OPENAI_API_KEY="sk-proj-your-actual-key" --app llm-quiz-solver
heroku config:set LLM_API_URL="https://api.openai.com/v1/chat/completions" --app llm-quiz-solver

# 5. Deploy
git push heroku main

# 6. View logs
heroku logs --tail --app llm-quiz-solver
```

**Test it:**
```bash
python test_remote.py https://llm-quiz-solver.herokuapp.com
```

---

### **D. Google Cloud Run**

```bash
# 1. Install Google Cloud CLI
# https://cloud.google.com/sdk/docs/install

# 2. Authenticate
gcloud auth login

# 3. Build and push
gcloud builds submit --tag gcr.io/YOUR-PROJECT/llm-quiz-solver

# 4. Deploy
gcloud run deploy llm-quiz-solver \
  --image gcr.io/YOUR-PROJECT/llm-quiz-solver \
  --platform managed \
  --region us-central1 \
  --set-env-vars OPENAI_API_KEY="sk-proj-your-actual-key",LLM_API_URL="https://api.openai.com/v1/chat/completions"

# 5. Get URL from output
```

---

## ✅ Testing After Deployment

### **Test 1: Health Check**
```bash
curl https://your-deployed-url/docs
```
Should show API documentation.

### **Test 2: Run Automated Test**
```bash
# From your local machine
python test_remote.py https://your-deployed-url
```

### **Test 3: cURL Request**
```bash
curl -X POST https://your-deployed-url/solve \
  -H "Content-Type: application/json" \
  -d '{
    "email": "22f3002140@ds.study.iitm.ac.in",
    "secret": "secret",
    "url": "https://tds-llm-analysis.s-anand.net/demo"
  }'
```

### **Test 4: Python Test Script**
```python
import requests
import json

url = "https://your-deployed-url/solve"
payload = {
    "email": "22f3002140@ds.study.iitm.ac.in",
    "secret": "secret",
    "url": "https://tds-llm-analysis.s-anand.net/demo"
}

response = requests.post(url, json=payload, timeout=180)
print(json.dumps(response.json(), indent=2))
```

### **Expected Success Response (200)**
```json
{
  "status": "finished",
  "time_seconds": 25.5,
  "steps": [
    {
      "url": "https://tds-llm-analysis.s-anand.net/demo",
      "submit_url": "https://tds-llm-analysis.s-anand.net/submit",
      "submission": {
        "email": "22f3002140@ds.study.iitm.ac.in",
        "secret": "secret",
        "url": "https://tds-llm-analysis.s-anand.net/demo",
        "answer": "REDACTED"
      },
      "submit_response": {
        "correct": true,
        "reason": "",
        "url": "https://...",
        "delay": null
      }
    }
  ]
}
```

---

## 🔐 Security Checklist

- [ ] **API key is NOT in config.json**
- [ ] **API key only in environment variables on cloud platform**
- [ ] **API key never committed to Git** (check `.gitignore` has `config.json`)
- [ ] **Immediately rotate API key if accidentally exposed**
  - Go to https://platform.openai.com/api-keys
  - Delete compromised key
  - Generate new one

---

## 📊 Deployment Platform Comparison

| Platform | Setup Time | Cost | Auto-restart | Logs | Notes |
|----------|-----------|------|--------------|------|-------|
| **Railway** | 30 sec | Free tier | Yes | Real-time | ✅ Easiest |
| **Render** | 2 min | Free tier | Yes | Real-time | Good free tier |
| **Heroku** | 3 min | Paid (no free) | Yes | CLI/Web | Industry standard |
| **Cloud Run** | 5 min | Pay-per-use | Yes | Cloud Logging | Cheap for low usage |

---

## 🐛 Troubleshooting

### **502 Bad Gateway**
```bash
# Check logs on your platform (Rail/Render/Heroku)
# Common causes:
# 1. Missing OPENAI_API_KEY environment variable
# 2. Dockerfile build failed
# 3. Port not set correctly
```

### **Connection Refused**
```bash
# Application not running
# Check:
# - Deployment logs for startup errors
# - Environment variables are set
# - Health check: curl https://your-url/docs
```

### **429 Too Many Requests**
```bash
# OpenAI API rate limit hit
# Solutions:
# 1. Use a paid OpenAI API key
# 2. Increase rate limit on OpenAI account
# 3. Add delays between requests
```

### **Timeout (request > 180 seconds)**
```bash
# Quiz taking too long
# Check:
# - Network from server to tds-llm-analysis.s-anand.net
# - OpenAI API response time
# - Complex quiz logic
```

---

## 📝 Monitoring

### **View Logs by Platform**

**Railway**:
- Dashboard → Your Project → Logs tab (real-time)

**Render**:
- Web Service → Logs tab (real-time)

**Heroku**:
```bash
heroku logs --tail --app llm-quiz-solver
```

**Cloud Run**:
```bash
gcloud run logs read llm-quiz-solver --limit 50 --region us-central1
```

---

## 🔄 CI/CD Setup (GitHub Actions)

The `.github/workflows/deploy.yml` is configured for Railway. To use it:

1. Add secrets to GitHub:
   - `RAILWAY_TOKEN` from https://railway.app/account/tokens
2. Push to main branch
3. Automatic deployment starts

---

## 📞 Need Help?

1. Check deployment platform's dashboard/logs
2. Test locally: `uvicorn main:app --host 0.0.0.0 --port 8000`
3. Review `DEPLOYMENT.md` for detailed options
4. Check OpenAI API status: https://status.openai.com
