@echo off
echo ============================================
echo   Git Initialization
echo ============================================
echo.
echo Initializing Git repository...
git init
echo.
echo Adding all files...
git add .
echo.
echo Creating first commit...
git commit -m "Initial commit: Titanic Survival Predictor"
echo.
echo ============================================
echo   SUCCESS!
echo ============================================
echo.
echo Next steps:
echo 1. Create repository on GitHub
echo 2. Run: git remote add origin YOUR_REPO_URL
echo 3. Run: git push -u origin main
echo.
pause
