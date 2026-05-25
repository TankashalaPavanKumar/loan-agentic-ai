from app.mcp.applicant_mcp import (
    get_applicant_history
)

from app.services.claude_service import (
    generate_loan_reasoning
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

    prompt = f"""
    Loan Application Analysis
    Applicant ID:
    {applicant_id}
    Credit Score:
    {credit_score}
    Risk Score:
    {risk_score}
    Past Loans:
    {applicant_history['past_loans']}
    Defaults:
    {applicant_history['defaults']}
    Repayment Rating:
    {applicant_history['repayment_rating']}
    Final Decision:
    {decision}

    Explain this decision professionally.
    """

    try:
        ai_reasoning = generate_loan_reasoning(
            prompt
        )

    except Exception as e:
        ai_reasoning = (
            f"Claude unavailable: {str(e)}"
        )

    return {
        "decision": decision,
        "applicant_history": applicant_history,
        "ai_reasoning":ai_reasoning
    }