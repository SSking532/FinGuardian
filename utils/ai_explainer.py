import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")
else:
    model = None


def explain_prediction(transaction, prediction, probability):

    if model is None:
        return "❌ Gemini API key not found. Please add GEMINI_API_KEY to your .env file."

    prompt = f"""
You are an expert Financial Fraud Detection AI.

A Machine Learning model analyzed a credit card transaction.

Prediction:
{"Fraudulent" if prediction == 1 else "Genuine"}

Fraud Probability:
{probability*100:.2f}%

Transaction Details:

{transaction.to_string()}

Explain:

1. Why the model likely made this prediction.
2. Which transaction characteristics appear suspicious or normal.
3. What action should the bank or customer take.

Keep the explanation simple, professional and under 120 words.
"""

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"❌ Gemini Error: {str(e)}"