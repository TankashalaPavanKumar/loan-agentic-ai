from fastapi import FastAPI
from pydantic import BaseModel

from app.orchestration.langgraph_flow import graph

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
     initial_state = {
          "applicant_data": application.dict(),
          "profile": {},
          "risk": {},
          "decision": {},
          "workflow":[]
     }

     result = graph.invoke(
          initial_state
     )

     return {
          "workflow": result["workflow"],
          "profile": result["profile"],
          "risk": result["risk"],
          "decision": result["decision"]
     }