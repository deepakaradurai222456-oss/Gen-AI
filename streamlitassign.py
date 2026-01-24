import streamlit as st

# Constant total weeks
TOTAL_WEEKS = 8

# Title
st.title("📘 AI Course Progress Tracker (8 Weeks Program)")
st.write("WELCOME SOCIAL EAGLES SE-AI-B5 Track your learning journey week by week and stay motivated!")

# Input: completed weeks
completed_weeks = st.number_input(
    "Enter number of weeks completed:",
    min_value=0,
    max_value=TOTAL_WEEKS,
    value=1
)

# Button
if st.button("Check Progress"):

    progress_percentage = (completed_weeks / TOTAL_WEEKS) * 100
    remaining_weeks = TOTAL_WEEKS - completed_weeks

    # Progress bar
    st.progress(progress_percentage / 100)

    # Results
    st.success(f"✅ You have completed **{progress_percentage:.2f}%** of the course.")
    st.info(f"📅 Remaining weeks: **{remaining_weeks}**")

    # Motivation logic (week-based)
    if progress_percentage < 25:
        st.success(
            "🌱 You’ve started your journey — that itself is a big achievement. "
            "Focus on understanding the basics and building consistency."
        )

    elif progress_percentage < 50:
        st.success(
            "🚀 Good progress! You’re settling into the learning flow. "
            "Regular practice will strengthen your foundation."
        )

    elif progress_percentage < 75:
        st.success(
            "🔥 Strong work! You’re more than halfway through the program. "
            "Your commitment is clearly visible — keep it up."
        )

    elif progress_percentage < 100:
        st.success(
            "⏳ Almost there! You’re in the final phase of the course. "
            "Stay focused — completion is very close."
        )

    else:  # 100% completed
        st.balloons()
        st.success(
            "🏆 Congratulations! You’ve successfully completed the 8-week AI program. "
            "You now have solid GenAI fundamentals — continue building projects and applying your skills!"
        )
