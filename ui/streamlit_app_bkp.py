import streamlit as st
import requests

st.title("Agentic AI Loan Approval System")

applicant_id = st.text_input("Applicant ID")
age = st.number_input("Age", 18, 100)
income = st.number_input("Income")
employment_type = st.selectbox(
 "Employment Type",
 ["Salaried", "Self-Employed"]
)

credit_score = st.number_input(
 "Credit Score",
 300,
 900
)

loan_amount = st.number_input("Loan Amount")
liabilities = st.number_input("Liabilities")
location = st.text_input("Location")

if st.button("Submit"):
    payload= {
    "applicant_id": applicant_id,
    "age": age,
    "income": income,
    "employment_type": employment_type,
    "credit_score": credit_score,
    "loan_amount": loan_amount,
    "liabilities": liabilities,
    "location": location
    }
    response = requests.post(
    "http://127.0.0.1:8000/submit-loan",
    json=payload
    )

    result= response.json()

    st.json(result) 