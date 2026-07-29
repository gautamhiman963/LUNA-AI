from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def export_pdf(report, filename="AI_Chat_Report.pdf"):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Chat Analysis Report</b>", styles["Title"]))

    story.append(Paragraph(f"Messages: {report['messages']}", styles["BodyText"]))
    story.append(Paragraph(f"Emotion: {report['dominant_emotion']}", styles["BodyText"]))
    story.append(Paragraph(f"Sentiment: {report['sentiment']}", styles["BodyText"]))
    story.append(Paragraph(f"Toxicity: {report['toxicity']}", styles["BodyText"]))
    story.append(
        Paragraph(
            f"Relationship Score: {report['relationship']['score']}/100",
            styles["BodyText"],
        )
    )
    story.append(
        Paragraph(
            f"Relationship Status: {report['relationship']['status']}",
            styles["BodyText"],
        )
    )
    story.append(
        Paragraph(
            f"Communication Quality: {report['communication_score']}",
            styles["BodyText"],
        )
    )

    story.append(Paragraph("<br/><b>AI Communication Report</b>", styles["Heading2"]))
    story.append(Paragraph(report["ai_report"], styles["BodyText"]))

    doc.build(story)

    return filename