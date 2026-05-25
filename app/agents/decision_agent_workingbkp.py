def make_decision(application, profile, risk):
    credit_score = application["credit_score"]

    risk_score = risk["risk_score"]
    if credit_score >= 700 and risk_score < 50:

        return {
    "decision": "APPROVED",
    "confidence": 95,
    "reason": "Low financial risk"
}
    return {
        "decision": "REJECTED",
        "confidence": 85,
        "reason": "High financial risk"
    }