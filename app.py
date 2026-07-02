import streamlit as st
import joblib
import pandas as pd

model = joblib.load("models/salary_predictor.pkl")

st.set_page_config(
    page_title="SmartPlacement AI",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 SmartPlacement AI")
st.subheader("Predict Student Salary Package")

age = st.number_input("Age", 18, 30, 21)
gender = st.selectbox("Gender", ["Male", "Female"])
cgpa = st.slider("CGPA", 0.0, 10.0, 8.0)

internships_count = st.number_input("Internships", 0, 10, 1)
projects_count = st.number_input("Projects", 0, 20, 3)
certifications_count = st.number_input("Certifications", 0, 20, 2)

coding_skill_score = st.slider("Coding Skill Score", 0, 100, 75)
aptitude_score = st.slider("Aptitude Score", 0, 100, 75)
communication_skill_score = st.slider("Communication Skill Score", 0, 100, 75)

if st.button("Predict Salary Package"):

    gender = 1 if gender == "Male" else 0

    input_data = pd.DataFrame([[
        age,
        gender,
        cgpa,
        0,
        1,
        internships_count,
        projects_count,
        certifications_count,
        coding_skill_score,
        aptitude_score,
        communication_skill_score,
        75,
        1,
        5,
        500,
        75,
        90,
        0,
        70,
        70,
        1,
        7,
        4
    ]])

    prediction = model.predict(input_data)[0]

    st.success(f"Predicted Salary Package: {prediction:.2f} LPA")