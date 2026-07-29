import joblib

MODEL_PATH = "ml/toxicity/saved_models/toxicity_model.pkl"

model = joblib.load(MODEL_PATH)

def predict_toxicity(text):
    """
    Predict whether a message is toxic or non-toxic.
    """

    prediction = model.predict([text])[0]

    return prediction