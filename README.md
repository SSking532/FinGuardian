IMPORTANT-> The dataset uploaded here is just for reference, the model was trained on kaggle dataset.

# 🛡️ FinGuardian

## AI Powered Financial Fraud Detection System

FinGuardian is an AI-powered Financial Fraud Detection System built using Machine Learning and Streamlit. It detects fraudulent credit card transactions, predicts fraud probability, provides AI-generated explanations using Google Gemini, supports batch prediction, and visualizes fraud analytics through an interactive dashboard.

---

# Features

### Machine Learning

- Logistic Regression
- Decision Tree
- Random Forest Classifier
- Model Comparison

---

### Fraud Detection

- Single Transaction Prediction
- Batch CSV Prediction
- Fraud Probability Score
- Risk Assessment

---

### AI Features

- AI-generated fraud explanation using Google Gemini
- Human-readable recommendations
- Explainable AI

---

### Dashboard

- Transaction Statistics
- Fraud Distribution
- Model Performance
- Interactive Charts

---

### Prediction History

- Stores previous predictions
- Displays prediction history

---

# Project Structure

```
FinGuardian/

│
├── app.py
│
├── assets/
│   ├── css/
│   │      style.css
│   └── logo.png
│
├── dataset/
│   └── creditcard.csv
│
├── models/
│   ├── fraud_model.pkl
│   └── scaler.pkl
│
├── notebooks/
│   └── fraud_detection.ipynb
│
├── pages/
│   ├── Dashboard.py
│   ├── Risk_Assessment.py
│   ├── Analytics.py
│   ├── Batch_Prediction.py
│   ├── Prediction_History.py
│   └── About.py
│
├── utils/
│   ├── ai_explainer.py
│   ├── helper.py
│   ├── history.py
│   ├── predictor.py
│   ├── charts.py
│   └── train_model.py
│
├── requirements.txt
└── README.md
```

---

# Machine Learning Pipeline

1. Load Dataset
2. Data Cleaning
3. Feature Scaling
4. Train ML Models
5. Evaluate Models
6. Save Best Model
7. Load Model
8. Predict Fraud
9. Explain Prediction using AI

---

# Technologies Used

### Programming Language

- Python

### Machine Learning

- Scikit-learn
- Random Forest
- Logistic Regression
- Decision Tree

### Data Processing

- Pandas
- NumPy

### Visualization

- Plotly
- Matplotlib
- Seaborn

### AI

- Google Gemini API

### Deployment

- Streamlit

---

# Model Performance

| Metric | Score |
|---------|--------|
| Accuracy | 99.95% |
| Precision | 97.18% |
| Recall | 72.63% |
| F1 Score | 83.13% |
| ROC-AUC | 86.31% |

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Move inside project

```bash
cd FinGuardian
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Configure Gemini API

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

# Run Application

```bash
streamlit run app.py
```

---

# Dataset

This project uses the **Credit Card Fraud Detection Dataset**.

The dataset contains anonymized credit card transactions with legitimate and fraudulent classes.

Features:

- Time
- Amount
- V1-V28 (PCA Components)
- Class

---

# Future Enhancements

- Deep Learning Models
- Real-time Fraud Detection
- REST API Integration
- Cloud Deployment
- User Authentication
- Transaction Monitoring

---

# Author

**Shaurya Sharma**

B.Tech CSE (AI & ML)

ABES Engineering College

---

# License

This project is developed for educational and research purposes.
