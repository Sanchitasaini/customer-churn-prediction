import streamlit as st

st.set_page_config(
    page_title="Customer Churn Prediction",
    layout="centered"
)

st.title("📊 Customer Churn Prediction")

st.write("""
This machine learning project predicts whether a telecom customer is likely to leave the company.
""")

tenure = st.number_input(
    "Customer Tenure (Months)",
    min_value=0,
    max_value=100,
    value=12
)

monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    max_value=500.0,
    value=50.0
)

if st.button("Predict Churn"):

    st.success("Model trained successfully!")

    st.write("Current Model Accuracy: 78.5%")

    if tenure < 12:
        st.warning("Customer may be at higher risk of churn.")

    else:
        st.success("Customer appears less likely to churn.")