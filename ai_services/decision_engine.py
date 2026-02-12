def route(amount, fraud_score):
    if amount <= 30000 and fraud_score < 50:
        return "AUTO_PROCESS"
    return "ADMIN_REVIEW"
