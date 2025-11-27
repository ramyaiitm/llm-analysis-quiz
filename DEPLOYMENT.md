# LLM Quiz Solver - Remote Deployment Guide

## Quick Deploy Options

### **Option 1: Railway (Easiest)**

1. **Sign up**: Go to https://railway.app and sign up with GitHub
2. **Connect repo**: Click "New Project" → "Deploy from GitHub repo"
3. **Set environment variables**:
   - `OPENAI_API_KEY` = your-api-key
   - `LLM_API_URL` = https://api.openai.com/v1/chat/completions
4. **Deploy**: Railway auto-deploys on push to main
5. **Get URL**: Your endpoint will be `https://your-railway-app.up.railway.app/solve`

### **Option 2: Render.com**

1. **Sign up**: https://render.com
2. **New → Web Service** → Connect GitHub repo
3. **Settings**:
   - Runtime: Docker
   - Build Command: (leave default)
   - Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. **Environment Variables**:
   ```
   OPENAI_API_KEY=your-api-key
   LLM_API_URL=https://api.openai.com/v1/chat/completions
   ```
5. **Deploy** - takes ~2-3 minutes

### **Option 3: Docker Hub → Any Provider**

```bash
# Build locally
docker build -t username/llm-quiz-solver:latest .

# Push to Docker Hub
docker login
docker push username/llm-quiz-solver:latest

# Deploy with environment variables on any cloud provider
# (AWS ECS, Google Cloud Run, Azure Container Instances, etc.)
```

### **Option 4: Heroku**

```bash
# Install Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Create app
heroku create llm-quiz-solver

# Set environment variables
heroku config:set OPENAI_API_KEY="your-api-key" --app llm-quiz-solver
heroku config:set LLM_API_URL="https://api.openai.com/v1/chat/completions" --app llm-quiz-solver

# Deploy
git push heroku main
```

## Testing the Deployed Endpoint

### **1. Health Check**
```bash
curl https://your-deployed-url/docs
```
Should return Swagger UI with API documentation.

### **2. Test POST Request**

Replace `your-deployed-url` with your actual deployment URL:

```bash
curl -X POST https://your-deployed-url/solve \
  -H "Content-Type: application/json" \
  -d '{
    "email": "22f3002140@ds.study.iitm.ac.in",
    "secret": "secret",
    "url": "https://tds-llm-analysis.s-anand.net/demo"
  }'
```

### **3. Using Python**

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

### **4. Expected Response**

Success (200):
```json
{
  "status": "finished",
  "time_seconds": 20.5,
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
        "url": "https://tds-llm-analysis.s-anand.net/demo-scrape?email=...",
        "delay": null
      }
    }
  ]
}
```

Error (400 - bad request):
```json
{
  "detail": "Missing required field: url"
}
```

Error (403 - wrong secret):
```json
{
  "detail": "Incorrect secret"
}
```

## Environment Variables Reference

| Variable | Required | Default | Example |
|----------|----------|---------|---------|
| `OPENAI_API_KEY` | Yes | None | `sk-proj-...` |
| `LLM_API_URL` | No | `https://api.openai.com/v1/chat/completions` | Custom endpoint |

## Deployment Checklist

- [ ] API key is NOT in config.json (use env vars instead)
- [ ] `.gitignore` includes `config.json`
- [ ] Repository is pushed to GitHub
- [ ] Dockerfile builds successfully locally
- [ ] Environment variables are set on deployment platform
- [ ] Health check `/docs` endpoint returns 200
- [ ] Test POST to `/solve` with demo URL
- [ ] Monitor logs for errors (most platforms show real-time logs)

## Monitoring & Debugging

### **View Logs**
- **Railway**: Dashboard → Logs tab
- **Render**: Logs tab in web service
- **Heroku**: `heroku logs --tail`

### **Common Issues**

**502 Bad Gateway**: Application failed to start
- Check: Is Dockerfile valid? `docker build .`
- Check: Are environment variables set?
- Check: Is port 8000 being used?

**429 Too Many Requests**: OpenAI API rate limit
- Use a paid API key with higher limits
- Check: https://platform.openai.com/account/api-keys

**Timeout**: Quiz taking too long
- Default timeout is 180 seconds
- Complex quizzes may need more time
- Check network connectivity from deployment server

## Support

For issues:
1. Check deployment platform logs
2. Test locally with: `uvicorn main:app --host 0.0.0.0 --port 8000`
3. Review `solver.log` for detailed debugging
4. Check OpenAI API status: https://status.openai.com
