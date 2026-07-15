from transformers import pipeline

emotion_detector = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=1
)

emoji_map = {
    "joy": "😊",
    "sadness": "😔",
    "anger": "😡",
    "fear": "😨",
    "surprise": "😲",
    "love": "❤️",
    "neutral": "😐"
}


def detect_emotion(text):

    result = emotion_detector(text)

    emotion = result[0][0]["label"]
    score = result[0][0]["score"]

    emoji = emoji_map.get(emotion, "🙂")

    return emotion, emoji, score