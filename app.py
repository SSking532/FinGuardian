import streamlit as st
import json
from utils.helper import load_css, sidebar

load_css()
sidebar()
with open("models/metrics.json") as f:
    metrics = json.load(f)

st.title("🏠 Home")

st.markdown("---")

left, right = st.columns([2,1])

with left:

    st.header("Welcome to FinGuardian")

    st.write("""
FinGuardian is an AI-powered Financial Fraud Detection System
developed using Machine Learning.

The application detects fraudulent credit card transactions
using a trained Random Forest classifier.
""")

    st.write("### Features")

    st.write("✅ Fraud Detection")

    st.write("✅ Analytics Dashboard")

    st.write("✅ Model Performance")

    st.write("✅ Interactive Visualizations")

with right:

    st.metric("Model", metrics["model"])

    st.metric("Accuracy", f'{metrics["accuracy"]*100:.2f}%')

    st.metric("Precision", f'{metrics["precision"]*100:.2f}%')

    st.metric("Recall", f'{metrics["recall"]*100:.2f}%')

st.markdown("---")

st.info("Use the sidebar to explore all pages.")