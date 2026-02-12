from fastapi import FastAPI, UploadFile, File, Form
import shutil
from ai_services.pipeline import run_pipeline

app = FastAPI()


@app.post("/analyze-claim")
async def analyze_claim(
    vehicle_image: UploadFile = File(...),
    policy_image: UploadFile = File(...),
    claim_amount: int = Form(...)
):

    # save uploaded files
    vehicle_path = f"temp_{vehicle_image.filename}"
    policy_path = f"temp_{policy_image.filename}"

    with open(vehicle_path, "wb") as f:
        shutil.copyfileobj(vehicle_image.file, f)

    with open(policy_path, "wb") as f:
        shutil.copyfileobj(policy_image.file, f)

    # call YOUR AI pipeline
    result = run_pipeline(vehicle_path, claim_amount, policy_path)

    return result
