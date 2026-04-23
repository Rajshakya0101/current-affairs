import os
import json
from openai import OpenAI


def _extract_json_array(content):
    content = content.strip()
    if content.startswith("```"):
        content = content.replace("```json", "").replace("```", "").strip()

    start = content.find("[")
    end = content.rfind("]")
    if start == -1 or end == -1 or end < start:
        raise ValueError("No JSON array found in model response")
    return content[start:end + 1]

def generate_ai_mcqs(title, description):
    try:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return []

        client = OpenAI(api_key=api_key)

        prompt = f"""
Generate 3 SSC/Railway exam level MCQs from the following news.

Rules:
- Focus on facts
- Include 1 static GK question
- Output strictly JSON

Title: {title}
Description: {description}

Output:
[
  {{
    "category": "",
    "difficulty": "",
    "question": "",
    "options": ["", "", "", ""],
    "answer": "",
    "explanation": ""
  }}
]
"""

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4
        )

        content = response.choices[0].message.content.strip()

        try:
            parsed = json.loads(_extract_json_array(content))
            if isinstance(parsed, list):
                return parsed
            return []
        except Exception:
            print("JSON parse failed:", content)
            return []

    except Exception as e:
        print("AI Error:", str(e))
        return []