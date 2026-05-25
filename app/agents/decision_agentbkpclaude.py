from app.services.claude_service import (
    generate_loan_reasoning
)

from app.mcp.applicant_mcp import (
    get_applicant_history
)

def make_decision(
        application,
        profile,
        risk
):
    
    print("\nAPPLICATION DATA:")
    print(application)
    applicant_id = application.get(
            "applicant_id",
            "UNKNOWN"
    )

    print("\nFINAL APPLICANT ID:")
    print(applicant_id)

    credit_score = application.get(
            "credit_score",
                0
            )
    risk_score = risk.get(
            "risk_score",
                100
            )
    applicant_history = get_applicant_history(
            str(applicant_id)
            )

    if (
                credit_score >= 700
                and risk_score < 50
                and applicant_history["defaults"] == 0
            ):
                decision = "APPROVED"
                confidence = 95

    else:
                decision = "REJECTED"
                confidence = 85

    prompt = f"""
    You are an enterprise AI loan approval assistant.
    Applicant ID:
    {applicant_id}
    Income:
    {application.get('income', 0)}
    Credit Score:
    {credit_score}
    Liabilities:
    {application.get('liabilities', 0)}
    
    Historical Loan Information:
    - Past Loans:
    {applicant_history['past_loans']}
    - Defaults:
    {applicant_history['defaults']}
    - Repayment Rating:
    {applicant_history['repayment_rating']}
    Final Decision:
    {decision}

    Explain the decision professionally.
    """
    try:
     ai_reasoning = generate_loan_reasoning(
            prompt
            )

    except Exception as e:
        ai_reasoning = (
            f"Claude API temporarily unavailable: {str(e)}"
        )

    return {
            "decision": decision,
            "confidence": confidence,
            "applicant_history": applicant_history,
            "ai_reasoning": ai_reasoning
        }