# 🚀 Deployment Guide

## Recommended: Deploy to Render.com (FREE)

Render.com is the best option because:
- ✅ FREE tier (no credit card required)
- ✅ Easy setup (5 minutes)
- ✅ Auto-deploys from GitHub
- ✅ Supports Python Flask
- ✅ Reliable and fast

---

## 📋 Step-by-Step Deployment

### Step 1: Push to GitHub

1. **Create a GitHub repository:**
   - Go to https://github.com/new
   - Name: `parkinson-disease-detection`
   - Make it Public
   - Click "Create repository"

2. **Push your code:**
   ```bash
   cd Parkinson-Disease-Detection
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/parkinson-disease-detection.git
   git push -u origin main
   ```

### Step 2: Deploy to Render

1. **Go to Render:**
   - Visit https://render.com
   - Click "Get Started for Free"
   - Sign up with GitHub

2. **Create New Web Service:**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select `parkinson-disease-detection`

3. **Configure Service:**
   ```
   Name: parkinson-disease-detection
   Environment: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: gunicorn app_simple:app
   ```

4. **Click "Create Web Service"**
   - Wait 5-10 minutes for deployment
   - Your app will be live at: `https://parkinson-disease-detection.onrender.com`

---

## 🎯 Alternative: Deploy to Railway.app

### Step 1: Push to GitHub (same as above)

### Step 2: Deploy to Railway

1. **Go to Railway:**
   - Visit https://railway.app
   - Click "Start a New Project"
   - Sign in with GitHub

2. **Deploy from GitHub:**
   - Click "Deploy from GitHub repo"
   - Select your repository
   - Railway auto-detects Python

3. **Add Environment Variables (if needed):**
   - Click on your service
   - Go to "Variables"
   - Add any needed variables

4. **Get Your URL:**
   - Click "Settings" → "Generate Domain"
   - Your app will be live!

---

## 🎯 Alternative: Deploy to Heroku (Paid)

### Prerequisites:
- Heroku account
- Heroku CLI installed

### Steps:

1. **Login to Heroku:**
   ```bash
   heroku login
   ```

2. **Create Heroku app:**
   ```bash
   cd Parkinson-Disease-Detection
   heroku create parkinson-disease-detection
   ```

3. **Deploy:**
   ```bash
   git push heroku main
   ```

4. **Open your app:**
   ```bash
   heroku open
   ```

---

## 📁 Required Files (Already Created)

✅ **Procfile** - Tells Heroku/Render how to run the app
```
web: gunicorn app_simple:app
```

✅ **requirements.txt** - Python dependencies
```
Flask>=2.0.0
numpy>=1.21.0
scikit-learn>=1.0.0
pandas>=1.3.0
requests>=2.25.0
gunicorn>=20.1.0
```

✅ **runtime.txt** - Python version
```
python-3.11.0
```

✅ **.gitignore** - Files to ignore in Git

---

## 🔧 Update requirements.txt

Add gunicorn for production:

```bash
echo "gunicorn>=20.1.0" >> requirements.txt
```

---

## ⚙️ Configuration for Production

Update `app_simple.py` for production:

Change the last line from:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

To:
```python
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
```

---

## 🎯 Quick Comparison

| Platform | Free Tier | Setup Time | Difficulty |
|----------|-----------|------------|------------|
| **Render** | ✅ Yes | 5 min | ⭐ Easy |
| **Railway** | ✅ $5 credit | 3 min | ⭐ Easy |
| **Heroku** | ❌ No | 5 min | ⭐⭐ Medium |
| **PythonAnywhere** | ✅ Yes | 15 min | ⭐⭐⭐ Hard |

---

## 🚀 Recommended: Use Render.com

**Why Render?**
1. Completely FREE (no credit card)
2. Auto-deploys from GitHub
3. Easy setup
4. Good performance
5. Reliable uptime

**Your app will be live at:**
```
https://your-app-name.onrender.com
```

---

## 📝 After Deployment

### Test Your Deployed App:

1. **Visit your URL**
2. **Click "Load Healthy Sample"**
3. **Click "PREDICT"**
4. **Verify it works!**

### Share Your App:

Share the URL with:
- Professors
- Employers
- Friends
- Portfolio

---

## ⚠️ Important Notes

### Free Tier Limitations:

**Render Free Tier:**
- App sleeps after 15 min of inactivity
- First request after sleep takes ~30 seconds
- 750 hours/month (enough for demo)

**Railway Free Tier:**
- $5 credit per month
- Good for demos and testing

### Solutions:

1. **Keep app awake:**
   - Use UptimeRobot (free) to ping your app every 5 minutes
   - Visit: https://uptimerobot.com

2. **Upgrade if needed:**
   - Render: $7/month for always-on
   - Railway: Pay as you go

---

## 🎊 You're Ready to Deploy!

**Recommended Steps:**

1. ✅ Update `requirements.txt` (add gunicorn)
2. ✅ Update `app_simple.py` (production config)
3. ✅ Push to GitHub
4. ✅ Deploy to Render.com
5. ✅ Share your live app!

---

## 📞 Need Help?

**Common Issues:**

1. **Build fails:**
   - Check requirements.txt
   - Verify Python version

2. **App crashes:**
   - Check logs in Render dashboard
   - Verify all dependencies installed

3. **Slow first load:**
   - Normal for free tier
   - App wakes up after sleep

---

**Your app is ready to go live! 🚀**

Choose Render.com for the easiest FREE deployment!
