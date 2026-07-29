from ml.utils.predict_emotion import predict_emotion
from ml.sentiment.predict_sentiment import predict_sentiment
from ml.toxicity.predict_toxicity import predict_toxicity
from backend.relationship_engine import calculate_relationship

class ConversationEngine:

    def analyze(self, chat):

        emotion_count = {}

        lines = [
            line.strip()
            for line in chat.split("\n")
            if line.strip()
        ]

        full_chat = " ".join(lines)

        sentiment = predict_sentiment(full_chat)

        for line in lines:

            emotion, emoji = predict_emotion(line)

            emotion_count[emotion] = emotion_count.get(
                emotion,
                0
            ) + 1

        toxicity = predict_toxicity(full_chat)

        dominant = max(
            emotion_count,
            key=emotion_count.get
        )

        relationship_score, relationship_status, communication_quality = calculate_relationship(
            dominant,
            sentiment,
            toxicity,
            len(lines)
        )
        
        report = {

            "messages": len(lines),

            "dominant_emotion": dominant,

            "emotion_distribution": emotion_count,

            "sentiment": sentiment,

            "toxicity": toxicity,

            "relationship": {
                "score": relationship_score,
                "status": relationship_status
            },

            "communication_score": communication_quality,

            "reply_suggestions": []

        }

        return report


engine = ConversationEngine()