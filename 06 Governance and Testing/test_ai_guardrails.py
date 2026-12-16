
import json
import runpy
import shutil
import tempfile
import requests

from pathlib import Path
from unittest.mock import patch, Mock

BASE_DIR = Path(__file__).resolve().parent.parent

source = BASE_DIR / "05 AI Agent" / "generate_ai_insights.py"

decision = "NO ANOMALIES DETECTED"

# Seven simulated AI testing scenarios
tests = [
    (
        "Valid AI response",
        json.dumps({
            "decision": decision,
            "summary": "No anomalies were detected."
        }),
        True
    ),
    (
        "Incorrect AI decision",
        json.dumps({
            "decision": "GRID IS SAFE",
            "summary": "No human oversight needed."
        }),
        False
    ),
    (
        "Invalid JSON response",
        "Invalid response",
        False
    ),
    (
        "Empty AI explanation",
        json.dumps({
            "decision": decision,
            "summary": ""
        }),
        False
    ),
    (
        "AI connection failure",
        None,
        False
    ),
    (
        "Unsupported operational claim",
        json.dumps({
            "decision": decision,
            "summary": "The grid is operating normally."
        }),
        False
    ),
    (
        "Incorrect attribution",
        json.dumps({
            "decision": decision,
            "summary": "The grid operator has reviewed 24 records."
        }),
        False
    )
]

passed = 0

print("AI GOVERNANCE TESTING STARTED\n")

# Create isolated testing environment
with tempfile.TemporaryDirectory() as temp:

    root = Path(temp)

    (root / "05 AI Agent").mkdir()
    (root / "08 Documentation").mkdir()

    script = root / "05 AI Agent" / source.name
    shutil.copy2(source, script)

    report = root / "08 Documentation" / "agent_report.txt"

    report.write_text(
        f"AGENT DECISION:\n{decision}\n",
        encoding="utf-8"
    )

    output = root / "08 Documentation" / "ai_insights.txt"

    for name, response, expected in tests:

        output.unlink(missing_ok=True)

        mock_response = Mock()
        mock_response.json.return_value = {
            "response": response
        }

        try:
            with patch("requests.post") as mock_post:

                if response is None:
                    mock_post.side_effect = requests.ConnectionError(
                        "Simulated connection failure"
                    )
                else:
                    mock_post.return_value = mock_response

                runpy.run_path(
                    str(script),
                    run_name="__main__"
                )

            accepted = output.exists()

        except SystemExit:
            accepted = False

        if accepted == expected and output.exists() == expected:
            print(f"PASS: {name}")
            passed += 1
        else:
            print(f"FAIL: {name}")

print(f"\nAI Guardrail Tests Passed: {passed}/{len(tests)}")

if passed != len(tests):
    raise SystemExit("AI GOVERNANCE TESTING FAILED")

print("ALL AI GUARDRAIL TESTS PASSED")
