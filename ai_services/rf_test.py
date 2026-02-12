# 1. Import the library
from .inference_sdk import InferenceHTTPClient

# 2. Connect to your workflow
client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="VGWHb6yEiKzzVryKvs0p"
)

# 3. Run your workflow on an image
result = client.run_workflow(
    workspace_name="first-kktkv",
    workflow_id="detect-and-classify-2",
    images={
        "image": "test.jpeg" # Path to your image file
    },
    use_cache=True # Speeds up repeated requests
)

# 4. Get your results
print(result)
