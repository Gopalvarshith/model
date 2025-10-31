# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application

**Windows:**
```bash
python app.py
```
or double-click `run_app.bat`

**Linux/Mac:**
```bash
python app.py
```
or
```bash
chmod +x run_app.sh
./run_app.sh
```

### Step 3: Open Your Browser
Navigate to: **http://localhost:5000**

---

## 🎯 Quick Test

1. Click **"Load Healthy Sample"** or **"Load Parkinson's Sample"**
2. Select a model (e.g., "Random Forest")
3. Click **"Predict"**
4. View the results!

---

## 📊 What You'll See

- **Diagnosis**: Whether Parkinson's disease is detected
- **Confidence**: Probability score (0-100%)
- **Model Used**: Which ML algorithm made the prediction

---

## 🔧 Troubleshooting

**Problem**: `ModuleNotFoundError`
**Solution**: Run `pip install -r requirements.txt`

**Problem**: Port 5000 already in use
**Solution**: Edit `app.py` and change the port number

**Problem**: Models not found
**Solution**: Ensure all `.pkl` files are in the `ML_Models/` folder

---

## 📝 Sample Values

The application includes pre-loaded samples:
- **Healthy Sample**: Normal voice measurements
- **Parkinson's Sample**: Voice measurements from a Parkinson's patient

These samples are based on real data from the UCI dataset.

---

## 🎓 Learn More

- Read `README_WEBAPP.md` for detailed documentation
- Check the Jupyter notebook for model training details
- Explore different ML models to compare results

---

## ⚠️ Important Note

This is a demonstration system for educational purposes. 
**Do not use for actual medical diagnosis.**
Always consult healthcare professionals for medical advice.
