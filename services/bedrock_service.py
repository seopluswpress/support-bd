import os
import boto3
from dotenv import load_dotenv

load_dotenv()

MODEL_ID = os.getenv("MODEL_ID")
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

class BedrockService:

    def __init__(self):
        self.client = boto3.client(
            "bedrock-runtime",
            region_name=AWS_REGION
        )

    def analyze(
        self,
        system_prompt: str,
        prompt: str
    ) -> str:

        print(f"Using model: {MODEL_ID}")

        response = self.client.converse(
            modelId=MODEL_ID,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "text": f"""


    SYSTEM INSTRUCTIONS:
    {system_prompt}

    USER REQUEST:
    {prompt}
    """
    }
    ]
    }
    ],
    inferenceConfig={
    "maxTokens": 6000,
    "temperature": 0.1
    }
    )

        return response["output"]["message"]["content"][0]["text"]
