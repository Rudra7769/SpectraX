from .damage_detection import detect_damage
from .fraud_engine import fraud_score
from .decision_engine import route
from .policy_ocr import extract_policy_fields
from .policy_verifier import verify_policy_advanced
from .report_generator import make_report


def run_pipeline(vehicle_image_path, claim_amount, policy_image_path):

    # =========================
    # 1️⃣ DAMAGE DETECTION
    # =========================
    print("AI Stage: Damage detection")
    dmg = detect_damage(vehicle_image_path)

    severity = dmg["severity"]
    confidence = dmg["confidence"]
    labels = dmg.get("labels", [])

    confidence_pct = int(confidence * 100)

    severity_score_map = {
        "low": 30,
        "medium": 65,
        "high": 90
    }
    severity_score = severity_score_map.get(severity, 50)

    # =========================
    # 2️⃣ POLICY OCR
    # =========================
    print("AI Stage: Policy OCR")
    policy_fields = extract_policy_fields(policy_image_path)

    policy_number = policy_fields["policy_number"]
    vehicle_number = policy_fields["vehicle_number"]

    if not policy_number:
        report = make_report(
            severity,
            confidence_pct,
            "high",
            "REJECT",
            labels,
            False,
            "Policy number not readable from image"
        )

        return {
            "status": "REJECTED",
            "policy_verified": False,
            "summary": report
        }

    print("Extracted Policy:", policy_number)
    print("Extracted Vehicle:", vehicle_number)

    # =========================
    # 3️⃣ ADVANCED POLICY VERIFICATION
    # =========================
    print("AI Stage: Policy verification")

    policy_ok, policy_reason = verify_policy_advanced(
        policy_number,
        vehicle_number,
        claim_amount
    )

    if not policy_ok:
        report = make_report(
            severity,
            confidence_pct,
            "high",
            "REJECT",
            labels,
            False,
            policy_reason
        )

        return {
            "status": "REJECTED",
            "policy_verified": False,
            "summary": report
        }

    # =========================
    # 4️⃣ FRAUD SCORING
    # =========================
    print("AI Stage: Fraud scoring")
    fraud_val, fraud_level = fraud_score(claim_amount, severity)

    # =========================
    # 5️⃣ ROUTING DECISION
    # =========================
    print("AI Stage: Routing decision")
    decision_route = route(claim_amount, fraud_val)

    # =========================
    # 6️⃣ REPORT GENERATION
    # =========================
    report = make_report(
        severity,
        confidence_pct,
        fraud_level,
        decision_route,
        labels,
        True
    )

    # =========================
    # 7️⃣ FINAL OUTPUT
    # =========================
    return {
        "status": "OK",
        "policy_verified": True,
        "policy_number": policy_number,
        "severity": severity.upper(),
        "severity_score": severity_score,
        "confidence_percent": confidence_pct,
        "fraud_risk": fraud_level.upper(),
        "route": decision_route,
        "summary": report
    }
