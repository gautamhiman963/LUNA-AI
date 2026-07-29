import joblib
import os

MODEL_PATH = "ml/saved_models/emotion_model.pkl"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "emotion_model.pkl not found. Train the model first."
    )

model = joblib.load(MODEL_PATH)


EMOJI = {
    "joy": "😊",
    "sadness": "😢",
    "anger": "😠",
    "fear": "😨",
    "love": "❤️",
    "surprise": "😲"
}


def predict_emotion(text):

    emotion = model.predict([text])[0]

    emoji = EMOJI.get(emotion, "🙂")

    return emotion, emoji