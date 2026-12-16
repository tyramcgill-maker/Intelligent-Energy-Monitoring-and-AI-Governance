
import sqlite3
import pandas as pd
from pathlib import Path

# Locate project files
BASE_DIR = Path(__file__).resolve().parent.parent

db_path = BASE_DIR / "02 Processed Data" / "energy_monitoring.db"
output_path = BASE_DIR / "02 Processed Data" / "anomaly_report.csv"

print("ANOMALY DETECTION STARTED")

# Retrieve electricity demand records
conn = sqlite3.connect(db_path.as_uri() + "?mode=ro", uri=True)

try:
    df = pd.read_sql_query(
        "SELECT * FROM energy_demand", conn
    )
finally:
    conn.close()

# Prepare timestamps
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["hour"] = df["timestamp"].dt.hour

# Separate historical and recent data
cutoff = df["timestamp"].max() - pd.Timedelta(hours=24)

history = df[df["timestamp"] <= cutoff]
recent = df[df["timestamp"] > cutoff].copy()

# Calculate historical hourly baselines
baseline = history.groupby("hour")["demand_mwh"].agg(
    average="mean",
    deviation="std",
    observations="count"
).reset_index()

# Compare recent demand with historical demand
recent = recent.merge(baseline, on="hour", how="left")

valid = (
    (recent["observations"] >= 5)
    & (recent["deviation"] > 0)
)

recent["z_score"] = (
    (recent["demand_mwh"] - recent["average"])
    / recent["deviation"].where(valid)
)

# Classify observations
recent["status"] = "INSUFFICIENT BASELINE"
recent.loc[valid, "status"] = "NORMAL"

recent.loc[
    valid & (recent["z_score"].abs() >= 2.5),
    "status"
] = "ANOMALY"

# Save monitoring report
recent.to_csv(output_path, index=False)

print("\nMONITORING REPORT")
print(f"Records reviewed: {len(recent)}")
print(recent["status"].value_counts())

print("\nANOMALY DETECTION COMPLETED")
print("Monitoring report saved successfully!")
