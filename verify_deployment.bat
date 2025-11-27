@echo off
REM Pre-Deployment Verification Script for Windows
REM Run this before deploying to verify everything is ready

echo.
echo 🔍 Pre-Deployment Verification
echo ================================
echo.

setlocal enabledelayedexpansion
set missing=0

echo ✓ Checking required files...
for %%F in (main.py solver.py llm_client.py requirements.txt Dockerfile config.json.example .gitignore LICENSE) do (
    if exist %%F (
        echo   ✓ %%F
    ) else (
        echo   ✗ %%F MISSING
        set /a missing=!missing!+1
    )
)

if !missing! gtr 0 (
    echo.
    echo ❌ !missing! required files missing. Cannot deploy.
    exit /b 1
)

echo.
echo ✓ Checking config.json...
if exist config.json (
    findstr /M "sk-proj-" config.json >nul
    if !errorlevel! equ 0 (
        echo   ⚠️  WARNING: API key found in config.json!
        echo   ⚠️  This will be exposed if committed to Git!
    )
)

echo.
echo ✓ Checking .gitignore...
findstr /M "config.json" .gitignore >nul
if !errorlevel! equ 0 (
    echo   ✓ config.json is in .gitignore
) else (
    echo   ✗ config.json is NOT in .gitignore - RISK!
)

findstr /M "\.env" .gitignore >nul
if !errorlevel! equ 0 (
    echo   ✓ .env is in .gitignore
) else (
    echo   ✗ .env is NOT in .gitignore - RISK!
)

echo.
echo ✓ Checking Dockerfile...
if exist Dockerfile (
    findstr /M "uvicorn" Dockerfile >nul
    if !errorlevel! equ 0 (
        echo   ✓ Dockerfile has uvicorn startup
    ) else (
        echo   ⚠️  Warning: Dockerfile might not start correctly
    )
    
    findstr /M "playwright" Dockerfile >nul
    if !errorlevel! equ 0 (
        echo   ✓ Dockerfile installs Playwright
    ) else (
        echo   ✗ Dockerfile missing Playwright installation
    )
)

echo.
echo ✓ Checking requirements.txt...
for %%P in (fastapi uvicorn playwright requests) do (
    findstr /M "%%P" requirements.txt >nul
    if !errorlevel! equ 0 (
        echo   ✓ %%P found
    ) else (
        echo   ✗ %%P NOT found
    )
)

echo.
echo ✓ Checking Git...
git rev-parse --is-inside-work-tree >nul 2>&1
if !errorlevel! equ 0 (
    echo   ✓ Inside a Git repository
    
    REM Check for uncommitted changes
    git status --porcelain >temp_git_status.txt
    for /f %%A in ('find /c /v "" ^< temp_git_status.txt') do (
        set count=%%A
    )
    del temp_git_status.txt
    
    if !count! gtr 0 (
        echo   ⚠️  WARNING: !count! uncommitted changes
        echo      Commit before deploying:
        echo      git add .
        echo      git commit -m "prepare for deployment"
        echo      git push
    ) else (
        echo   ✓ All changes committed
    )
) else (
    echo   ✗ Not in a Git repository
)

echo.
echo ================================
echo ✅ Pre-Deployment Check Complete!
echo.
echo 📋 Next Steps:
echo.
echo 1. If not already done, commit your code:
echo    git add .
echo    git commit -m "Prepare for remote deployment"
echo    git push
echo.
echo 2. Choose a platform and deploy:
echo    - Railway (30 sec): https://railway.app
echo    - Render (2 min): https://render.com
echo    - Heroku (3 min): https://heroku.com
echo.
echo 3. Set environment variables on your platform:
echo    - OPENAI_API_KEY = your-api-key
echo    - LLM_API_URL = https://api.openai.com/v1/chat/completions
echo.
echo 4. Test your deployment:
echo    python test_remote.py https://your-deployed-url
echo.
echo 5. Check documentation:
echo    - QUICK_REFERENCE.md (2 min read)
echo    - DEPLOY_WALKTHROUGH.md (step-by-step)
echo    - REMOTE_TESTING.md (comprehensive)
echo.
pause
