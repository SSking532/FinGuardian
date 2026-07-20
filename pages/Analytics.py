import streamlit as st
import plotly.express as px
import json

from utils.predictor import get_dataset
from utils.helper import load_css, sidebar

load_css()
sidebar()

st.title("📈 Analytics")

st.markdown("---")

df = get_dataset()

with open("models/metrics.json") as f:
    metrics = json.load(f)

# ============================
# Pie Chart
# ============================

st.subheader("Fraud vs Genuine Transactions")

class_count = df["Class"].value_counts()

fig = px.pie(
    values=class_count.values,
    names=["Genuine", "Fraud"],
    color=["Genuine", "Fraud"],
    color_discrete_map={
        "Genuine": "green",
        "Fraud": "red"
    },
    hole=0.45
)

st.plotly_chart(fig, use_container_width=True)

# ============================
# Bar Chart
# ============================

st.subheader("Transaction Class Distribution")

fig = px.bar(
    x=["Genuine", "Fraud"],
    y=class_count.values,
    color=["Genuine", "Fraud"],
    color_discrete_map={
        "Genuine": "green",
        "Fraud": "red"
    }
)

st.plotly_chart(fig, use_container_width=True)

# ============================
# Amount Histogram
# ============================

st.subheader("Transaction Amount Distribution")

fig = px.histogram(
    df,
    x="Amount",
    nbins=60
)

st.plotly_chart(fig, use_container_width=True)

# ============================
# Time Histogram
# ============================

st.subheader("Transaction Time Distribution")

fig = px.histogram(
    df,
    x="Time",
    nbins=60
)

st.plotly_chart(fig, use_container_width=True)

# ============================
# Box Plot
# ============================

st.subheader("Amount by Class")

fig = px.box(
    df,
    x="Class",
    y="Amount",
    color="Class"
)

st.plotly_chart(fig, use_container_width=True)

# ============================
# Model Metrics
# ============================

st.markdown("---")

st.subheader("Model Performance")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Accuracy",
        f"{metrics['accuracy']*100:.2f}%"
    )

with col2:
    st.metric(
        "Precision",
        f"{metrics['precision']*100:.2f}%"
    )

with col3:
    st.metric(
        "Recall",
        f"{metrics['recall']*100:.2f}%"
    )

col4, col5 = st.columns(2)

with col4:
    st.metric(
        "F1 Score",
        f"{metrics['f1_score']:.3f}"
    )

with col5:
    st.metric(
        "ROC-AUC",
        f"{metrics['roc_auc']:.3f}"
    )

st.success("Analytics Loaded Successfully")