from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import requests

app = Flask(__name__)

# Load the trained models
MODEL_DIR = 'ML_Models'
models = {}
scaler = StandardScaler()

def train_model_from_data():
    """Train a Random Forest model from the dataset if pickle files don't work"""
    try:
        # Download the dataset
        url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/parkinsons/parkinsons.data'
        df = pd.read_csv(url)
        
        # Prepare data
        X = df.drop(['name', 'status'], axis=1)
        y = df['status']
        
        # Train model
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X, y)
        
        # Fit scaler
        scaler.fit(X)
        
        return model
    except Exception as e:
        print(f"Error training model: {e}")
        return None

def load_models():
    """Load all trained models"""
    model_files = {
        'Random Forest': 'rf_clf.pkl',
        'XGBoost': 'xgb_clf.pkl',
        'SVM': 'svm_clf.pkl',
        'Logistic Regression': 'lg_clf.pkl',
        'KNN': 'knn_clf.pkl',
        'Naive Bayes': 'nb_clf.pkl',
        'Decision Tree': 'dt_clf.pkl'
    }
    
    models_loaded = False
    for name, filename in model_files.items():
        try:
            filepath = os.path.join(MODEL_DIR, filename)
            if os.path.exists(filepath):
                with open(filepath, 'rb') as f:
                    models[name] = pickle.load(f)
                    models_loaded = True
                    print(f"✓ Loaded {name}")
        except Exception as e:
            print(f"✗ Error loading {name}: {e}")
    
    # If no models loaded, train a new one
    if not models_loaded or len(models) == 0:
        print("No models found. Training a new Random Forest model...")
        model = train_model_from_data()
        if model:
            models['Random Forest'] = model
            print("✓ Random Forest model trained successfully!")
        else:
            print("✗ Failed to train model")

load_models()

# Feature names based on the dataset
FEATURE_NAMES = [
    'MDVP:Fo(Hz)', 'MDVP:Fhi(Hz)', 'MDVP:Flo(Hz)', 'MDVP:Jitter(%)',
    'MDVP:Jitter(Abs)', 'MDVP:RAP', 'MDVP:PPQ', 'Jitter:DDP',
    'MDVP:Shimmer', 'MDVP:Shimmer(dB)', 'Shimmer:APQ3', 'Shimmer:APQ5',
    'MDVP:APQ', 'Shimmer:DDA', 'NHR', 'HNR', 'RPDE', 'DFA',
    'spread1', 'spread2', 'D2', 'PPE'
]

@app.route('/')
def index():
    """Render the main page"""
    available_models = list(models.keys()) if models else ['Random Forest']
    return render_template('index.html', feature_names=FEATURE_NAMES, models=available_models)

@app.route('/models')
def get_models():
    """Return available models"""
    return jsonify({'models': list(models.keys()), 'count': len(models)})

@app.route('/predict', methods=['POST'])
def predict():
    """Make prediction based on input features"""
    try:
        data = request.json
        model_name = data.get('model', 'Random Forest')
        features = data.get('features', [])
        
        if not features or len(features) != len(FEATURE_NAMES):
            return jsonify({'error': f'Invalid number of features. Expected {len(FEATURE_NAMES)}, got {len(features)}'}), 400
        
        # Check if any models are loaded
        if not models:
            return jsonify({'error': 'No models available. Please check the ML_Models directory.'}), 500
        
        # Convert features to numpy array
        features_array = np.array(features).reshape(1, -1)
        
        # Get the selected model, fallback to first available model
        model = models.get(model_name)
        if not model:
            # Use the first available model
            model_name = list(models.keys())[0]
            model = models[model_name]
            print(f"Model '{data.get('model')}' not found, using '{model_name}' instead")
        
        # Make prediction
        prediction = model.predict(features_array)[0]
        
        # Get probability if available
        probability = None
        if hasattr(model, 'predict_proba'):
            proba = model.predict_proba(features_array)[0]
            probability = float(proba[1])
        
        result = {
            'prediction': int(prediction),
            'diagnosis': "Parkinson's Disease Detected" if prediction == 1 else "Healthy",
            'probability': probability,
            'model_used': model_name
        }
        
        return jsonify(result)
    
    except Exception as e:
        import traceback
        print(f"Error in prediction: {e}")
        print(traceback.format_exc())
        return jsonify({'error': str(e)}), 500

@app.route('/sample_data')
def sample_data():
    """Provide sample data for testing"""
    # Sample healthy patient data
    healthy_sample = [
        119.992, 157.302, 74.997, 0.00784, 0.00007, 0.00370, 0.00554,
        0.01109, 0.04374, 0.426, 0.02182, 0.03130, 0.02971, 0.06545,
        0.02211, 21.033, 0.414783, 0.815285, -4.813031, 0.266482,
        2.301442, 0.284654
    ]
    
    # Sample Parkinson's patient data
    parkinsons_sample = [
        197.076, 206.896, 192.055, 0.00289, 0.00001, 0.00166, 0.00168,
        0.00498, 0.01098, 0.097, 0.00563, 0.00680, 0.00802, 0.01689,
        0.00339, 26.775, 0.422229, 0.741367, -7.3483, 0.177551,
        1.743867, 0.085569
    ]
    
    return jsonify({
        'healthy': healthy_sample,
        'parkinsons': parkinsons_sample
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
