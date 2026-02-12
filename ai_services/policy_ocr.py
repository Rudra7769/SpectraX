import pytesseract
from PIL import Image
import re

def extract_policy_fields(image_path):

    text = pytesseract.image_to_string(Image.open(image_path)).upper()

    pol = re.search(r'POL\d+', text)
    vehicle = re.search(r'MH\d{2}[A-Z]{2}\d{4}', text)

    return {
        "policy_number": pol.group(0) if pol else None,
        "vehicle_number": vehicle.group(0) if vehicle else None,
        "raw_text": text
    }
