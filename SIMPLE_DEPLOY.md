# 🚀 Deploy to GitHub - Simple Steps

## Step 1: Open Terminal/Command Prompt
Navigate to your project folder:
```bash
cd "c:\Users\RAKSHI\OneDrive\Documents\titanic survival predictor"
```

## Step 2: Initialize Git
```bash
git init
git add .
git commit -m "Initial commit"
```

## Step 3: Create GitHub Repository
1. Open browser → https://github.com
2. Click green "New" button (top right)
3. Repository name: `titanic-survival-predictor`
4. Keep it Public
5. DON'T check "Add README"
6. Click "Create repository"

## Step 4: Connect to GitHub
Replace `YOUR_USERNAME` with your GitHub username:
```bash
git remote add origin https://github.com/YOUR_USERNAME/titanic-survival-predictor.git
git branch -M main
git push -u origin main
```

## Step 5: Deploy to Streamlit Cloud
1. Go to: https://share.streamlit.io
2. Click "Sign in" → Use GitHub account
3. Click "New app"
4. Fill in:
   - Repository: `YOUR_USERNAME/titanic-survival-predictor`
   - Branch: `main`
   - Main file path: `app_professional.py`
5. Click "Deploy"

## Step 6: Wait & Share
- Wait 2-5 minutes for deployment
- You'll get a URL like: `https://titanic-predictor-xyz.streamlit.app`
- Share this URL with anyone!

## Files Ready for Deployment ✅
- ✅ app_professional.py (main app)
- ✅ requirements.txt (dependencies)
- ✅ .gitignore (ignore files)
- ✅ .streamlit/config.toml (theme)
- ✅ data/ (dataset)
- ✅ model/ (ML models)
- ✅ README.md (documentation)

## That's It! 🎉
Your app is now live on the internet!
