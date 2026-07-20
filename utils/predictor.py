import joblib
import numpy as np
import pandas as pd

# Load trained model
model = joblib.load("models/fraud_model.pkl")

# Load scaler
scaler = joblib.load("models/scaler.pkl")

# Load dataset
df = pd.read_csv("dataset/creditcard.csv")
df.drop_duplicates(inplace=True)


def get_dataset():
    """
    Return the complete dataset.
    """
    return df


def get_transaction(index):
    """
    Return one transaction.
    """
    return df.iloc[index]


def predict_transaction(transaction):
    """
    Predict a single transaction.
    """

    # Convert Series to DataFrame
    features = pd.DataFrame([transaction])

    # Remove target column
    if "Class" in features.columns:
        features = features.drop(columns=["Class"])

    # Scale features
    features = scaler.transform(features)

    # Predict
    prediction = model.predict(features)[0]

    probability = model.predict_proba(features)[0][1]

    return prediction, probability


def predict_dataframe(df_input):
    """
    Predict fraud for an uploaded dataframe.
    """

    data = df_input.copy()

    # Remove target column if present
    if "Class" in data.columns:
        data = data.drop(columns=["Class"])

    scaled = scaler.transform(data)

    prediction = model.predict(scaled)

    probability = model.predict_proba(scaled)[:, 1]

    result = df_input.copy()

    result["Prediction"] = prediction
    result["Fraud Probability"] = probability

    return result