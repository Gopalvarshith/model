# Parkinson's Disease Detection Web Application

A Flask-based web application for detecting Parkinson's disease using machine learning models trained on voice measurements.

## Features

- **Multiple ML Models**: Choose from 7 different trained models:
  - Random Forest
  - XGBoost
  - SVM
  - Logistic Regression
  - K-Nearest Neighbors
  - Naive Bayes
  - Decision Tree

- **Interactive Interface**: User-friendly web interface for inputting voice features
- **Sample Data**: Pre-loaded healthy and Parkinson's patient samples for testing
- **Real-time Predictions**: Instant diagnosis with confidence scores
- **Responsive Design**: Works on desktop and mobile devices

## Installation

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Verify Models**: Ensure all model files are present in the `ML_Models/` directory:
   - rf_clf.pkl
   - xgb_clf.pkl
   - svm_clf.pkl
   - lg_clf.pkl
   - knn_clf.pkl
   - nb_clf.pkl
   - dt_clf.pkl

## Running the Application

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

### Method 1: Use Sample Data
1. Click "Load Healthy Sample" or "Load Parkinson's Sample" to populate the form
2. Select your preferred ML model from the dropdown
3. Click "Predict" to see the results

### Method 2: Manual Input
1. Enter all 22 voice feature values manually
2. Select your preferred ML model
3. Click "Predict" to get the diagnosis

### Understanding the Features

The system analyzes 22 voice measurements:

**Frequency Features:**
- MDVP:Fo(Hz) - Average vocal fundamental frequency
- MDVP:Fhi(Hz) - Maximum vocal fundamental frequency
- MDVP:Flo(Hz) - Minimum vocal fundamental frequency

**Jitter Features (frequency variation):**
- MDVP:Jitter(%), MDVP:Jitter(Abs), MDVP:RAP, MDVP:PPQ, Jitter:DDP

**Shimmer Features (amplitude variation):**
- MDVP:Shimmer, MDVP:Shimmer(dB), Shimmer:APQ3, Shimmer:APQ5, MDVP:APQ, Shimmer:DDA

**Noise Features:**
- NHR - Noise-to-harmonics ratio
- HNR - Harmonics-to-noise ratio

**Nonlinear Measures:**
- RPDE, DFA, spread1, spread2, D2, PPE

## API Endpoints

### GET /
Returns the main web interface

### POST /predict
Make a prediction based on input features

**Request Body:**
```json
{
  "model": "Random Forest",
  "features": [119.992, 157.302, ...]
}
```

**Response:**
```json
{
  "prediction": 1,
  "diagnosis": "Parkinson's Disease Detected",
  "probability": 0.95,
  "model_used": "Random Forest"
}
```

### GET /sample_data
Returns sample data for testing

**Response:**
```json
{
  "healthy": [119.992, 157.302, ...],
  "parkinsons": [197.076, 206.896, ...]
}
```

## Project Structure

```
Parkinson-Disease-Detection/
├── app.py                          # Flask application
├── requirements.txt                # Python dependencies
├── ML_Models/                      # Trained model files
│   ├── rf_clf.pkl
│   ├── xgb_clf.pkl
│   └── ...
├── templates/
│   └── index.html                  # Main web interface
└── static/
    ├── style.css                   # Styling
    └── script.js                   # Frontend logic
```

## Dataset Information

- **Source**: UCI Machine Learning Repository
- **Samples**: 195 voice recordings
- **Features**: 22 voice measurements
- **Classes**: Healthy (0) vs Parkinson's (1)

## Notes

- The models were trained on the UCI Parkinson's Disease dataset
- Predictions are based on voice analysis features
- This is a demonstration system and should not be used for actual medical diagnosis
- Always consult healthcare professionals for medical advice

## Troubleshooting

**Models not loading:**
- Ensure all .pkl files are in the ML_Models directory
- Check that scikit-learn and xgboost versions match the training environment

**Port already in use:**
- Change the port in app.py: `app.run(port=5001)`

**Import errors:**
- Reinstall dependencies: `pip install -r requirements.txt`

## License

This project uses the UCI Parkinson's Disease Dataset and is intended for educational purposes.
