import pandas as pd
import os

import streamlit as st

def sidebar():

    with st.sidebar:

        st.image(
            "assets/logo.png",
            width=120
        )

        st.markdown(
            """
            <h2 style='text-align:center;margin-bottom:0'>
            FinGuardian
            </h2>

            <p style='text-align:center;color:#9ca3af'>
            AI Fraud Detection
            </p>
            """,
            unsafe_allow_html=True
        )

        st.divider()

HISTORY_FILE = "dataset/prediction_history.csv"


def save_prediction(amount, probability, prediction):

    new_data = pd.DataFrame({
        "Amount": [amount],
        "Fraud Probability": [round(probability * 100, 2)],
        "Prediction": [
            "Fraud" if prediction == 1 else "Genuine"
        ]
    })

    if os.path.exists(HISTORY_FILE):
        old = pd.read_csv(HISTORY_FILE)
        new_data = pd.concat([old, new_data], ignore_index=True)

    new_data.to_csv(HISTORY_FILE, index=False)


def load_history():

    if os.path.exists(HISTORY_FILE):
        return pd.read_csv(HISTORY_FILE)

    return pd.DataFrame(
        columns=[
            "Amount",
            "Fraud Probability",
            "Prediction"
        ]
    )