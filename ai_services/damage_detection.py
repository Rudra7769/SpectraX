from roboflow import Roboflow
import os
rf = Roboflow(api_key=os.getenv("VGWHb6yEiKzzVryKvs0p"))


# 🔑 put your real key here
# rf = Roboflow(api_key="VGWHb6yEiKzzVryKvs0p")

# use exact project slug from roboflow page
project = rf.workspace().project("car-damage-detection-5ioys")
model = project.version(1).model


def detect_damage(image_path):
    try:
        res = model.predict(image_path).json()
        preds = res.get("predictions", [])

        if not preds:
            return {
                "severity": "low",
                "confidence": 0.2,
                "labels": []
            }

        conf = max(p["confidence"] for p in preds)
        labels = [p["class"] for p in preds]

        # severity mapping
        if conf > 0.80:
            sev = "high"
        elif conf > 0.50:
            sev = "medium"
        else:
            sev = "low"

        return {
            "severity": sev,
            "confidence": conf,
            "labels": labels
        }

    except Exception as e:
        print("Roboflow error:", e)
        return {
            "severity": "medium",
            "confidence": 0.5,
            "labels": []
        }
