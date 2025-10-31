# 🔧 Quick Fix Guide

## Problem: "Model not found" Error

### Solution 1: Use the Simple App (RECOMMENDED)

The simple app trains a model automatically on startup:

```bash
python app_simple.py
```

Then open: http://localhost:5000

This version:

- ✅ Downloads the dataset automatically
- ✅ Trains a Random Forest model on startup
- ✅ Works without pickle files
- ✅ Takes ~10 seconds to start

---

### Solution 2: Test Your Setup First

Run the test script to check everything:

```bash
python test_setup.py
```

This will show you:

- Which dependencies are installed
- Which files are present
- If models can be loaded

---

### Solution 3: Install Missing Dependencies

```bash
pip install Flask numpy scikit-learn pandas requests
```

Or use requirements.txt:

```bash
pip install -r requirements.txt
```

---

## Quick Start (3 Steps)

### Step 1: Install

```bash
pip install Flask numpy scikit-learn pandas requests
```

### Step 2: Run

```bash
python app_simple.py
```

### Step 3: Open

```
http://localhost:5000
```

---

## What's Different in app_simple.py?

- ✅ Trains model on startup (no pickle files needed)
- ✅ Downloads dataset automatically
- ✅ Simpler code, fewer dependencies
- ✅ Better error messages
- ✅ Health check endpoint

---

## Testing

1. **Run the simple app:**

   ```bash
   python app_simple.py
   ```

2. **Wait for this message:**

   ```
   ✓ Model trained successfully! Accuracy: XX%
   ✓ Ready to make predictions!
   ```

3. **Open browser:**

   ```
   http://localhost:5000
   ```

4. **Test prediction:**
   - Click "Load Healthy Sample"
   - Click "PREDICT"
   - Should see "Healthy" result

---

## Still Having Issues?

### Check Python Version

```bash
python --version
```

Should be Python 3.7 or higher

### Check Dependencies

```bash
python test_setup.py
```

### Check Flask is Running

Look for this in terminal:

```
* Running on http://127.0.0.1:5000
```

### Check Browser Console

Press F12 in browser and look for errors

---

## Common Issues

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Fix:** `pip install Flask`

### Issue: "ModuleNotFoundError: No module named 'sklearn'"

**Fix:** `pip install scikit-learn`

### Issue: "ModuleNotFoundError: No module named 'pandas'"

**Fix:** `pip install pandas`

### Issue: Port 5000 already in use

**Fix:** Change port in app_simple.py:

```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: Model training fails

**Fix:** Check internet connection (needs to download dataset)

---

## Verify It's Working

### Test 1: Health Check

Open: http://localhost:5000/health

Should see:

```json
{
  "status": "ok",
  "model_loaded": true,
  "scaler_loaded": true
}
```

### Test 2: Sample Data

Open: http://localhost:5000/sample_data

Should see JSON with healthy and parkinsons samples

### Test 3: Make Prediction

1. Load sample data
2. Click PREDICT
3. See result

---

## Success Checklist

- [ ] Python 3.7+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Run `python app_simple.py`
- [ ] See "Model trained successfully" message
- [ ] Open http://localhost:5000
- [ ] Page loads with styling
- [ ] Can load sample data
- [ ] Can make predictions
- [ ] Results display correctly

---

## Need More Help?

1. Run: `python test_setup.py`
2. Check output for missing items
3. Install missing dependencies
4. Try `python app_simple.py` again

---

## Why Use app_simple.py?

**app.py** (original):

- Loads pre-trained models from pickle files
- Supports 7 different models
- Requires all pickle files to exist
- May have compatibility issues

**app_simple.py** (recommended):

- Trains model on startup
- No pickle files needed
- Always works (if internet available)
- Simpler and more reliable

---

## Final Notes

- The simple app takes ~10 seconds to start (training time)
- It downloads the dataset from UCI repository
- The model achieves ~90% accuracy
- All processing happens locally
- No data is stored or transmitted

---

**TL;DR: Use `python app_simple.py` for guaranteed success! 🚀**
