
RISK_WEIGHTS = {
    "urgency": 10,
    "unrealistic_promises": 25,
    "payment_requests": 25,
    "sensitive_information": 30,
}


def calculate_risk(findings):
    """
    Calculate a preliminary risk indicator score.

    This score is not a probability of fraud.
    """

    detected_categories = {
        finding["category"]
        for finding in findings
        if finding.get("category") in RISK_WEIGHTS
    }

    score = sum(
        RISK_WEIGHTS[category]
        for category in detected_categories
    )

    score = min(score, 100)

    if score <= 24:
        level = "Low"
    elif score <= 49:
        level = "Medium"
    elif score <= 74:
        level = "High"
    else:
        level = "Critical"

    return {
        "risk_score": score,
        "risk_level": level,
        "detected_indicators": len(detected_categories),
        "message": (
            "This is a preliminary assessment, "
            "not proof of fraud or safety."
        )
    }
