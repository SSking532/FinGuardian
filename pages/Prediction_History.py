import streamlit as st
from utils.history import load_history
from utils.helper import load_css, sidebar

load_css()
sidebar()

st.title("📜 Prediction History")

st.markdown("---")

history = load_history()

if history.empty:

    st.info("No predictions made yet.")

else:

    st.dataframe(
        history[::-1],
        use_container_width=True
    )

    st.metric(
        "Total Predictions",
        len(history)
    )

    st.metric(
        "Frauds Detected",
        len(history[history["Prediction"] == "Fraud"])
    )

    st.metric(
        "Genuine Transactions",
        len(history[history["Prediction"] == "Genuine"])
    )

    st.download_button(
        "Download History",
        history.to_csv(index=False),
        "history.csv",
        "text/csv"
    )