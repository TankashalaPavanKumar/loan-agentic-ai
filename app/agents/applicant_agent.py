def evaluate_profile(application):
       income_stability = "HIGH"

       if application["income"] < 30000:  # pyright: ignore[reportUndefinedVariable]
        income_stability = "LOW"
       return {
"income_stability": income_stability,
"application_complete": True
       }