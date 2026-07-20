import streamlit as st
import json

from utils.helper import load_css, sidebar

load_css()
sidebar()

st.title("ℹ️ About FinGuardian")

st.markdown("---")

st.header("🛡 Project Overview")

st.write("""
**FinGuardian** is an AI-powered Financial Fraud Detection System
developed using Machine Learning.

The system detects fraudulent credit card transactions using
a Random Forest Classifier trained on real-world transaction data.

The project demonstrates the complete Machine Learning pipeline:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Data Preprocessing
- Model Training
- Model Evaluation
- Fraud Prediction
- Interactive Dashboard
""")

st.markdown("---")

st.header("🧠 Machine Learning Model")

with open("models/metrics.json") as f:
    metrics = json.load(f)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Model", metrics["model"])

with col2:
    st.metric(
        "Accuracy",
        f"{metrics['accuracy']*100:.2f}%"
    )

with col3:
    st.metric(
        "Precision",
        f"{metrics['precision']*100:.2f}%"
    )

col4, col5 = st.columns(2)

with col4:
    st.metric(
        "Recall",
        f"{metrics['recall']*100:.2f}%"
    )

with col5:
    st.metric(
        "F1 Score",
        f"{metrics['f1_score']:.3f}"
    )

st.markdown("---")

st.header("🛠 Technologies Used")

st.markdown("""
### Programming Language
- Python

### Machine Learning
- Scikit-Learn
- Random Forest
- Logistic Regression
- Decision Tree

### Data Analysis
- Pandas
- NumPy

### Visualization
- Plotly
- Matplotlib
- Seaborn

### Web Framework
- Streamlit
""")

st.markdown("---")

st.header("📂 Dataset")

st.info("""
Dataset Used:
Credit Card Fraud Detection Dataset

Features: 30

Target Variable:
Class

0 → Genuine Transaction

1 → Fraudulent Transaction
""")

st.markdown("---")

st.header("🚀 Future Improvements")

st.markdown("""
- Live transaction monitoring
- API Integration
- Bank integration
- Deep Learning models
- Explainable AI (SHAP/LIME)
- Cloud Deployment
- User Authentication
- Batch fraud detection
""")

st.markdown("---")

st.success("FinGuardian © 2026")