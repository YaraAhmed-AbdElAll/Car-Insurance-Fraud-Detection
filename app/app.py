import streamlit as st
import requests

st.set_page_config(page_title="Fraud Detection", page_icon="🚗")

st.title("Vehicle Insurance Fraud Detection🚗")
st.write("Enter claim information to predict if the claim is fraudulent.")


col1, col2 = st.columns(2)

with col1:
    policy_deductible = st.number_input("Policy Deductible", min_value=0)
    policy_annual_premium = st.number_input("Policy Annual Premium", min_value=0)
    insured_age = st.number_input("Insured Age", min_value=18, max_value=100)

    insured_sex = st.selectbox("Insured Sex", ["Female", "Male"])
    insured_sex = 1 if insured_sex == "Male" else 0

    incident_severity = st.selectbox(
        "Incident Severity",
        ["Minor", "Major", "Total Loss"]
    )

    severity_map = {
        "Minor":0,
        "Major":1,
        "Total Loss":2
    }

    incident_severity = severity_map[incident_severity]

with col2:
    number_of_vehicles_involved = st.slider("Vehicles Involved",1,4)
    witnesses = st.slider("Witnesses",0,5)

    claim_amount = st.number_input("Claim Amount", min_value=0)
    total_claim_amount = st.number_input("Total Claim Amount", min_value=0)

    authorities = st.selectbox(
        "Authorities Contacted",
        ["Police","Fire","Unknown"]
    )

    authorities_police = 1 if authorities=="Police" else 0
    authorities_fire = 1 if authorities=="Fire" else 0
    authorities_unknown = 1 if authorities=="Unknown" else 0


st.divider()

if st.button("🔍 Predict Fraud"):

    data = {
        "policy_deductible":policy_deductible,
        "policy_annual_premium":policy_annual_premium,
        "insured_age":insured_age,
        "insured_sex":insured_sex,
        "insured_education_level":0,
        "incident_severity":incident_severity,
        "incident_hour_of_the_day":12,
        "number_of_vehicles_involved":number_of_vehicles_involved,
        "bodily_injuries":0,
        "witnesses":witnesses,
        "police_report_available":1,
        "claim_amount":claim_amount,
        "total_claim_amount":total_claim_amount,

        "insured_occupation_Doctor":0,
        "insured_occupation_Engineer":0,
        "insured_occupation_Lawyer":0,
        "insured_occupation_Manager":0,
        "insured_occupation_Sales":0,
        "insured_occupation_Teacher":0,
        "insured_occupation_Technician":0,

        "incident_type_Parked Car":0,
        "incident_type_Single Vehicle Collision":1,
        "incident_type_Vehicle Theft":0,

        "authorities_contacted_Fire":authorities_fire,
        "authorities_contacted_Police":authorities_police,
        "authorities_contacted_Unknown":authorities_unknown
    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json={"data":data}
    )

    result = response.json()

    st.subheader("Prediction Result📊")

    st.metric("Fraud Probability", round(result["fraud_probability"],3))

    if result["prediction"]=="Fraud":
        st.error("Fraud Detected⚠️")
    else:
        st.success("Not Fraud✅")