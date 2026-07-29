import joblib

MODEL_PATH = "ml/sentiment/saved_models/sentiment_model.pkl"

model = joblib.load(MODEL_PATH)

def predict_sentiment(text):
    """
    Predict sentiment of a text.

    Returns:
        positive / negative
    """
    return model.predict([text])[0]