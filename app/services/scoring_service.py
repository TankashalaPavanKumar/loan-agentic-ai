def compute_risk_score(
    credit_score,
    income,
    liabilities
):

    score = 0

    # Credit score factor
    if credit_score >= 750:
     score += 10 
    
    elif credit_score >= 650:
     score += 30

    else:
     score += 60

    # Debt ratio
    dti = liabilities / income # type: ignore

    if dti > 0.7:
     score += 30 # type: ignore
    
    elif  dti > 0.5: 
     score += 15

    return score