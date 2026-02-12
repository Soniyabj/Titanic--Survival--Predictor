# 🚀 GitHub Deployment Guide

## Step 1: Initialize Git Repository

Open terminal in your project folder and run:

```bash
git init
git add .
git commit -m "Initial commit: Titanic Survival Predictor"
```

## Step 2: Create GitHub Repository

1. Go to https://github.com
2. Click "New repository" (green button)
3. Name it: `titanic-survival-predictor`
4. Don't initialize with README (we already have one)
5. Click "Create repository"

## Step 3: Push to GitHub

Copy the commands from GitHub and run:

```bash
git remote add origin https://github.com/YOUR_USERNAME/titanic-survival-predictor.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## Step 4: Deploy to Streamlit Cloud

### Option A: Using Streamlit Cloud (Recommended)

1. Go to https://share.streamlit.io
2. Sign in with GitHub
3. Click "New app"
4. Select your repository: `titanic-survival-predictor`
5. Main file path: `app_professional.py`
6. Click "Deploy"

### Option B: Using Streamlit Community Cloud

1. Go to https://streamlit.io/cloud
2. Sign up/Login with GitHub
3. Click "New app"
4. Repository: `YOUR_USERNAME/titanic-survival-predictor`
5. Branch: `main`
6. Main file: `app_professional.py`
7. Click "Deploy"

## Step 5: Wait for Deployment

- Deployment takes 2-5 minutes
- You'll get a public URL like: `https://your-app.streamlit.app`
- Share this URL with anyone!

## Important Files for Deployment

✅ `requirements.txt` - Python dependencies
✅ `app_professional.py` - Main application
✅ `.gitignore` - Files to ignore
✅ `.streamlit/config.toml` - Streamlit configuration
✅ `data/` folder - Dataset
✅ `model/` folder - Trained models

## Troubleshooting

### If deployment fails:

1. **Check requirements.txt** - Make sure all packages are listed
2. **Check file paths** - Use relative paths, not absolute
3. **Check model files** - Ensure they're committed to GitHub
4. **Check logs** - View deployment logs in Streamlit Cloud

### Common Issues:

**Issue**: Module not found
**Solution**: Add missing package to `requirements.txt`

**Issue**: File not found
**Solution**: Check file paths are relative (e.g., `data/train.csv` not `C:/data/train.csv`)

**Issue**: Model loading error
**Solution**: Ensure model files are in the repository

## Update Your App

After making changes:

```bash
git add .
git commit -m "Update: description of changes"
git push
```

Streamlit Cloud will automatically redeploy!

## Make Repository Public/Private

- **Public**: Anyone can see your code
- **Private**: Only you can see (requires Streamlit Cloud paid plan)

To change: Go to GitHub → Repository Settings → Danger Zone → Change visibility

## Custom Domain (Optional)

In Streamlit Cloud settings, you can add a custom domain like:
`titanic-predictor.yourdomain.com`

## Share Your App

Once deployed, share your URL:
- Add to your resume/portfolio
- Share on LinkedIn
- Include in GitHub README

---

**Your app will be live at**: `https://your-app-name.streamlit.app`

🎉 Congratulations! Your app is now deployed!
