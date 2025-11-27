#!/usr/bin/env bash
# Pre-Deployment Verification Script
# Run this before deploying to verify everything is ready

echo "🔍 Pre-Deployment Verification"
echo "================================"
echo ""

# Check files exist
echo "✓ Checking required files..."
required_files=(
    "main.py"
    "solver.py"
    "llm_client.py"
    "requirements.txt"
    "Dockerfile"
    "config.json.example"
    ".gitignore"
    "LICENSE"
)

missing=0
for file in "${required_files[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✓ $file"
    else
        echo "  ✗ $file MISSING"
        missing=$((missing + 1))
    fi
done

if [ $missing -gt 0 ]; then
    echo ""
    echo "❌ $missing required files missing. Cannot deploy."
    exit 1
fi

echo ""
echo "✓ Checking config.json..."
if [ -f "config.json" ] && grep -q "sk-proj-" config.json; then
    echo "  ⚠️  WARNING: API key found in config.json!"
    echo "  ⚠️  This will be exposed if committed to Git!"
    echo "  ⚠️  config.json should be in .gitignore"
fi

echo ""
echo "✓ Checking .gitignore..."
if grep -q "config.json" .gitignore; then
    echo "  ✓ config.json is in .gitignore"
else
    echo "  ✗ config.json is NOT in .gitignore - RISK!"
fi

if grep -q ".env" .gitignore; then
    echo "  ✓ .env is in .gitignore"
else
    echo "  ✗ .env is NOT in .gitignore - RISK!"
fi

echo ""
echo "✓ Checking Dockerfile..."
if [ -f "Dockerfile" ]; then
    if grep -q "uvicorn" Dockerfile; then
        echo "  ✓ Dockerfile has uvicorn startup"
    else
        echo "  ⚠️  Warning: Dockerfile might not start correctly"
    fi
    if grep -q "playwright" Dockerfile; then
        echo "  ✓ Dockerfile installs Playwright"
    else
        echo "  ✗ Dockerfile missing Playwright installation"
    fi
fi

echo ""
echo "✓ Checking requirements.txt..."
required_packages=(
    "fastapi"
    "uvicorn"
    "playwright"
    "requests"
)

for package in "${required_packages[@]}"; do
    if grep -q "$package" requirements.txt; then
        echo "  ✓ $package found"
    else
        echo "  ✗ $package NOT found"
    fi
done

echo ""
echo "✓ Checking Git..."
if git rev-parse --is-inside-work-tree > /dev/null 2>&1; then
    echo "  ✓ Inside a Git repository"
    
    uncommitted=$(git status --porcelain | wc -l)
    if [ $uncommitted -gt 0 ]; then
        echo "  ⚠️  WARNING: $uncommitted uncommitted changes"
        echo "     Commit before deploying:"
        echo "     git add ."
        echo "     git commit -m 'prepare for deployment'"
        echo "     git push"
    else
        echo "  ✓ All changes committed"
    fi
else
    echo "  ✗ Not in a Git repository"
fi

echo ""
echo "================================"
echo "✅ Pre-Deployment Check Complete!"
echo ""
echo "📋 Next Steps:"
echo ""
echo "1. If not already done, commit your code:"
echo "   git add ."
echo "   git commit -m 'Prepare for remote deployment'"
echo "   git push"
echo ""
echo "2. Choose a platform and deploy:"
echo "   - Railway (30 sec): https://railway.app"
echo "   - Render (2 min): https://render.com"
echo "   - Heroku (3 min): https://heroku.com"
echo ""
echo "3. Set environment variables on your platform:"
echo "   - OPENAI_API_KEY = your-api-key"
echo "   - LLM_API_URL = https://api.openai.com/v1/chat/completions"
echo ""
echo "4. Test your deployment:"
echo "   python test_remote.py https://your-deployed-url"
echo ""
echo "5. Check documentation:"
echo "   - QUICK_REFERENCE.md (2 min read)"
echo "   - DEPLOY_WALKTHROUGH.md (step-by-step)"
echo "   - REMOTE_TESTING.md (comprehensive)"
echo ""
