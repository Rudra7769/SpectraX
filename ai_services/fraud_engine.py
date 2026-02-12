def fraud_score(amount, severity):

    score = 0

    limits = {
        "low": 15000,
        "medium": 40000,
        "high": 90000
    }

    if amount > limits.get(severity, 30000):
        score += 35

    if amount > 100000:
        score += 25

    if score < 30:
        level = "low"
    elif score < 60:
        level = "medium"
    else:
        level = "high"

    return score, level
