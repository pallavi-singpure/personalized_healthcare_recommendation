import joblib
import pandas as pd

# Load trained model
model = joblib.load("healthcare_model.pkl")

THRESHOLD = 0.30   # Healthcare-safe threshold

def predict_patient(data):
    """
    data: dict with keys - Recency, Frequency, Monetary, Time
    """
    df = pd.DataFrame([data])

    prob = model.predict_proba(df)[0][1]
    prediction = 1 if prob >= THRESHOLD else 0

    return prediction, float(prob)
