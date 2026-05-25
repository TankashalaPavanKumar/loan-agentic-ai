from fastapi import FastAPI
from pydantic import BaseModel

from app.agents.applicant_agent import evaluate_profile
from app.agents.risk_agent import calculate_risk
from app.agents.decision_agent import make_decision

app = FastAPI()


class LoanApplication(BaseModel):
     applicant_id: str
     age: int
     income: float
     employment_type: str
     credit_score: int
     loan_amount: float
     liabilities: float
     location: str


@app.get("/")
def home():

     return {
     "message": "Agentic AI Loan Approval System"
     }


@app.post("/submit-loan")
def submit_loan(application: LoanApplication):

     data = application.dict()
     profile = evaluate_profile(data)
     risk = calculate_risk(data)
     decision = make_decision(
     data,
     profile,
     risk
     )
     return {
     "profile": profile,
     "risk": risk,
     "decision": decision
     }