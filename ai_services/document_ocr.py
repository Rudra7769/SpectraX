import pytesseract
from .PIL import Image
import pdfplumber

def read_image_text(path):
    img = Image.open(path)
    return pytesseract.image_to_string(img)

def read_pdf_text(path):
    text = ""
    with pdfplumber.open(path) as pdf:
        for p in pdf.pages:
            text += p.extract_text() or ""
    return text


def extract_basic_fields(text):
    data = {}

    for line in text.split("\n"):
        if "policy" in line.lower():
            data["policy_number"] = line.split()[-1]

        if "amount" in line.lower():
            nums = [x for x in line.split() if x.isdigit()]
            if nums:
                data["claim_amount"] = int(nums[0])

    return data
