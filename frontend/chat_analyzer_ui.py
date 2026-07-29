import streamlit as st
import plotly.express as px
import pandas as pd

from backend.chat_analyzer import analyze_chat
from backend.pdf_export import export_pdf

def show_chat_analyzer():

    st.header("📊 AI Chat Analyzer")

    uploaded_file = st.file_uploader(
        "Upload Chat (.txt)",
        type=["txt"]
    )

    chat = ""

    if uploaded_file is not None:

        st.success("✅ File Selected")

        st.write("📄 Filename:", uploaded_file.name)

        chat = uploaded_file.read().decode("utf-8")

        st.text_area(
            "Conversation Preview",
            chat,
            height=200
        )

    st.write("### OR")

    manual_chat = st.text_area(
        "Paste Conversation",
        height=300
    )

    if manual_chat.strip():
        chat = manual_chat

    if st.button("🚀 Analyze Chat"):

        if not chat.strip():
            st.warning("Please upload or paste a conversation.")
            return

        result = analyze_chat(chat)

        relationship = result["relationship"]

        st.success("✅ Analysis Complete!")

        # =====================================================
        # METRICS
        # =====================================================

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "💬 Messages",
                result["messages"]
            )

        with col2:
            st.metric(
                "😊 Emotion",
                result["dominant_emotion"].title()
            )

        with col3:
            st.metric(
                "📈 Sentiment",
                result["sentiment"].title()
            )

        st.divider()

        col4, col5, col6 = st.columns(3)

        with col4:

            if result["toxicity"] == "toxic":
                st.error("🛡️ Toxicity: High")
            else:
                st.success("🛡️ Toxicity: Low")

        with col5:
            st.metric(
                "❤️ Relationship",
                f"{relationship['score']}/100"
            )

        with col6:
            st.metric(
                "🤝 Status",
                relationship["status"]
            )

        # =====================================================
        # OVERALL SCORE
        # =====================================================

        st.divider()

        st.subheader("🏆 Overall Communication Score")

        st.progress(relationship["score"] / 100)

        st.metric(
            "Overall Score",
            f"{relationship['score']}/100"
        )

        # =====================================================
        # EMOTION DISTRIBUTION
        # =====================================================

        st.divider()

        st.subheader("😊 Emotion Distribution")

        distribution = result["emotion_distribution"]

        total = sum(distribution.values())

        emoji_map = {
            "joy": "😊",
            "sadness": "😢",
            "anger": "😠",
            "fear": "😨",
            "love": "❤️",
            "surprise": "😲"
        }

        for emotion, count in distribution.items():

            percentage = count / total

            emoji = emoji_map.get(emotion, "🙂")

            st.write(
                f"{emoji} **{emotion.title()}** ({count})"
            )

            st.progress(percentage)

        # =====================================================
        # DONUT CHART
        # =====================================================

        st.divider()

        st.subheader("📈 Emotion Distribution Chart")

        df = pd.DataFrame({

            "Emotion": list(distribution.keys()),
            "Count": list(distribution.values())

        })

        fig = px.pie(
            df,
            names="Emotion",
            values="Count",
            hole=0.5,
            title="Emotion Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # =====================================================
        # AI SUMMARY
        # =====================================================

        st.divider()

        st.subheader("🤖 AI Summary")

        summary = f"""
The conversation contains **{result['messages']} messages**.

😊 **Dominant Emotion:** {result['dominant_emotion'].title()}

📈 **Sentiment:** {result['sentiment'].title()}

🛡️ **Toxicity:** {result['toxicity'].title()}

❤️ **Relationship Score:** {relationship['score']}/100

🤝 **Relationship Status:** {relationship['status']}
"""

        st.info(summary)

        # =====================================================
        # RELATIONSHIP ANALYSIS
        # =====================================================

        st.divider()

        st.subheader("❤️ Relationship Analysis")

        st.success(
            f"""
### {relationship['status']}

**Relationship Score:** {relationship['score']}/100

**Communication Quality:** {result['communication_score']}
"""
        )

        st.progress(
            relationship["score"] / 100
        )

        # =====================================================
        # AI RECOMMENDATIONS
        # =====================================================

        st.divider()

        st.subheader("🤖 AI Recommendations")

        score = relationship["score"]

        if score >= 90:

            st.success("""
### 🎉 Excellent Communication

✅ Continue maintaining this positive tone.

✅ Keep asking engaging questions.

✅ Appreciate each other's efforts.

✅ Continue supporting each other.
""")

        elif score >= 75:

            st.info("""
### 👍 Strong Communication

• Respond more frequently.

• Show empathy.

• Ask follow-up questions.

• Keep conversations engaging.
""")

        elif score >= 60:

            st.warning("""
### 🙂 Good Communication

• Improve response quality.

• Be more supportive.

• Reduce misunderstandings.

• Express appreciation more often.
""")

        else:

            st.error("""
### ⚠ Relationship Needs Improvement

• Avoid toxic language.

• Listen carefully.

• Respect each other's opinions.

• Communicate politely.

• Spend more time understanding each other.
""")

        st.divider()

        st.subheader("🧠 AI Communication Report")

        st.markdown(result["ai_report"])

        pdf_file = export_pdf(result)

        with open(pdf_file, "rb") as file:
            st.download_button(
                label="📄 Download PDF Report",
                data=file,
                file_name="AI_Chat_Report.pdf",
                mime="application/pdf",
            )