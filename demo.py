"""Source-grounded policy explainer using a tiny, synthetic policy pack."""
from pathlib import Path
import re

ROOT = Path(__file__).parent
SOURCES = {
    "registration": "Patients should visit the OPD registration counter. Staff verify required documents using the current hospital checklist.",
    "appointments": "Patients should confirm appointment date, time and department with the hospital help desk.",
    "privacy": "Staff should access patient information only for an authorised work purpose and follow the hospital privacy policy.",
}

def explain(question: str) -> str:
    tokens = set(re.findall(r"[a-z]+", question.lower())) - {"what", "how", "the", "is", "for", "and", "do", "i"}
    ranked = [(len(tokens & set(re.findall(r"[a-z]+", text.lower()))), key, text) for key, text in SOURCES.items()]
    score, key, text = max(ranked)
    if score < 1:
        return "I cannot find support for that question in the supplied policy pack. Please check with the hospital help desk."
    return f"{text}\\nSource: synthetic_policy_pack/{key}"

if __name__ == "__main__":
    print(explain(input("Ask a hospital policy question: ")))
