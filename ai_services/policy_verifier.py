import os
import json
from datetime import date, datetime

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, "policy_db.json")

def verify_policy_advanced(policy_number, vehicle_number, claim_amount):

    try:
        with open(DB_PATH) as f:
            db = json.load(f)
    except:
        return False, "Policy database unavailable"

    for p in db:

        if p["policy_number"] != policy_number:
            continue

        # 1️⃣ status check
        if p["status"] != "active":
            return False, "Policy not active"

        # 2️⃣ expiry check
        if p["valid_till"] < str(date.today()):
            return False, "Policy expired"

        # 3️⃣ vehicle match
        if vehicle_number and vehicle_number != p["vehicle"]:
            return False, "Vehicle number mismatch"

        # 4️⃣ coverage limit
        if claim_amount > p["coverage_limit"]:
            return False, "Claim exceeds coverage limit"

        # 5️⃣ claim type
        if p["claim_type"] != "vehicle":
            return False, "Claim type not covered"

        # 6️⃣ risk flag
        if p["risk_flag"]:
            return False, "Policy flagged high risk"

        # 7️⃣ duplicate lock
        if p["duplicate_lock"]:
            return False, "Duplicate claim lock active"

        # 8️⃣ minimum policy age (30 days)
        start = datetime.strptime(p["start_date"], "%Y-%m-%d").date()
        if (date.today() - start).days < 30:
            return False, "Policy too new for claim"

        return True, "VERIFIED"

    return False, "Policy not found"

    
