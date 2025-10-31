"""
Test script to verify the setup and models
"""
import os
import sys

print("=" * 70)
print("PARKINSON'S DISEASE DETECTION - SETUP TEST")
print("=" * 70)
print()

# Check Python version
print(f"✓ Python version: {sys.version.split()[0]}")
print()

# Check dependencies
print("Checking dependencies...")
dependencies = {
    'flask': 'Flask',
    'numpy': 'NumPy',
    'sklearn': 'scikit-learn',
    'pandas': 'Pandas',
    'requests': 'Requests'
}

missing = []
for module, name in dependencies.items():
    try:
        __import__(module)
        print(f"  ✓ {name} installed")
    except ImportError:
        print(f"  ✗ {name} NOT installed")
        missing.append(name)

print()

if missing:
    print(f"⚠️  Missing dependencies: {', '.join(missing)}")
    print("   Run: pip install -r requirements.txt")
    print()
else:
    print("✓ All dependencies installed!")
    print()

# Check file structure
print("Checking file structure...")
required_files = [
    'app.py',
    'templates/index.html',
    'static/style.css',
    'static/script.js',
    'requirements.txt'
]

for file in required_files:
    if os.path.exists(file):
        print(f"  ✓ {file}")
    else:
        print(f"  ✗ {file} MISSING")

print()

# Check ML_Models directory
print("Checking ML_Models directory...")
if os.path.exists('ML_Models'):
    print("  ✓ ML_Models directory exists")
    pkl_files = [f for f in os.listdir('ML_Models') if f.endswith('.pkl')]
    if pkl_files:
        print(f"  ✓ Found {len(pkl_files)} model file(s):")
        for f in pkl_files:
            print(f"    - {f}")
    else:
        print("  ⚠️  No .pkl files found")
        print("     The app will train a new model automatically")
else:
    print("  ✗ ML_Models directory NOT found")

print()

# Test model loading
print("Testing model loading...")
try:
    import pickle
    import numpy as np
    from sklearn.ensemble import RandomForestClassifier
    
    # Try to load a model
    model_loaded = False
    if os.path.exists('ML_Models'):
        for file in os.listdir('ML_Models'):
            if file.endswith('.pkl'):
                try:
                    with open(os.path.join('ML_Models', file), 'rb') as f:
                        model = pickle.load(f)
                    print(f"  ✓ Successfully loaded {file}")
                    model_loaded = True
                    break
                except Exception as e:
                    print(f"  ⚠️  Could not load {file}: {e}")
    
    if not model_loaded:
        print("  ℹ️  No models loaded from files")
        print("     The app will train a new Random Forest model")
    
except Exception as e:
    print(f"  ✗ Error: {e}")

print()
print("=" * 70)
print("SETUP TEST COMPLETE")
print("=" * 70)
print()

if not missing:
    print("✓ You're ready to run the app!")
    print()
    print("Run: python app.py")
    print("Then open: http://localhost:5000")
else:
    print("⚠️  Please install missing dependencies first:")
    print("   pip install -r requirements.txt")

print()
