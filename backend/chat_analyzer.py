from backend.intelligence.engine import engine
from backend.ai_report import generate_ai_report


def analyze_chat(chat):

    report = engine.analyze(chat)

    report["ai_report"] = generate_ai_report(chat, report)

    return report