from typing import TypedDict

from langgraph.graph import StateGraph, END

from app.agents.applicant_agent import evaluate_profile
from app.agents.risk_agent import calculate_risk
from app.agents.decision_agent import make_decision

class LoanState(TypedDict):
    applicant_data: dict
    profile: dict
    risk: dict
    decision: dict
    workflow: list

def profile_node(state: LoanState):
        profile = evaluate_profile(
              state["applicant_data"]
        )
        state["profile"] = profile

        state["workflow"].append(
              "Applicant Agent Completed"
        )
        return state

def risk_node(state: LoanState):
      risk = calculate_risk(
            state["applicant_data"]
      )
      state["risk"] = risk

      state["workflow"].append(
            "Risk Agent Completed"
      )
      return state

def decision_node(state: LoanState):
      decision = make_decision(
            state["applicant_data"],
            state["profile"],
            state["risk"]
      )
      state["decision"] = decision

      state["workflow"].append(
            "Decision Agent Completed"
      )
      return state

workflow = StateGraph(LoanState)
workflow.add_node(
      "profile_agent",
      profile_node
)

workflow.add_node(
      "risk_agent",
      risk_node
)

workflow.add_node(
    "decision_agent",
      decision_node
)

workflow.set_entry_point(
      "profile_agent"
)

workflow.add_edge(
      "profile_agent",
      "risk_agent"
)

workflow.add_edge(
      "risk_agent",
      "decision_agent"
)

workflow.add_edge(
     "decision_agent",
      END
)

graph = workflow.compile()