from app.mcp.applicant_mcp import (
    get_applicant_history
)

def make_decision(
        application,
        profile,
        risk
):
    
    print("INSIDE DECISION AGENT")

    applicant_id = str(
        application.get(
            "applicant_id",
            "UNKNOWN"
        )
    )

    print("APPLICANT ID:")
    print(applicant_id)

    applicant_history = get_applicant_history(
        applicant_id
    )

    print("APPLICANT HISTORY:")
    print(applicant_history)

    credit_score = application.get(
        "credit_score",
        0
    )

    risk_score = risk.get(
        "risk_score",
        100
    )

    if (
        credit_score >= 700
        and risk_score < 50
        and applicant_history["defaults"] == 0
    ):
        decision = "APPROVED"

    else:
        decision = "REJECTED"

    return {
        "decision": decision,
        "applicant_history": applicant_history,
        "ai_reasoning":
        "MCP-based decision completed successfully"
    }