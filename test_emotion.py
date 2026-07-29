from backend.emotion import detect_emotion

examples = [
    "I am extremely happy today!",
    "I feel lonely.",
    "You made me angry.",
    "I love talking with you.",
    "I'm scared.",
    "Wow! That's amazing."
]

for text in examples:
    emotion, emoji, score = detect_emotion(text)

    print("=" * 50)
    print("Message :", text)
    print("Emotion :", emotion)
    print("Emoji   :", emoji)
    print("Score   :", score)