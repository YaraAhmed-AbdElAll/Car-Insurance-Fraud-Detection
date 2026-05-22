from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

# Load your trained model
model = pickle.load(open("D:/AI projects/Car Insurance Fraud Detection/models/fraud_detection_model.pkl", "rb"))
print("Model loaded")

app = FastAPI(title="Vehicle Insurance Fraud Detection API")


   
FEATURES = [
'policy_deductible',
'policy_annual_premium',
'insured_age',
'insured_sex',
'insured_education_level',
'incident_severity',
'incident_hour_of_the_day',
'number_of_vehicles_involved',
'bodily_injuries',
'witnesses',
'police_report_available',
'claim_amount',
'total_claim_amount',
'insured_occupation_Doctor',
'insured_occupation_Engineer',
'insured_occupation_Lawyer',
'insured_occupation_Manager',
'insured_occupation_Sales',
'insured_occupation_Teacher',
'insured_occupation_Technician',
'incident_type_Parked Car',
'incident_type_Single Vehicle Collision',
'incident_type_Vehicle Theft',
'authorities_contacted_Fire',
'authorities_contacted_Police',
'authorities_contacted_Unknown'
]


class ClaimData(BaseModel):
    data: dict  

@app.post("/predict")
def predict_fraud(claim: ClaimData):
    # Arrange features in correct order
    features = np.array([[claim.data.get(f, 0) for f in FEATURES]])
    
    prob = model.predict_proba(features)[0][1]
    prediction = int(prob >= 0.4)
    
    return {
        "fraud_probability": float(prob),
        "prediction": "Fraud" if prediction == 1 else "Not Fraud"
    }