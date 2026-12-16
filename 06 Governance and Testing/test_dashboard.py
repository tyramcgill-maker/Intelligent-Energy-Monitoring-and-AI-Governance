
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

print("DASHBOARD GOVERNANCE TESTING STARTED\n")

tests = [
    (
        "Accepted AI response",
        "GENERATIVE AI ENERGY INSIGHTS\nSimulated AI explanation.",
        "HUMAN REVIEW REQUIRED",
        False
    ),
    (
        "Fallback response",
        "AI GOVERNANCE FALLBACK\nSimulated rejected response.",
        "FALLBACK MODE",
        False
    ),
    (
        "Outdated AI response",
        "OUTDATED TEST EXPLANATION",
        "AI INSIGHTS UNAVAILABLE",
        True
    ),
    (
        "Missing AI response",
        None,
        "AI INSIGHTS UNAVAILABLE",
        False
    )
]

passed = 0

# Create isolated testing environment
with tempfile.TemporaryDirectory() as temp:

    root = Path(temp)

    for folder in [
        "04 Python Scripts",
        "02 Processed Data",
        "07 Visualizations",
        "08 Documentation"
    ]:
        (root / folder).mkdir()

    files = [
        "04 Python Scripts/create_dashboard.py",
        "02 Processed Data/energy_monitoring.db",
        "02 Processed Data/anomaly_report.csv",
        "08 Documentation/agent_report.txt"
    ]

    for file in files:
        shutil.copy2(BASE_DIR / file, root / file)

    ai_path = root / "08 Documentation/ai_insights.txt"
    report_path = root / "08 Documentation/agent_report.txt"
    dashboard = root / "07 Visualizations/energy_dashboard.html"

    for name, content, expected, stale in tests:

        ai_path.unlink(missing_ok=True)
        dashboard.unlink(missing_ok=True)

        if content is not None:
            ai_path.write_text(content, encoding="utf-8")

            report_time = report_path.stat().st_mtime
            test_time = report_time - 60 if stale else report_time + 60
            os.utime(ai_path, (test_time, test_time))

        result = subprocess.run(
            [
                sys.executable,
                str(root / "04 Python Scripts/create_dashboard.py")
            ],
            capture_output=True,
            text=True
        )

        html = dashboard.read_text(encoding="utf-8") if dashboard.exists() else ""

        if (
            result.returncode == 0
            and expected in html
            and "OUTDATED TEST EXPLANATION" not in html
            and (
                content is None
                or stale
                or content.splitlines()[-1] in html
            )
        ):
            print(f"PASS: {name}")
            passed += 1
        else:
            print(f"FAIL: {name}")

print(f"\nDashboard Tests Passed: {passed}/{len(tests)}")

if passed != len(tests):
    raise SystemExit("DASHBOARD TESTING FAILED")

print("ALL DASHBOARD GOVERNANCE TESTS PASSED")
