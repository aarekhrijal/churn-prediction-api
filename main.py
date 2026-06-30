from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()

model = joblib.load('churn_model_final.pkl')

class Customer(BaseModel):
    SeniorCitizen: int
    Partner: int
    Dependents: int
    tenure: int
    PhoneService: int
    OnlineSecurity: int
    OnlineBackup: int
    DeviceProtection: int
    TechSupport: int
    StreamingTV: int
    StreamingMovies: int
    Contract: int
    PaperlessBilling: int
    MonthlyCharges: float
    TotalCharges: float
    InternetService_Fiber_optic: int
    InternetService_No: int
    PaymentMethod_Credit_card: int
    PaymentMethod_Electronic_check: int
    PaymentMethod_Mailed_check: int

@app.post("/predict")
def predict(customer: Customer):
    data = customer.dict()
    
    avg_monthly_spend = data['TotalCharges'] / (data['tenure'] + 1)
    total_services = sum([
        data['OnlineSecurity'] == 2, data['OnlineBackup'] == 2,
        data['DeviceProtection'] == 2, data['TechSupport'] == 2,
        data['StreamingTV'] == 2, data['StreamingMovies'] == 2
    ])
    
    row = [[
        data['SeniorCitizen'], data['Partner'], data['Dependents'], data['tenure'],
        data['PhoneService'], data['OnlineSecurity'], data['OnlineBackup'],
        data['DeviceProtection'], data['TechSupport'], data['StreamingTV'],
        data['StreamingMovies'], data['Contract'], data['PaperlessBilling'],
        data['MonthlyCharges'], data['TotalCharges'], data['InternetService_Fiber_optic'],
        data['InternetService_No'], data['PaymentMethod_Credit_card'],
        data['PaymentMethod_Electronic_check'], data['PaymentMethod_Mailed_check'],
        avg_monthly_spend, total_services
    ]]
    
    prob = model.predict_proba(row)[0][1]
    prediction = "Will Churn" if prob > 0.5 else "Will Stay"
    
    return {"prediction": prediction, "churn_probability": round(float(prob), 4)}