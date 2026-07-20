import streamlit as st
import pandas as pd

from utils.predictor import predict_dataframe
from utils.helper import load_css, sidebar

load_css()
sidebar()

st.title("📂 Batch Fraud Detection")

st.markdown("---")

st.write("""
Upload a CSV file containing multiple credit card transactions.

The Random Forest model will predict whether each transaction is fraudulent.
""")

uploaded_file = st.file_uploader(
    "Upload CSV",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Dataset")

    st.dataframe(df.head())

    if st.button("Run Prediction", use_container_width=True):

        result = predict_dataframe(df)

        st.success("Prediction Completed Successfully!")

        st.subheader("Prediction Results")

        st.dataframe(result)

        frauds = result[result["Prediction"] == 1]

        st.metric(
            "Fraud Transactions",
            len(frauds)
        )

        st.metric(
            "Genuine Transactions",
            len(result) - len(frauds)
        )

        csv = result.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Results",
            csv,
            "prediction_results.csv",
            "text/csv"
        )