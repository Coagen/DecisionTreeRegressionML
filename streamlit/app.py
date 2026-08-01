import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Employee Satisfaction Prediction",
    page_icon="👨‍💼",
    layout="centered"
)

# ==========================================
# LOAD MODEL
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

model = joblib.load(
    BASE_DIR / "model" / "decision_tree_satisfaction.pkl"
)

# ==========================================
# TITLE
# ==========================================

st.title("👨‍💼 Employee Satisfaction Prediction")

st.write(
    "Fill in the employee information below to estimate the employee satisfaction level."
)

# ==========================================
# USER INPUTS
# ==========================================

last_evaluation = st.slider(
    "Last Evaluation",
    0.0,
    1.0,
    0.75,
    0.01
)

number_project = st.number_input(
    "Number of Projects",
    min_value=1,
    max_value=10,
    value=4
)

average_montly_hours = st.number_input(
    "Average Monthly Hours",
    min_value=50,
    max_value=350,
    value=200
)

time_spend_company = st.number_input(
    "Years at Company",
    min_value=1,
    max_value=20,
    value=3
)

work_accident = st.selectbox(
    "Work Accident",
    ["No", "Yes"]
)

promotion_last_5years = st.selectbox(
    "Promotion in Last 5 Years",
    ["No", "Yes"]
)

dept = st.selectbox(
    "Department",
    [
        "sales",
        "accounting",
        "hr",
        "technical",
        "support",
        "management",
        "IT",
        "product_mng",
        "marketing",
        "RandD"
    ]
)

salary = st.selectbox(
    "Salary Level",
    [
        "low",
        "medium",
        "high"
    ]
)

# Convert Yes/No to 1/0

work_accident = 1 if work_accident == "Yes" else 0

promotion_last_5years = (
    1 if promotion_last_5years == "Yes" else 0
)

# ==========================================
# PREDICT
# ==========================================

if st.button("Predict Satisfaction"):

    input_data = pd.DataFrame([{

        "last_evaluation": last_evaluation,

        "number_project": number_project,

        "average_montly_hours": average_montly_hours,

        "time_spend_company": time_spend_company,

        "Work_accident": work_accident,

        "promotion_last_5years": promotion_last_5years,

        "dept": dept,

        "salary": salary

    }])

    prediction = model.predict(input_data)

    st.success(
        f"Predicted Satisfaction Level: {prediction[0]:.2f}"
    )

    st.divider()

    st.subheader("Input Summary")

    st.dataframe(input_data)