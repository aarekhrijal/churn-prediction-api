import streamlit as st
import requests

st.set_page_config(page_title="Customer Churn Predictor", page_icon="📊")

st.title("📊 Customer Churn Prediction")
st.write("Enter customer details to predict if they're likely to churn.")

col1, col2 = st.columns(2)

with col1:
    senior = st.selectbox("Senior Citizen?", ["No", "Yes"])
    partner = st.selectbox("Has Partner?", ["No", "Yes"])
    dependents = st.selectbox("Has Dependents?", ["No", "Yes"])
    tenure = st.slider("Tenure (months)", 0, 72, 12)
    phone = st.selectbox("Phone Service?", ["No", "Yes"])
    contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
    paperless = st.selectbox("Paperless Billing?", ["No", "Yes"])
    monthly = st.number_input("Monthly Charges ($)", 0.0, 200.0, 70.0)
    total = st.number_input("Total Charges ($)", 0.0, 10000.0, 1000.0)

with col2:
    internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
    online_sec = st.selectbox("Online Security", ["No internet service", "No", "Yes"])
    online_backup = st.selectbox("Online Backup", ["No internet service", "No", "Yes"])
    device_prot = st.selectbox("Device Protection", ["No internet service", "No", "Yes"])
    tech_support = st.selectbox("Tech Support", ["No internet service", "No", "Yes"])
    streaming_tv = st.selectbox("Streaming TV", ["No internet service", "No", "Yes"])
    streaming_movies = st.selectbox("Streaming Movies", ["No internet service", "No", "Yes"])
    payment = st.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])

if st.button("Predict Churn"):
    payload = {
        "SeniorCitizen": 1 if senior == "Yes" else 0,
        "Partner": 1 if partner == "Yes" else 0,
        "Dependents": 1 if dependents == "Yes" else 0,
        "tenure": tenure,
        "PhoneService": 1 if phone == "Yes" else 0,
        "OnlineSecurity": {"No internet service": 0, "No": 1, "Yes": 2}[online_sec],
        "OnlineBackup": {"No internet service": 0, "No": 1, "Yes": 2}[online_backup],
        "DeviceProtection": {"No internet service": 0, "No": 1, "Yes": 2}[device_prot],
        "TechSupport": {"No internet service": 0, "No": 1, "Yes": 2}[tech_support],
        "StreamingTV": {"No internet service": 0, "No": 1, "Yes": 2}[streaming_tv],
        "StreamingMovies": {"No internet service": 0, "No": 1, "Yes": 2}[streaming_movies],
        "Contract": {"Month-to-month": 0, "One year": 1, "Two year": 2}[contract],
        "PaperlessBilling": 1 if paperless == "Yes" else 0,
        "MonthlyCharges": monthly,
        "TotalCharges": total,
        "InternetService_Fiber_optic": 1 if internet == "Fiber optic" else 0,
        "InternetService_No": 1 if internet == "No" else 0,
        "PaymentMethod_Credit_card": 1 if payment == "Credit card (automatic)" else 0,
        "PaymentMethod_Electronic_check": 1 if payment == "Electronic check" else 0,
        "PaymentMethod_Mailed_check": 1 if payment == "Mailed check" else 0,
    }
    
    response = requests.post("http://127.0.0.1:8000/predict", json=payload)
    result = response.json()
    
    if result["prediction"] == "Will Churn":
        st.error(f"⚠️ {result['prediction']} — Probability: {result['churn_probability']*100:.1f}%")
    else:
        st.success(f"✅ {result['prediction']} — Probability: {result['churn_probability']*100:.1f}%")