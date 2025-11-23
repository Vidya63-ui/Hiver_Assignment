# models/llm_classifier.py
import json
import re
import ollama

class LLMClassifier:
    def __init__(self, allowed_tags, model="llama3.2"):
        self.allowed_tags = allowed_tags
        self.model = model

    def build_prompt(self, subject, body):
        return f"""
You are an expert email classifier.

Task:
- Return exactly one tag from the allowed list.
- Include a confidence score (0–1).
- Format strictly as JSON.

Example output:
{{
    "tag": "billing",
    "confidence": 0.92
}}

Allowed tags: {self.allowed_tags}

Email:
Subject: {subject}
Body: {body}
"""

    def predict(self, subject, body):
        prompt = self.build_prompt(subject, body)

        try:
            response = ollama.chat(
                model=self.model,
                messages=[{"role": "user", "content": prompt}]
            )

            raw = response["message"]["content"].strip()

            # Extract JSON from any text the model may add
            match = re.search(r"\{.*\}", raw, re.DOTALL)
            if match:
                raw_json = match.group()
                parsed = json.loads(raw_json)
            else:
                parsed = {}

            tag = parsed.get("tag", "general_issue").strip()
            confidence = float(parsed.get("confidence", 0.0))

        except Exception as e:
            print("Error in ollama predict:", e)
            tag = "general_issue"
            confidence = 0.0

        if tag not in self.allowed_tags:
            tag = "general_issue"

        return tag, confidence
