import streamlit as st
import time

from utils.predictor import (
    get_dataset,
    get_transaction,
    predict_transaction,
)

from utils.history import save_prediction
from utils.ai_explainer import explain_prediction
from utils.helper import load_css, sidebar

load_css()
sidebar()

st.title("🛡 Fraud Risk Assessment")
st.markdown("---")

# -----------------------------
# Load Dataset
# -----------------------------
df = get_dataset()

transactions = [
    f"Transaction #{i}" for i in range(len(df))
]

selected = st.selectbox(
    "Choose Transaction",
    transactions
)

index = int(selected.split("#")[1])

transaction = get_transaction(index)

# -----------------------------
# Transaction Info
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Transaction Amount",
        f"${transaction['Amount']:.2f}"
    )

with col2:
    st.metric(
        "Transaction Time",
        transaction["Time"]
    )

st.markdown("---")

# -----------------------------
# Analyze Button
# -----------------------------
if st.button(
    "🔍 Analyze Transaction",
    use_container_width=True
):

    progress = st.progress(0)

    status = st.empty()

    steps = [
        "Loading Model...",
        "Scaling Features...",
        "Analyzing Pattern...",
        "Calculating Risk...",
        "Generating Prediction..."
    ]

    for i, text in enumerate(steps):

        status.info(text)

        progress.progress((i + 1) * 20)

        time.sleep(0.4)

    # Predict
    prediction, probability = predict_transaction(transaction)

    # Save into session
    st.session_state["prediction"] = prediction
    st.session_state["probability"] = probability

    # Save History
    save_prediction(
        transaction["Amount"],
        probability,
        prediction
    )

    progress.empty()
    status.empty()

# -----------------------------
# Show Result (if available)
# -----------------------------
if "prediction" in st.session_state:

    prediction = st.session_state["prediction"]
    probability = st.session_state["probability"]

    st.markdown("## 🎯 Prediction Result")

    if prediction == 1:
        st.error("🚨 Fraudulent Transaction Detected")
    else:
        st.success("✅ Genuine Transaction")

    st.metric(
        "Fraud Probability",
        f"{probability * 100:.2f}%"
    )

    st.progress(float(probability))

    if probability < 0.30:
        st.success("🟢 LOW RISK")

    elif probability < 0.70:
        st.warning("🟡 MEDIUM RISK")

    else:
        st.error("🔴 HIGH RISK")

    st.markdown("---")

    # -----------------------------
    # Rule-Based Explanation
    # -----------------------------
    st.subheader("📋 Why did the model predict this?")

    reasons = []

    if transaction["Amount"] > 1000:
        reasons.append("• Transaction amount is unusually high.")

    if probability > 0.80:
        reasons.append("• The ML model is highly confident about this prediction.")

    if prediction == 1:
        reasons.append("• Transaction behaviour resembles previous fraudulent transactions.")

    if prediction == 0:
        reasons.append("• Transaction pattern is similar to genuine transactions.")

    if len(reasons) == 0:
        reasons.append("• No abnormal behaviour detected.")

    for r in reasons:
        st.write(r)

    st.markdown("---")

    # -----------------------------
    # AI Explanation
    # -----------------------------
    st.subheader("🤖 AI Explanation")

    if st.button("✨ Explain using AI"):

        with st.spinner("Generating explanation..."):

            explanation = explain_prediction(
                transaction,
                prediction,
                probability
            )

        st.info(explanation)

    st.markdown("---")

    # -----------------------------
    # Recommendation
    # -----------------------------
    st.subheader("🛡 Safety Recommendation")

    if prediction == 1:

        st.error("""
• Verify customer identity.

• Request OTP confirmation.

• Contact customer immediately.

• Temporarily block the transaction.

• Monitor future transactions.
""")

    else:

        st.success("""
• Transaction appears safe.

• Continue monitoring.

• No immediate action required.
""")