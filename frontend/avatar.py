import os

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

def get_avatar(emotion):
    avatar_map = {
        "joy": "happy.png",
        "sadness": "sad.png",
        "anger": "angry.png",
        "love": "love.png",
        "surprise": "surprise.png",
        "neutral": "neutral.png"
    }

    filename = avatar_map.get(emotion, "neutral.png")

    return os.path.join(PROJECT_ROOT, "assets", filename)