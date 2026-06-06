import streamlit as st
import pandas as pd
import joblib

# Page Config
st.set_page_config(
    page_title="Student Placement Predictor",
    page_icon="🎓",
    layout="wide"
)

# Load Model
model = joblib.load(
    "models/placement_model.pkl"
)

# Title
st.title(
    "🎓 Student Placement Prediction System"
)

st.write(
    "Predict placement chances and get personalized recommendations"
)

st.divider()

# Inputs
attendance = st.slider(
    "Attendance",
    0,
    100,
    80
)

study_hours = st.slider(
    "Study Hours",
    0,
    12,
    5
)

cgpa = st.slider(
    "CGPA",
    0.0,
    10.0,
    7.0
)

coding_score = st.slider(
    "Coding Score",
    0,
    100,
    70
)

aptitude_score = st.slider(
    "Aptitude Score",
    0,
    100,
    70
)

communication_skills = st.slider(
    "Communication Skills",
    1,
    10,
    7
)

technical_skills = st.slider(
    "Technical Skills",
    1,
    10,
    7
)

projects = st.slider(
    "Projects Completed",
    0,
    10,
    3
)

internship = st.selectbox(
    "Internship Experience",
    ["No", "Yes"]
)

internship_value = (
    1 if internship == "Yes" else 0
)

backlogs = st.slider(
    "Backlogs",
    0,
    10,
    0
)

# Predict
if st.button("Predict Placement"):

    student_data = pd.DataFrame(
        [[
            attendance,
            study_hours,
            cgpa,
            coding_score,
            aptitude_score,
            communication_skills,
            technical_skills,
            projects,
            internship_value,
            backlogs
        ]],
        columns=[
            "Attendance",
            "Study_Hours",
            "CGPA",
            "Coding_Score",
            "Aptitude_Score",
            "Communication_Skills",
            "Technical_Skills",
            "Projects",
            "Internship",
            "Backlogs"
        ]
    )

    prediction = model.predict(
        student_data
    )

    probability = model.predict_proba(
        student_data
    )

    placed_probability = (
        probability[0][1] * 100
    )

    performance_score = (
        coding_score +
        aptitude_score +
        (cgpa * 10)
    ) / 3

    st.subheader(
        "Prediction Result"
    )

    st.metric(
        "Placement Probability",
        f"{placed_probability:.2f}%"
    )

    st.metric(
        "Performance Score",
        f"{performance_score:.2f}"
    )

    if prediction[0] == 1:
        st.success(
            "🎉 Likely to be Placed"
        )
    else:
        st.error(
            "⚠️ Needs Improvement"
        )

    # Grade
    if performance_score >= 80:
        grade = "A"
    elif performance_score >= 70:
        grade = "B"
    elif performance_score >= 60:
        grade = "C"
    else:
        grade = "D"

    st.write(
        f"Student Grade: {grade}"
    )

    # Recommendations
    recommendations = []

    if coding_score < 60:
        recommendations.append(
            "Practice DSA daily."
        )

    if attendance < 75:
        recommendations.append(
            "Improve attendance."
        )

    if communication_skills < 6:
        recommendations.append(
            "Improve communication skills."
        )

    if technical_skills < 6:
        recommendations.append(
            "Improve technical skills."
        )

    if projects < 2:
        recommendations.append(
            "Build more projects."
        )

    if backlogs > 0:
        recommendations.append(
            "Clear backlogs."
        )

    st.subheader(
        "Recommendations"
    )

    if recommendations:
        for rec in recommendations:
            st.write(
                "✅",
                rec
            )
    else:
        st.success(
            "Excellent profile for placements!"
        )

    # Chart
    chart_data = pd.DataFrame({
        "Category": [
            "Coding",
            "Aptitude",
            "Communication",
            "Technical"
        ],
        "Score": [
            coding_score,
            aptitude_score,
            communication_skills * 10,
            technical_skills * 10
        ]
    })

    st.subheader(
        "Performance Chart"
    )

    st.bar_chart(
        chart_data.set_index(
            "Category"
        )
    )