import streamlit as st
import requests

st.title("Agentic AI Loan Approval System")

st.markdown(
    """
    ### AI-Powered Loan Decisioning System

    This system used:
    - LangGraph orchestration
    - MCP-based context retrieval
    - Claude Sonnet AI reasoning
    - Multi-agent decision workflows
    """
)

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
    try:
        result= response.json()
        st.success(
            f"Loan Decision: {result['decision']['decision']}"
        )
        st.subheader("Applicant History")

        st.json(
            result["decision"]["applicant_history"]
        )
        st.subheader("AI Reasoning")

        st.write(
            result["decision"]["ai_reasoning"]
        )

    except Exception as e:
        st.error(
            f"Backend Error: {response.text}"
        )