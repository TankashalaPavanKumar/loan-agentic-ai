from typing import TypedDict

from langgraph.graph import StateGraph, END

from app.agents.applicant_agent import evaluate_profile
from app.agents.risk_agent import calculate_risk
from app.agents.decision_agent import make_decision
from app.agents.compliance_agent import audit_result


class LoanState(TypedDict):
    application: dict
    profile: dict
    risk: dict
    decision: str
    audit: dict


# -----------------------------
# AGENT NODES
# -----------------------------

def applicant_node(state):

    profile = evaluate_profile(
    state["application"]
)

    return {
    "profile": profile
}


def risk_node(state):

    risk = calculate_risk(
    state["application"]
)

    return {
    "risk": risk
}


def decision_node(state):

    decision = make_decision(
    state["application"],
    state["profile"],
    state["risk"]
)

    return {
    "decision": decision
}


def compliance_node(state):

    audit = audit_result(
    state["application"],
    state["decision"]
)

    return {
    "audit": audit
}


# -----------------------------
# CONDITIONAL ROUTING
# -----------------------------

def decision_router(state):

    decision_text = str(state["decision"]).upper()

    if "APPROVED" in decision_text:
    return "approved"
    
    elif "REJECTED" in decision_text:
    return "rejected"

    else:
    return "manual_review"


# -----------------------------
# BUILD GRAPH
# -----------------------------

workflow = StateGraph(LoanState)

workflow.add_node(
    "ApplicantAgent",
    applicant_node
)

workflow.add_node(
    "RiskAgent",
    risk_node
)

workflow.add_node(
    "DecisionAgent",
    decision_node
)

workflow.add_node(
    "ComplianceAgent",
    compliance_node
)

# ENTRY
workflow.set_entry_point(
    "ApplicantAgent"
)

# FLOW
workflow.add_edge(
    "ApplicantAgent",
    "RiskAgent"
)

workflow.add_edge(
    "RiskAgent",
    "DecisionAgent"
)
# CONDITIONAL ROUTING

workflow.add_conditional_edges(
    "DecisionAgent",
    decision_router,
    {
    "approved": "ComplianceAgent",
    "rejected": "ComplianceAgent",
    "manual_review": "ComplianceAgent"
    }
)

workflow.add_edge(
    "ComplianceAgent",
    END
)

graph = workflow.compile()