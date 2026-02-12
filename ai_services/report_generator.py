from .damage_interpreter import interpret_damage


def make_report(severity, confidence_pct, fraud_level, route, labels, policy_ok, policy_reason=None):

    damage_desc = ", ".join(labels) if labels else "no visible damage"
    interpreted = interpret_damage(labels, severity)

    # policy message
    if policy_ok:
        policy_line = "Policy Verification: VERIFIED ✅ (from uploaded policy image)"
    else:
        policy_line = f"Policy Verification: FAILED ❌ — {policy_reason}"

    # decision text
    if route == "AUTO_PROCESS":
        decision_text = "Auto approved by AI rules"
    elif route == "ADMIN_REVIEW":
        decision_text = "Sent to admin for manual review"
    else:
        decision_text = "Claim rejected"

    return f"""
AI Claim Damage Analysis Report
--------------------------------

{policy_line}

Detected Damage Labels: {damage_desc}
Severity Level: {severity.upper()}
Confidence Score: {confidence_pct}%

Detailed Damage Interpretation:
{interpreted}

Fraud Risk: {fraud_level.upper()}
Decision: {decision_text}

Technical Note:
Damage type and severity are derived from AI vision detection and mapped to insurance assessment rules.
"""
