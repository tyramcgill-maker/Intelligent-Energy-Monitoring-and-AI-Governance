
import pandas as pd
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent

input_path = BASE_DIR / "02 Processed Data" / "anomaly_report.csv"
output_path = BASE_DIR / "08 Documentation" / "agent_report.txt"

print("ENERGY MONITORING AGENT STARTED")

# Read monitoring results
df = pd.read_csv(input_path)

# Evaluate monitoring results
total = len(df)
normal = (df["status"] == "NORMAL").sum()
anomalies = (df["status"] == "ANOMALY").sum()
insufficient = (
    df["status"] == "INSUFFICIENT BASELINE"
).sum()

# Agent decision-making
if total != 24 or normal + anomalies + insufficient != total:
    decision = "DATA QUALITY REVIEW REQUIRED"
    recommendation = "Verify monitoring data completeness."

elif anomalies > 0:
    decision = "HUMAN REVIEW REQUIRED"
    recommendation = "Investigate unusual electricity demand."

elif insufficient > 0:
    decision = "INSUFFICIENT DATA"
    recommendation = "Collect additional historical data."

else:
    decision = "NO ANOMALIES DETECTED"
    recommendation = "Continue routine monitoring."

# Generate monitoring report
report = f"""
INTELLIGENT ENERGY MONITORING
----------------------------------------
Generated: {datetime.now():%Y-%m-%d %H:%M:%S}
Grid Operator: ERCOT

Records Reviewed: {total}
Normal Observations: {normal}
Anomalies Detected: {anomalies}
Insufficient Baseline: {insufficient}

AGENT DECISION:
{decision}

RECOMMENDATION:
{recommendation}

GOVERNANCE NOTICE:
This report uses experimental statistical
thresholds and does not establish grid safety.
Operational decisions require human oversight.
----------------------------------------
"""

# Save report
output_path.write_text(report, encoding="utf-8")

print(report)
print("Agent report saved successfully!")
