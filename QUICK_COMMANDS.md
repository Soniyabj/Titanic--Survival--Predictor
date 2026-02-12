# ⚡ Quick Command Reference

## 📋 STEP 1: Push to GitHub

```bash
# Navigate to project
cd "c:\Users\RAKSHI\OneDrive\Documents\titanic survival predictor"

# Initialize Git
git init

# Add all files
git add .

# Create commit
git commit -m "Initial commit: Titanic Survival Predictor"

# Connect to GitHub (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/titanic-survival-predictor.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Result**: ✅ Code stored on GitHub

---

## 🌐 STEP 2: Deploy to Streamlit

**Manual Steps** (No commands):
1. Go to: https://share.streamlit.io
2. Sign in with GitHub
3. Click "New app"
4. Fill in:
   - Repository: `YOUR_USERNAME/titanic-survival-predictor`
   - Branch: `main`
   - Main file: `app_professional.py`
5. Click "Deploy"

**Result**: ✅ App goes live

---

## 🔗 STEP 3: Get Public URL

**Automatic** (No commands):
- Wait 2-5 minutes
- Streamlit gives you URL
- Example: `https://titanic-predictor-xyz.streamlit.app`

**Result**: ✅ Share with anyone

---

## 🔄 STEP 4: Update App

```bash
# After making changes to code

# Add changes
git add .

# Commit changes
git commit -m "Update: your description"

# Push to GitHub
git push
```

**Result**: ✅ App auto-updates in 1-2 minutes

---

## 🎯 Complete Flow

```
Local Code → Git → GitHub → Streamlit Cloud → Live URL
```

---

## 📝 Notes

- Replace `YOUR_USERNAME` with your GitHub username
- First time: Use all STEP 1 commands
- Updates: Only use STEP 4 commands
- Streamlit auto-detects GitHub changes

---

## 🆘 Quick Fixes

**Git not installed?**
```
Download: https://git-scm.com/download/win
```

**Need to check Git status?**
```bash
git status
```

**Need to see remote URL?**
```bash
git remote -v
```

**Need to pull latest changes?**
```bash
git pull
```

---

**That's it! Simple and fast!** ⚡
