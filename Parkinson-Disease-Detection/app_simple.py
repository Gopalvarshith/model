"""
Simplified Flask app for Parkinson's Disease Detection
This version trains a model on startup if pickle files don't work
"""
from flask import Flask, render_template, request, jsonify
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.calibration import CalibratedClassifierCV
import requests
import os

app = Flask(__name__)

# Global variables
models = {}
scaler = None
FEATURE_NAMES = [
    'MDVP:Fo(Hz)', 'MDVP:Fhi(Hz)', 'MDVP:Flo(Hz)', 'MDVP:Jitter(%)',
    'MDVP:Jitter(Abs)', 'MDVP:RAP', 'MDVP:PPQ', 'Jitter:DDP',
    'MDVP:Shimmer', 'MDVP:Shimmer(dB)', 'Shimmer:APQ3', 'Shimmer:APQ5',
    'MDVP:APQ', 'Shimmer:DDA', 'NHR', 'HNR', 'RPDE', 'DFA',
    'spread1', 'spread2', 'D2', 'PPE'
]

def train_models():
    """Train multiple ML models from the dataset with regularization"""
    global models, scaler
    
    try:
        print("Downloading dataset...")
        url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/parkinsons/parkinsons.data'
        df = pd.read_csv(url)
        
        print("Preparing data...")
        # Prepare data
        X = df.drop(['name', 'status'], axis=1)
        y = df['status']
        
        # Split data with stratification
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=42, stratify=y
        )
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Define models with regularization
        model_configs = {
            'Random Forest': RandomForestClassifier(
                n_estimators=50,
                max_depth=10,
                min_samples_split=5,
                min_samples_leaf=3,
                max_features='sqrt',
                random_state=42,
                class_weight='balanced'
            ),
            'Gradient Boosting': GradientBoostingClassifier(
                n_estimators=50,
                max_depth=5,
                learning_rate=0.1,
                min_samples_split=5,
                min_samples_leaf=3,
                random_state=42
            ),
            'SVM': SVC(
                C=1.0,
                kernel='rbf',
                gamma='scale',
                probability=True,
                random_state=42,
                class_weight='balanced'
            ),
            'Logistic Regression': LogisticRegression(
                C=1.0,
                max_iter=1000,
                random_state=42,
                class_weight='balanced'
            ),
            'K-Nearest Neighbors': KNeighborsClassifier(
                n_neighbors=7,
                weights='distance',
                metric='minkowski'
            ),
            'Naive Bayes': GaussianNB(),
            'Decision Tree': DecisionTreeClassifier(
                max_depth=8,
                min_samples_split=5,
                min_samples_leaf=3,
                random_state=42,
                class_weight='balanced'
            )
        }
        
        print("\nTraining models with calibration...")
        print("-" * 70)
        
        for name, base_model in model_configs.items():
            try:
                # Calibrate probabilities for more realistic confidence scores
                calibrated_model = CalibratedClassifierCV(base_model, method='sigmoid', cv=3)
                calibrated_model.fit(X_train_scaled, y_train)
                
                # Calculate accuracy
                test_acc = calibrated_model.score(X_test_scaled, y_test)
                train_acc = calibrated_model.score(X_train_scaled, y_train)
                
                models[name] = calibrated_model
                
                print(f"✓ {name:25} Test: {test_acc:.1%}  Train: {train_acc:.1%}  Gap: {(train_acc-test_acc):.1%}")
                
            except Exception as e:
                print(f"✗ {name:25} Failed: {e}")
        
        print("-" * 70)
        print(f"✓ Successfully trained {len(models)} models!")
        
        return len(models) > 0
    except Exception as e:
        print(f"✗ Error training models: {e}")
        return False

# Train models on startup
print("=" * 70)
print("PARKINSON'S DISEASE DETECTION - Starting...")
print("=" * 70)
if train_models():
    print("✓ Ready to make predictions!")
else:
    print("✗ Failed to initialize models")
print("=" * 70)

@app.route('/')
def index():
    """Render the main page"""
    available_models = list(models.keys()) if models else ['Random Forest']
    return render_template('index.html', feature_names=FEATURE_NAMES, models=available_models)

@app.route('/predict', methods=['POST'])
def predict():
    """Make prediction based on input features"""
    try:
        if not models:
            return jsonify({'error': 'No models initialized'}), 500
        
        data = request.json
        features = data.get('features', [])
        model_name = data.get('model', 'Random Forest')
        
        if not features or len(features) != len(FEATURE_NAMES):
            return jsonify({'error': f'Expected {len(FEATURE_NAMES)} features, got {len(features)}'}), 400
        
        # Get the selected model
        model = models.get(model_name)
        if not model:
            # Fallback to first available model
            model_name = list(models.keys())[0]
            model = models[model_name]
        
        # Convert features to numpy array and scale
        features_array = np.array(features).reshape(1, -1)
        features_scaled = scaler.transform(features_array)
        
        # Make prediction
        prediction = model.predict(features_scaled)[0]
        proba = model.predict_proba(features_scaled)[0]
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

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'models_loaded': len(models),
        'available_models': list(models.keys()),
        'scaler_loaded': scaler is not None
    })

@app.route('/models')
def get_models():
    """Get available models and their info"""
    return jsonify({
        'models': list(models.keys()),
        'count': len(models)
    })

if __name__ == '__main__':
    print("\n🚀 Starting Flask server...")
    print("📍 Open your browser to: http://localhost:5000")
    print("Press Ctrl+C to stop\n")
    # Get port from environment variable (for deployment) or use 5000 for local
    port = int(os.environ.get('PORT', 5000))
    # Disable debug mode in production
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
