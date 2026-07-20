import streamlit as st
import json

from utils.predictor import get_dataset
from utils.helper import load_css, sidebar

load_css()
sidebar()

st.title("📊 Dashboard")

st.markdown("---")

# Load dataset
df = get_dataset()

# Load model metrics
with open("models/metrics.json") as f:
    metrics = json.load(f)

# Calculate statistics
total_transactions = len(df)

fraud_transactions = len(df[df["Class"] == 1])

genuine_transactions = len(df[df["Class"] == 0])

fraud_percentage = (fraud_transactions / total_transactions) * 100

average_amount = df["Amount"].mean()

# KPI Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Transactions",
        f"{total_transactions:,}"
    )

with col2:
    st.metric(
        "Fraud Transactions",
        fraud_transactions
    )

with col3:
    st.metric(
        "Genuine Transactions",
        genuine_transactions
    )

st.markdown("---")

col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        "Model Accuracy",
        f"{metrics['accuracy']*100:.2f}%"
    )

with col5:
    st.metric(
        "Average Amount",
        f"${average_amount:.2f}"
    )

with col6:
    st.metric(
        "Fraud %",
        f"{fraud_percentage:.3f}%"
    )

st.markdown("---")

st.subheader("Dataset Preview")

st.dataframe(df.head(20), use_container_width=True)

st.markdown("---")

st.success("Dashboard Loaded Successfully")