# 🚀 Deployment Guide - UMD Rocket Club Dispersion Analysis

## Quick Deploy to Render (Free & Easy)

### Step 1: Push to GitHub

1. **Create a new repository on GitHub:**
   - Go to https://github.com/new
   - Name it: `rocket-dispersion-analysis` (or any name you like)
   - Don't initialize with README (we already have files)
   - Click "Create repository"

2. **Connect your local repo to GitHub:**
   ```bash
   git remote add origin https://github.com/YOUR-USERNAME/rocket-dispersion-analysis.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Deploy to Render (FREE)

1. **Go to Render:** https://render.com
2. **Sign up** with your GitHub account
3. **Click "New +"** → **"Web Service"**
4. **Connect your GitHub repo**
5. **Configure:**
   - **Name:** `umd-rocket-dispersion`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`
   - **Instance Type:** `Free`
6. **Click "Create Web Service"**

**That's it!** In 2-3 minutes, you'll get a live URL like:
```
https://umd-rocket-dispersion.onrender.com
```

---

## Alternative: Deploy to Railway (Also Free)

1. **Go to Railway:** https://railway.app
2. **Sign up** with GitHub
3. **Click "New Project"** → **"Deploy from GitHub repo"**
4. **Select your repo**
5. **Add environment variable** (optional):
   - `PORT` = `5000`
6. **Deploy!**

You'll get a URL like: `https://rocket-dispersion.up.railway.app`

---

## Alternative: Deploy to Heroku

1. **Install Heroku CLI:** https://devcli.heroku.com/install
2. **Login:**
   ```bash
   heroku login
   ```
3. **Create app:**
   ```bash
   heroku create umd-rocket-dispersion
   ```
4. **Deploy:**
   ```bash
   git push heroku main
   ```
5. **Open:**
   ```bash
   heroku open
   ```

---

## Alternative: Deploy to PythonAnywhere (FREE)

1. **Sign up:** https://www.pythonanywhere.com
2. **Upload your files** via Files tab
3. **Create a new web app** (Flask)
4. **Configure WSGI file** to point to `app.py`
5. **Reload** the web app

---

## Recommended: Render

**Why Render?**
- ✅ Completely free
- ✅ Automatic HTTPS
- ✅ Auto-deploys from GitHub
- ✅ Fast and reliable
- ✅ No credit card needed
- ✅ Perfect for student projects

---

## After Deployment

Share your live URL with your UMD Rocket Club!

Example: `https://umd-rocket-dispersion.onrender.com`

**Everyone can access it from:**
- Desktop computers
- Laptops
- Tablets
- Phones
- Anywhere with internet!

No installation needed - just share the link! 🚀🐢

