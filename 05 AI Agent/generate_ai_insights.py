
import requests
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent

report_path = BASE_DIR / "08 Documentation" / "agent_report.txt"
output_path = BASE_DIR / "08 Documentation" / "ai_insights.txt"

# Read our existing monitoring report
report = report_path.read_text(encoding="utf-8")

decision = report.split(
    "AGENT DECISION:\n", 1
)[1].splitlines()[0].strip()

# Define instructions for the AI model
prompt = f"""
You are an energy analytics assistant.

Explain the following electricity monitoring report
in two or three professional sentences.

RULES:
- Use only information from the report.
- Do not invent statistics or causes.
- Do not change the monitoring decision.
- Do not make claims about overall grid safety.
- Do not claim the grid is operating normally.
- Limit conclusions to the specific electricity
  demand observations reviewed.
- No detected anomalies does not establish
  overall grid reliability or operational health.
- Clearly acknowledge the monitoring limitations.
- Do not recommend operational changes.
- Return JSON with two fields: decision and summary.
- Copy the agent decision exactly.

REPORT:
{report}
"""

print("CONNECTING TO LOCAL AI MODEL...")

# Send request to Ollama
try:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:1.5b",
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0
            }
        },
        timeout=180
    )

    response.raise_for_status()

    result = json.loads(
        response.json()["response"]
    )

except (requests.RequestException, ValueError, KeyError):
    raise SystemExit("AI generation failed.")

# Governance validation
if not isinstance(result, dict):
    raise SystemExit("Invalid AI response.")

if result.get("decision") != decision:
    raise SystemExit("AI decision mismatch. Review required.")

summary = result.get("summary", "")

if not isinstance(summary, str) or not summary.strip():
    raise SystemExit("Invalid AI summary.")

# Check for known unsupported AI claims
blocked_phrases = [
    "grid is operating",
    "grid is safe",
    "grid operator has reviewed",
    "grid is reliable",
    "no human oversight needed"
]

normalized_summary = " ".join(summary.lower().split())

if any(phrase in normalized_summary
       for phrase in blocked_phrases):
    output_path.unlink(missing_ok=True)
    raise SystemExit(
        "GOVERNANCE ALERT: Unsupported AI claim detected."
    )
insights = f"""
GENERATIVE AI ENERGY INSIGHTS
----------------------------------------
Model: Qwen2.5 1.5B
Generated: {datetime.now():%Y-%m-%d %H:%M:%S}

VERIFIED AGENT DECISION:
{decision}

AI-GENERATED EXPLANATION:
{summary}

GOVERNANCE:
Decision consistency check passed.
AI explanation requires human review.
The AI cannot override monitoring decisions.
----------------------------------------
"""

output_path.write_text(insights, encoding="utf-8")

print(insights)
print("AI INSIGHTS GENERATED SUCCESSFULLY!")
