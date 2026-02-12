def interpret_damage(labels, severity):

    if not labels:
        return "No visible external vehicle damage detected."

    text_parts = []

    if any("scratch" in l.lower() for l in labels):
        text_parts.append(
            "Surface scratch marks detected on the vehicle exterior."
        )

    if any("dent" in l.lower() for l in labels):
        text_parts.append(
            "Body panel dent deformation detected."
        )

    if any("crack" in l.lower() for l in labels):
        text_parts.append(
            "Crack or fracture pattern detected — possible structural impact."
        )

    if any("glass" in l.lower() or "windscreen" in l.lower() for l in labels):
        text_parts.append(
            "Glass or windscreen damage detected."
        )

    if severity == "high":
        text_parts.append(
            "Damage severity is high and may require part replacement."
        )
    elif severity == "medium":
        text_parts.append(
            "Damage severity is moderate and likely repairable."
        )
    else:
        text_parts.append(
            "Damage severity appears minor and cosmetic."
        )

    return " ".join(text_parts)
