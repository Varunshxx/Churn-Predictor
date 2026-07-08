"""
STREAMLIT DASHBOARD — interactive UI for the churn model.
"""
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Churn Predictor", layout="centered")
model = joblib.load("churn_model.joblib")

st.title("📉 Customer Churn Predictor")
st.caption("Enter a customer's details to estimate their churn risk.")

col1, col2 = st.columns(2)
with col1:
    tenure = st.slider("Tenure (months)", 0, 72, 12)
    monthly_charges = st.slider("Monthly Charges ($)", 18.0, 120.0, 70.0)
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
    payment = st.selectbox("Payment Method", [
        "Electronic check", "Mailed check",
        "Bank transfer (automatic)", "Credit card (automatic)"])
with col2:
    tech_support = st.selectbox("Tech Support", ["Yes", "No"])
    online_security = st.selectbox("Online Security", ["Yes", "No"])
    paperless = st.selectbox("Paperless Billing", ["Yes", "No"])
    partner = st.selectbox("Has Partner", ["Yes", "No"])
    senior = st.selectbox("Senior Citizen", [0, 1])

total_charges = monthly_charges * tenure

if st.button("Predict churn risk", type="primary"):
    data = {
        "gender": "Female", "SeniorCitizen": senior, "Partner": partner,
        "Dependents": "No", "tenure": tenure, "PhoneService": "Yes",
        "MultipleLines": "Yes", "InternetService": internet,
        "OnlineSecurity": online_security, "OnlineBackup": "No",
        "DeviceProtection": "No", "TechSupport": tech_support,
        "StreamingTV": "No", "StreamingMovies": "No", "Contract": contract,
        "PaperlessBilling": paperless, "PaymentMethod": payment,
        "MonthlyCharges": monthly_charges, "TotalCharges": total_charges,
    }
    service_cols = ["OnlineSecurity", "OnlineBackup", "DeviceProtection",
                     "TechSupport", "StreamingTV", "StreamingMovies"]
    data["num_services"] = sum(data[c] == "Yes" for c in service_cols)
    data["avg_monthly_spend"] = total_charges / tenure if tenure > 0 else monthly_charges
    data["tenure_bucket"] = (
        "0-6mo" if tenure <= 6 else "6-12mo" if tenure <= 12
        else "1-2yr" if tenure <= 24 else "2-4yr" if tenure <= 48 else "4-6yr"
    )

    row = pd.DataFrame([data])
    proba = model.predict_proba(row)[0, 1]

    st.metric("Churn probability", f"{proba:.1%}")
    if proba > 0.6:
        st.error("🔴 High risk — recommend proactive retention outreach")
    elif proba > 0.3:
        st.warning("🟡 Medium risk — monitor / consider a check-in")
    else:
        st.success("🟢 Low risk")