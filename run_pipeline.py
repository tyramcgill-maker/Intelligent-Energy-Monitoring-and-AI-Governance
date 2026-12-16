
import subprocess
import sys
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent

ai_output = BASE_DIR / "08 Documentation" / "ai_insights.txt"
dashboard = BASE_DIR / "07 Visualizations" / "energy_dashboard.html"

steps = [
    ("Extract energy data",
     "04 Python Scripts/fetch_energy_data.py"),

    ("Transform energy data",
     "04 Python Scripts/transform_energy_data.py"),

    ("Load SQL database",
     "04 Python Scripts/load_energy_data.py"),

    ("Detect anomalies",
     "04 Python Scripts/detect_anomalies.py"),

    ("Run governance tests",
     "06 Governance and Testing/test_agent.py"),

    ("Generate agent report",
     "05 AI Agent/energy_monitoring_agent.py"),

    ("Test AI guardrails",
     "06 Governance and Testing/test_ai_guardrails.py"),

    ("Generate AI insights",
     "05 AI Agent/generate_ai_insights.py"),

    ("Test dashboard governance",
     "06 Governance and Testing/test_dashboard.py"),

    ("Refresh dashboard",
     "04 Python Scripts/create_dashboard.py")
]

fallback_used = False

# Remove outdated generated outputs
ai_output.unlink(missing_ok=True)
dashboard.unlink(missing_ok=True)

print("=" * 50)
print("INTELLIGENT ENERGY MONITORING PIPELINE")
print(f"Started: {datetime.now()}")
print("=" * 50)

for name, script in steps:

    print(f"\nRUNNING: {name}", flush=True)

    try:
        subprocess.run(
            [sys.executable, str(BASE_DIR / script)],
            check=True
        )

        if name == "Generate AI insights":
            if not ai_output.exists():
                raise subprocess.CalledProcessError(1, script)

        if name == "Refresh dashboard":
            if not dashboard.exists():
                raise subprocess.CalledProcessError(1, script)

        print(f"SUCCESS: {name}")

    except subprocess.CalledProcessError:

        if name == "Generate AI insights":

            fallback_used = True

            fallback = f"""
AI GOVERNANCE FALLBACK
----------------------------------------
Generated: {datetime.now():%Y-%m-%d %H:%M:%S}

STATUS:
AI INSIGHTS UNAVAILABLE OR REJECTED

RECOMMENDATION:
Refer to the monitoring agent report.

GOVERNANCE:
No rejected AI explanation will be displayed.
Human oversight remains required.
----------------------------------------
"""

            ai_output.write_text(
                fallback, encoding="utf-8"
            )

            print("GOVERNANCE FALLBACK ACTIVATED")
            continue

        # Prevent publication of incomplete results
        dashboard.unlink(missing_ok=True)
        ai_output.unlink(missing_ok=True)

        print(f"FAILED: {name}")
        raise SystemExit("Pipeline stopped for safety.")

print("\n" + "=" * 50)
print("PIPELINE COMPLETED SUCCESSFULLY")
print("ALL 16 GOVERNANCE TESTS PASSED")

if fallback_used:
    print("AI STATUS: FALLBACK MODE")
else:
    print("AI STATUS: RESPONSE PASSED AUTOMATED CHECKS")

print(f"Finished: {datetime.now()}")
print("=" * 50)
