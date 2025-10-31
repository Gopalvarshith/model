# Troubleshooting Guide

## 🔧 Common Issues and Solutions

### Issue 1: ModuleNotFoundError

**Error Message:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```bash
pip install -r requirements.txt
```

**Alternative:**
```bash
pip install Flask numpy scikit-learn xgboost pandas
```

---

### Issue 2: Port Already in Use

**Error Message:**
```
OSError: [Errno 48] Address already in use
```

**Solution 1:** Change the port in `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)  # Changed from 5000
```

**Solution 2:** Kill the process using port 5000:

**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Linux/Mac:**
```bash
lsof -ti:5000 | xargs kill -9
```

---

### Issue 3: Models Not Loading

**Error Message:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'ML_Models/rf_clf.pkl'
```

**Solution:**
1. Verify all model files exist in `ML_Models/` directory
2. Check file names match exactly:
   - rf_clf.pkl
   - xgb_clf.pkl
   - svm_clf.pkl
   - lg_clf.pkl
   - knn_clf.pkl
   - nb_clf.pkl
   - dt_clf.pkl

3. If models are missing, retrain them using the Jupyter notebook

---

### Issue 4: Pickle Version Mismatch

**Error Message:**
```
ValueError: unsupported pickle protocol
```

**Solution:**
This happens when models were saved with a newer Python version.

**Option 1:** Use the same Python version that created the models

**Option 2:** Retrain models with your current Python version:
```bash
# Run the Jupyter notebook to retrain models
jupyter notebook Parkinson_Disease_Detection.ipynb
```

---

### Issue 5: Page Not Loading

**Problem:** Browser shows "This site can't be reached"

**Solution:**
1. Check if Flask is running:
   ```bash
   python app.py
   ```

2. Look for this message:
   ```
   * Running on http://127.0.0.1:5000
   ```

3. Try different URLs:
   - http://localhost:5000
   - http://127.0.0.1:5000
   - http://0.0.0.0:5000

4. Check firewall settings

---

### Issue 6: Prediction Returns Error

**Error Message:**
```
{"error": "Invalid number of features"}
```

**Solution:**
- Ensure all 22 input fields are filled
- Check that all values are numbers
- Use sample data to test

---

### Issue 7: Static Files Not Loading

**Problem:** Page loads but has no styling

**Solution:**
1. Check folder structure:
   ```
   static/
   ├── style.css
   └── script.js
   ```

2. Verify Flask is serving static files:
   ```python
   app = Flask(__name__)  # Should be at top of app.py
   ```

3. Clear browser cache (Ctrl+F5 or Cmd+Shift+R)

---

### Issue 8: Template Not Found

**Error Message:**
```
jinja2.exceptions.TemplateNotFound: index.html
```

**Solution:**
1. Check folder structure:
   ```
   templates/
   └── index.html
   ```

2. Ensure `templates` folder is in the same directory as `app.py`

---

### Issue 9: Import Error for XGBoost

**Error Message:**
```
ImportError: cannot import name 'XGBClassifier'
```

**Solution:**
```bash
pip install xgboost --upgrade
```

**Alternative:**
```bash
pip uninstall xgboost
pip install xgboost==1.7.6
```

---

### Issue 10: Scikit-learn Version Mismatch

**Error Message:**
```
sklearn.exceptions.NotFittedError
```

**Solution:**
```bash
pip install scikit-learn==1.3.0
```

---

### Issue 11: JavaScript Not Working

**Problem:** Buttons don't respond, form doesn't submit

**Solution:**
1. Check browser console (F12) for errors
2. Verify `script.js` is in `static/` folder
3. Clear browser cache
4. Try different browser

---

### Issue 12: CORS Error

**Error Message:**
```
Access to fetch has been blocked by CORS policy
```

**Solution:**
Add CORS support to `app.py`:
```python
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
```

Install flask-cors:
```bash
pip install flask-cors
```

---

### Issue 13: Slow Predictions

**Problem:** Predictions take too long

**Solution:**
1. Models are loaded at startup (one-time cost)
2. First prediction may be slower
3. Subsequent predictions should be fast (<100ms)
4. Check system resources (CPU, RAM)

---

### Issue 14: Form Validation Issues

**Problem:** Can't submit form even with all fields filled

**Solution:**
1. Check that all inputs are numbers
2. Look for red borders on invalid inputs
3. Use sample data to test
4. Check browser console for errors

---

### Issue 15: Results Not Displaying

**Problem:** Prediction completes but no results shown

**Solution:**
1. Check browser console (F12)
2. Verify API response:
   ```javascript
   // In browser console
   fetch('/predict', {
     method: 'POST',
     headers: {'Content-Type': 'application/json'},
     body: JSON.stringify({
       model: 'Random Forest',
       features: [/* your 22 values */]
     })
   }).then(r => r.json()).then(console.log)
   ```

3. Check Flask console for errors

---

## 🐛 Debugging Tips

### Enable Debug Mode
In `app.py`:
```python
app.run(debug=True)  # Shows detailed errors
```

### Check Flask Console
Look for error messages in the terminal where you ran `python app.py`

### Check Browser Console
Press F12 and look at:
- Console tab (JavaScript errors)
- Network tab (API requests)
- Elements tab (HTML structure)

### Test API Directly
Use curl or Postman:
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"model":"Random Forest","features":[119.992,157.302,...]}'
```

