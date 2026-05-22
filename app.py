import streamlit as st

st.title("🎓 Student Pass Prediction")

st.write("Ứng dụng AI dự đoán sinh viên đậu/rớt")

study_hours = st.slider(
    "Study Hours",
    0.0,
    10.0,
    2.0
)

attendance = st.slider(
    "Attendance",
    0,
    100,
    70
)

assignment_score = st.slider(
    "Assignment Score",
    0,
    10,
    5
)

midterm_score = st.slider(
    "Midterm Score",
    0,
    10,
    5
)

if st.button("Predict"):

    total = (
        study_hours * 2
        + attendance * 0.05
        + assignment_score
        + midterm_score
    )

    if total >= 15:
        st.success("✅ PASS")
    else:
        st.error("❌ FAIL")
