def calculate_risk(application):
    dti=(
        application["liabilities"] # pyright: ignore[reportUndefinedVariable]
        / application["income"] # pyright: ignore[reportUndefinedVariable]
    )

    risk_score = 20
 
    if dti > 0.5: # type: ignore
        risk_score += 40

    return {
   "risk_score": risk_score,
   "dti": round(dti, 2) # type: ignore
}