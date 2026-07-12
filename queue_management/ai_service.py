import json

from decouple import config
from huggingface_hub import InferenceClient


client = InferenceClient(
    token=config("HF_TOKEN")
)

MODEL_NAME = config(
    "AI_TRIAGE_MODEL",
    default="Qwen/Qwen2.5-7B-Instruct"
)


def analyze_symptoms(symptoms):

    prompt = f"""
You are an AI assistant supporting hospital triage staff.

Analyze the patient's symptoms and suggest a triage priority.

Allowed priorities:
NORMAL
URGENT
EMERGENCY

Also suggest one hospital department.

Return ONLY valid JSON in this exact format:
{{
    "priority": "NORMAL",
    "department": "General Medicine",
    "reason": "Short reason",
    "confidence": 0.85
}}

Important:
- This is decision support only.
- Do not provide diagnosis.
- Do not provide treatment instructions.
- Keep the reason short.

Patient symptoms:
{symptoms}
"""

    response = client.chat_completion(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=200,
        temperature=0.2,
    )

    content = response.choices[0].message.content.strip()

    if content.startswith("```"):
        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

    result = json.loads(content)

    allowed_priorities = {
        "NORMAL",
        "URGENT",
        "EMERGENCY"
    }

    priority = result.get(
        "priority",
        "NORMAL"
    ).upper()

    if priority not in allowed_priorities:
        priority = "NORMAL"

    return {
        "priority": priority,
        "department": result.get(
            "department",
            "General Medicine"
        ),
        "reason": result.get(
            "reason",
            "Manual assessment recommended."
        ),
        "confidence": result.get(
            "confidence",
            0.0
        ),
    }