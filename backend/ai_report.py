from backend.ai import generate_reply


def generate_ai_report(chat, report):

    prompt = f"""
You are an expert AI Communication Coach.

Below is a conversation and its ML analysis.

=========================
Conversation
=========================

{chat}

=========================
Analysis
=========================

Messages: {report['messages']}

Dominant Emotion: {report['dominant_emotion']}

Sentiment: {report['sentiment']}

Toxicity: {report['toxicity']}

Relationship Score: {report['relationship']['score']}/100

Relationship Status: {report['relationship']['status']}

Communication Quality: {report['communication_score']}

=========================

Write a professional report with these sections:

# Overall Summary

# Strengths

# Weaknesses

# Suggestions

Keep the report concise (under 250 words).
"""

    return generate_reply(prompt)