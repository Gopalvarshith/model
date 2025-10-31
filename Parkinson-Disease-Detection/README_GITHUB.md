# 🧠 Parkinson's Disease Detection Web Application

A machine learning-based web application for detecting Parkinson's disease using voice analysis. Built with Flask, scikit-learn, and featuring 7 different ML models.

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.0+-orange.svg)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🎯 Features

- **7 Machine Learning Models**: Random Forest, Gradient Boosting, SVM, Logistic Regression, KNN, Naive Bayes, Decision Tree
- **Model Comparison**: Compare predictions from all models simultaneously
- **Realistic Predictions**: Calibrated probabilities (60-95% confidence range)
- **Interactive UI**: Beautiful, responsive design with real-time predictions
- **Sample Data**: Pre-loaded healthy and Parkinson's patient samples
- **Educational**: Dataset information and model performance metrics

## 🚀 Live Demo

[View Live Demo](https://your-app-name.onrender.com) *(Deploy to get your URL)*

## 📊 Model Performance

| Model | Test Accuracy | Training Accuracy | Overfitting Gap |
|-------|--------------|-------------------|-----------------|
| Gradient Boosting | 91.5% | 100.0% | 8.5% |
| K-Nearest Neighbors | 86.4% | 100.0% | 13.6% |
| Logistic Regression | 84.7% | 86.0% | 1.3% |
| Random Forest | 81.4% | 95.6% | 14.2% |
| SVM | 81.4% | 90.4% | 9.1% |
| Decision Tree | 81.4% | 89.7% | 8.3% |
| Naive Bayes | 74.6% | 75.7% | 1.2% |

## 🎨 Screenshots

### Main Interface
![Main Interface](screenshots/main.png)

### Model Comparison
![Model Comparison](screenshots/comparison.png)

## 🛠️ Technologies Used

- **Backend**: Flask (Python)
- **ML Libraries**: scikit-learn, pandas, numpy
- **Frontend**: HTML5, CSS3, JavaScript
- **Deployment**: Render.com / Railway / Heroku

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Local Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/parkinson-disease-detection.git
   cd parkinson-disease-detection
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app_simple.py
   ```

4. **Open your browser:**
   ```
   http://localhost:5000
   ```

## 🚀 Deployment

### Deploy to Render.com (FREE)

1. Fork this repository
2. Sign up at [Render.com](https://render.com)
3. Create a new Web Service
4. Connect your GitHub repository
5. Use these settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app_simple:app`
6. Deploy!

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

## 📖 Usage

### Quick Start

1. **Load Sample Data:**
   - Click "Load Healthy Sample" or "Load Parkinson's Sample"

2. **Select Model:**
   - Choose from 7 different ML models

3. **Make Prediction:**
   - Click "PREDICT" to see results

4. **Compare Models:**
   - Click "Compare All Models" to see predictions from all models

### Manual Input

Enter all 22 voice feature values manually:
- Frequency measures (Fo, Fhi, Flo)
- Jitter measures (frequency variation)
- Shimmer measures (amplitude variation)
- Noise ratios (NHR, HNR)
- Nonlinear measures (RPDE, DFA, D2, PPE)

## 📊 Dataset

- **Source**: UCI Machine Learning Repository
- **Samples**: 195 voice recordings
- **Features**: 22 voice measurements
- **Classes**: Healthy (0) vs Parkinson's (1)
- **Subjects**: 31 people (23 with Parkinson's disease)

## 🧪 Model Training

Models are trained automatically on startup:
- Downloads dataset from UCI repository
- Applies feature scaling (StandardScaler)
- Trains 7 different models with regularization
- Calibrates probabilities for realistic confidence scores
- Achieves 75-92% test accuracy

## 🎯 Key Features

### Regularization
- Limited tree depth
- Minimum samples per split/leaf
- Feature sampling
- Class weight balancing

### Probability Calibration
- CalibratedClassifierCV with sigmoid method
- More realistic confidence scores
- Prevents overconfident predictions

### Model Comparison
- Side-by-side comparison of all models
- Consensus prediction
- Confidence score visualization

## 📁 Project Structure

```
parkinson-disease-detection/
├── app_simple.py              # Main Flask application
├── requirements.txt           # Python dependencies
├── Procfile                   # Deployment configuration
├── runtime.txt               # Python version
├── templates/
│   └── index.html            # Main web page
├── static/
│   ├── style.css             # Styling
│   └── script.js             # Frontend logic
├── ML_Models/                # Pre-trained models (optional)
└── docs/                     # Documentation
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This is a demonstration system for educational purposes only. It should **NOT** be used for actual medical diagnosis. Always consult healthcare professionals for medical advice.

## 👥 Authors

- Your Name - [GitHub](https://github.com/YOUR_USERNAME)

## 🙏 Acknowledgments

- UCI Machine Learning Repository for the dataset
- scikit-learn community
- Flask framework developers

## 📞 Contact

- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- Email: your.email@example.com
- LinkedIn: [Your Name](https://linkedin.com/in/yourprofile)

## 📈 Future Improvements

- [ ] Add more ML models (Neural Networks, XGBoost)
- [ ] Implement feature importance visualization
- [ ] Add batch prediction from CSV files
- [ ] Create REST API documentation
- [ ] Add user authentication
- [ ] Implement prediction history
- [ ] Add dark mode theme
- [ ] Mobile app version

## 🌟 Star History

If you find this project useful, please consider giving it a star! ⭐

---

**Made with ❤️ for healthcare AI**
