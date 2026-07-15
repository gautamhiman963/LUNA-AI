import streamlit as st


def show_analysis(analysis):

    st.divider()

    st.subheader("📊 Conversation Analysis")

    st.metric(
        "Overall Score",
        f"{analysis['overall']}%"
    )

    metrics = [
        ("Confidence", "confidence"),
        ("Friendliness", "friendliness"),
        ("Respect", "respect"),
        ("Clarity", "clarity"),
        ("Empathy", "empathy")
    ]

    for title, key in metrics:

        st.write(title)

        st.progress(
            analysis[key] / 100
        )

        st.write(f"{analysis[key]}%")

    st.success("### ✅ Strengths")

    for item in analysis["strengths"]:
        st.write("•", item)

    st.warning("### 🔥 Improvements")

    for item in analysis["improvements"]:
        st.write("•", item)

    st.info(
        f"💡 Better Version:\n\n{analysis['better_message']}"
    )