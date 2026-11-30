
import joblib
import pandas as pd

MODEL_PATH = "models/freshtrack_model.joblib"

model = joblib.load(MODEL_PATH)


def predict_waste_risk(food_details):

    input_data = pd.DataFrame([food_details])

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]

    confidence = max(probabilities) * 100

    return {
        "risk": prediction,
        "confidence": round(confidence, 2)
    }
