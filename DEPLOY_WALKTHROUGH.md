# 🚀 DEPLOYMENT WALKTHROUGH - Step by Step

## Choose Your Platform

### ⭐ OPTION 1: Railway (EASIEST - 2 minutes)

**Step 1**: Go to https://railway.app/new and sign up with GitHub

**Step 2**: Click "Deploy from GitHub repo" and authorize

**Step 3**: Select your repository (should show your llm-analysis-quiz repo)

**Step 4**: Railway auto-detects the Dockerfile ✓

**Step 5**: Click "Deploy Now"

**Step 6**: Wait ~1 minute for build to complete (you'll see logs)

**Step 7**: Once deployed, go to **Settings** tab → **Variables**

**Step 8**: Add environment variables:
```
OPENAI_API_KEY = sk-proj-YOUR-ACTUAL-KEY-HERE
LLM_API_URL = https://api.openai.com/v1/chat/completions
```

**Step 9**: Your URL will appear in the Deployments section. It looks like:
```
https://llm-analysis-quiz-production-xxxx.railway.app
```

**Step 10**: Copy the URL and test it:
```bash
# In your terminal
python test_remote.py https://llm-analysis-quiz-production-xxxx.railway.app
```

---

### 🟦 OPTION 2: Render.com (2-3 minutes)

**Step 1**: Go to https://render.com and sign up with GitHub

**Step 2**: Click **"New +"** button

**Step 3**: Select **"Web Service"**

**Step 4**: Select **"Public Git repository"** and paste your repo URL

**Step 5**: Enter settings:
- **Service Name**: `llm-quiz-solver`
- **Runtime**: `Docker`
- **Build Command**: *(leave empty)*
- **Start Command**: *(leave empty, uses Dockerfile)*
- **Auto-deploy**: Enable

**Step 6**: Click **"Advanced"** → **"Environment**"

**Step 7**: Add variables:
```
OPENAI_API_KEY = sk-proj-YOUR-ACTUAL-KEY-HERE
LLM_API_URL = https://api.openai.com/v1/chat/completions
```

**Step 8**: Click **"Create Web Service"** and wait for build (2-3 mins)

**Step 9**: Once "Live" status appears, your URL is shown at top:
```
https://llm-quiz-solver.onrender.com
```

**Step 10**: Test it:
```bash
python test_remote.py https://llm-quiz-solver.onrender.com
```

---

### 💜 OPTION 3: Heroku (3 minutes, needs credit card)

**Step 1**: Install Heroku CLI:
```bash
# Windows: Download from https://devcenter.heroku.com/articles/heroku-cli
# Or use Chocolatey: choco install heroku-cli
```

**Step 2**: Login:
```bash
heroku login
```

**Step 3**: Create app:
```bash
heroku create llm-quiz-solver
```

**Step 4**: Add environment variables:
```bash
heroku config:set OPENAI_API_KEY="sk-proj-YOUR-ACTUAL-KEY-HERE" --app llm-quiz-solver
heroku config:set LLM_API_URL="https://api.openai.com/v1/chat/completions" --app llm-quiz-solver
```

**Step 5**: Deploy:
```bash
git push heroku main
```

**Step 6**: Your URL is `https://llm-quiz-solver.herokuapp.com`

**Step 7**: Test:
```bash
python test_remote.py https://llm-quiz-solver.herokuapp.com
```

---

## ✅ Testing Your Deployment

### **Test 1: Simple Health Check**
```bash
# Should return API documentation (200 status)
curl https://your-deployed-url/docs
```

### **Test 2: Test Demo Quiz**
```bash
# This will actually run through the demo quiz
python test_remote.py https://your-deployed-url
```

### **Test 3: Manual cURL**
```bash
curl -X POST https://your-deployed-url/solve \
  -H "Content-Type: application/json" \
  -d '{
    "email": "22f3002140@ds.study.iitm.ac.in",
    "secret": "secret",
    "url": "https://tds-llm-analysis.s-anand.net/demo"
  }'
```

### **Test 4: Test Wrong Secret (should get 403)**
```bash
curl -X POST https://your-deployed-url/solve \
  -H "Content-Type: application/json" \
  -d '{
    "email": "22f3002140@ds.study.iitm.ac.in",
    "secret": "wrong",
    "url": "https://tds-llm-analysis.s-anand.net/demo"
  }'
```

Should return:
```json
{"detail": "Incorrect secret"}
```

### **Test 5: Test Missing Field (should get 400)**
```bash
curl -X POST https://your-deployed-url/solve \
  -H "Content-Type: application/json" \
  -d '{
    "email": "22f3002140@ds.study.iitm.ac.in"
  }'
```

Should return error about missing "secret" and "url" fields.

---

## 🔄 Updating Your Deployment

### **After code changes:**

**Railway/Render**: Automatic - just push to main branch
```bash
git add .
git commit -m "fix: update logic"
git push
# Deployment starts automatically
```

**Heroku**: 
```bash
git push heroku main
# Redeploys automatically
```

---

## 📊 Expected Test Output

When you run `python test_remote.py https://your-url`, you should see:

```
Testing endpoint: https://your-url/solve
Email: 22f3002140@ds.study.iitm.ac.in
Secret: secret
Quiz URL: https://tds-llm-analysis.s-anand.net/demo
--------------------------------------------------------------------------------
Sending request...
Response Status: 200
Response Time: 25.43 seconds
--------------------------------------------------------------------------------
Response Body:
{
  "status": "finished",
  "time_seconds": 25.43,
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
        "url": "https://tds-llm-analysis.s-anand.net/demo-scrape?...",
        "delay": null
      }
    }
  ]
}
--------------------------------------------------------------------------------
✓ SUCCESS: Completed 1 quiz step(s)
  Step 1: correct=True, reason=
```

---

## 🚨 If Tests Fail

### **502 Bad Gateway**
1. Check deployment platform logs
2. Look for OPENAI_API_KEY error
3. Verify environment variables are set
4. Restart the service

### **Connection Timeout**
1. Verify your URL is correct
2. Check deployment status is "Live" or "Running"
3. Wait a bit longer for first request (cold start)

### **429 Rate Limited**
1. Your OpenAI API key has usage limits
2. Go to https://platform.openai.com/account/api-keys
3. Check your API usage and limits
4. Consider upgrading your plan

### **500 Server Error**
1. Check deployment logs in the platform
2. Look for import errors or missing dependencies
3. Verify all files were deployed (check Dockerfile)

---

## 📝 Next Steps After Deployment

1. **Share your endpoint URL** with whoever needs it
2. **Monitor logs** for any issues
3. **Check billing** on OpenAI and your platform
4. **Update the Google Form** with:
   - Your deployed endpoint URL
   - Your email
   - Your secret
   - System and user prompts

---

## 💡 Tips

- **Don't hardcode API keys** - always use environment variables
- **Rotate keys** if accidentally exposed
- **Monitor costs** - especially OpenAI API usage
- **Save logs** from test runs for debugging
- **Test after any code changes** before submitting

Congratulations! Your app is now deployed! 🎉
