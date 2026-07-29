def calculate_relationship(
    emotion,
    sentiment,
    toxicity,
    messages
):
    """
    Returns:
        score (0-100)
        status
        communication_quality
    """

    score = 0

    # ------------------------
    # Emotion Score
    # ------------------------

    positive_emotions = [
        "joy",
        "love",
        "surprise"
    ]

    neutral_emotions = [
        "fear"
    ]

    negative_emotions = [
        "sadness",
        "anger"
    ]

    if emotion in positive_emotions:
        score += 35

    elif emotion in neutral_emotions:
        score += 20

    elif emotion in negative_emotions:
        score += 10

    # ------------------------
    # Sentiment Score
    # ------------------------

    if sentiment == "positive":
        score += 35
    else:
        score += 10

    # ------------------------
    # Toxicity Score
    # ------------------------

    if toxicity == "non-toxic":
        score += 20
    else:
        score += 0

    # ------------------------
    # Conversation Length
    # ------------------------

    if messages >= 20:
        score += 10

    elif messages >= 10:
        score += 7

    elif messages >= 5:
        score += 5

    else:
        score += 2

    score = min(score, 100)

    # ------------------------
    # Relationship Status
    # ------------------------

    if score >= 90:
        status = "❤️ Excellent"

    elif score >= 75:
        status = "💖 Strong"

    elif score >= 60:
        status = "😊 Good"

    elif score >= 40:
        status = "😐 Average"

    else:
        status = "💔 Weak"

    # ------------------------
    # Communication Quality
    # ------------------------

    if score >= 90:
        quality = "Excellent"

    elif score >= 75:
        quality = "Very Good"

    elif score >= 60:
        quality = "Good"

    elif score >= 40:
        quality = "Average"

    else:
        quality = "Poor"

    return score, status, quality