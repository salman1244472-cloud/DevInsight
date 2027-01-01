import joblib
from pathlib import Path

MODEL_PATH = Path(__file__).parent.parent / "week5" / "issue_classifier.joblib"

model = None


def load_model():
    global model

    if model is None:
        if MODEL_PATH.exists():
            model = joblib.load(MODEL_PATH)
            print("ML model loaded successfully.")
        else:
            print("ML model file not found.")

    return model
def predict_category(issue_text):
    loaded_model = load_model()

    if loaded_model is None:
        return None

    prediction = loaded_model.predict([issue_text])[0]

    return prediction 
def predict_with_confidence(issue_text):
    loaded_model = load_model()

    if loaded_model is None:
        return None, None

    probabilities = loaded_model.predict_proba([issue_text])[0]

    prediction = loaded_model.classes_[probabilities.argmax()]
    confidence = round(float(probabilities.max()) * 100, 2)

    return prediction, confidence 

def get_model_status():
    return model is not None       