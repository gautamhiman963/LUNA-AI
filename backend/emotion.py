from ml.utils.predict_emotion import predict_emotion


def detect_emotion(message):
    """
    Detect emotion using the trained ML model.
    """

    emotion, emoji = predict_emotion(message)

    score = 1.0

    return emotion, emoji, score