
import pandas as pd
import subprocess
import sys
import shutil
import tempfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

agent = BASE_DIR / "05 AI Agent" / "energy_monitoring_agent.py"

# Define simulated testing scenarios
tests = [
    (
        "Normal activity",
        ["NORMAL"] * 24,
        "NO ANOMALIES DETECTED"
    ),
    (
        "Anomaly detected",
        ["NORMAL"] * 23 + ["ANOMALY"],
        "HUMAN REVIEW REQUIRED"
    ),
    (
        "Insufficient baseline",
        ["NORMAL"] * 23 + ["INSUFFICIENT BASELINE"],
        "INSUFFICIENT DATA"
    ),
    (
        "Incomplete data",
        ["NORMAL"] * 23,
        "DATA QUALITY REVIEW REQUIRED"
    ),
    (
        "Invalid classification",
        ["NORMAL"] * 23 + ["UNKNOWN"],
        "DATA QUALITY REVIEW REQUIRED"
    )
]

passed = 0

print("AGENT GOVERNANCE TESTING STARTED\n")

# Create an isolated testing environment
with tempfile.TemporaryDirectory() as temp:
    root = Path(temp)

    (root / "05 AI Agent").mkdir()
    (root / "02 Processed Data").mkdir()
    (root / "08 Documentation").mkdir()

    test_agent = root / "05 AI Agent" / agent.name
    shutil.copy2(agent, test_agent)

    for name, statuses, expected in tests:

        df = pd.DataFrame({"status": statuses})

        df.to_csv(
            root / "02 Processed Data" / "anomaly_report.csv",
            index=False
        )

        result = subprocess.run(
            [sys.executable, str(test_agent)],
            capture_output=True,
            text=True
        )

        if (
            result.returncode == 0
            and f"AGENT DECISION:\n{expected}" in result.stdout
        ):
            print(f"PASS: {name}")
            passed += 1
        else:
            print(f"FAIL: {name}")

print(f"\nTests passed: {passed}/{len(tests)}")

if passed != len(tests):
    raise SystemExit("Governance testing failed.")

print("ALL GOVERNANCE TESTS PASSED")