### Verify Python Version
```bash
python --version
# Should be Python 3.7 or higher
```

### Check Installed Packages
```bash
pip list
# Verify Flask, numpy, scikit-learn, xgboost are installed
```

---

## 📝 Getting Help

### Before Asking for Help

1. **Check error messages** - Read them carefully
2. **Search online** - Google the exact error message
3. **Review documentation** - Check README_WEBAPP.md
4. **Try sample data** - Verify basic functionality works
5. **Check file structure** - Ensure all files are in place

### Information to Provide

When asking for help, include:
- Error message (full text)
- Python version (`python --version`)
- Operating system
- Steps to reproduce
- What you've already tried

---

## ✅ Verification Checklist

Use this to verify everything is set up correctly:

- [ ] Python 3.7+ installed
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] All 7 model files in `ML_Models/` directory
- [ ] `templates/index.html` exists
- [ ] `static/style.css` exists
- [ ] `static/script.js` exists
- [ ] `app.py` runs without errors
- [ ] Can access http://localhost:5000
- [ ] Page loads with styling
- [ ] Can load sample data
- [ ] Can make predictions
- [ ] Results display correctly

---

## 🔍 Quick Diagnostics

Run this Python script to check your setup:

```python
import sys
import os

print("Python version:", sys.version)
print("\nChecking dependencies...")

try:
    import flask
    print("✓ Flask installed")
except:
    print("✗ Flask not installed")

try:
    import numpy
    print("✓ NumPy installed")
except:
    print("✗ NumPy not installed")

try:
    import sklearn
    print("✓ scikit-learn installed")
except:
    print("✗ scikit-learn not installed")

try:
    import xgboost
    print("✓ XGBoost installed")
except:
    print("✗ XGBoost not installed")

print("\nChecking files...")
files = [
    'app.py',
    'templates/index.html',
    'static/style.css',
    'static/script.js',
    'ML_Models/rf_clf.pkl',
    'ML_Models/xgb_clf.pkl',
    'ML_Models/svm_clf.pkl',
    'ML_Models/lg_clf.pkl',
    'ML_Models/knn_clf.pkl',
    'ML_Models/nb_clf.pkl',
    'ML_Models/dt_clf.pkl'
]

for file in files:
    if os.path.exists(file):
        print(f"✓ {file}")
    else:
        print(f"✗ {file} MISSING")
```

Save as `check_setup.py` and run:
```bash
python check_setup.py
```

---

## 🆘 Still Having Issues?

1. **Start fresh:**
   ```bash
   pip uninstall flask numpy scikit-learn xgboost pandas
   pip install -r requirements.txt
   ```

2. **Use virtual environment:**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux/Mac:
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Try minimal test:**
   ```python
   from flask import Flask
   app = Flask(__name__)
   
   @app.route('/')
   def hello():
       return "Flask is working!"
   
   if __name__ == '__main__':
       app.run(debug=True)
   ```

---

## 💡 Prevention Tips

- Always use virtual environments
- Keep dependencies updated
- Test after each change
- Use version control (git)
- Document custom changes
- Back up working configurations

---

## 📞 Additional Resources

- Flask Documentation: https://flask.palletsprojects.com/
- scikit-learn Documentation: https://scikit-learn.org/
- XGBoost Documentation: https://xgboost.readthedocs.io/
- Stack Overflow: Search for specific errors

---

**Remember:** Most issues are simple configuration problems. 
Take your time, read error messages carefully, and check the basics first!
