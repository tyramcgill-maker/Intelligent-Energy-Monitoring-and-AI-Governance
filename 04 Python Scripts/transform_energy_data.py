
import pandas as pd
from pathlib import Path

# Locate project folders
BASE_DIR = Path(__file__).resolve().parent.parent

input_path = BASE_DIR / "01 Raw Data" / "ercot_demand.json"
output_path = BASE_DIR / "02 Processed Data" / "ercot_demand_clean.csv"

# Load raw JSON data
df = pd.read_json(input_path)

print("DATA TRANSFORMATION STARTED")
print(f"Original records: {len(df)}")

# Rename columns
df = df.rename(columns={
    "period": "timestamp",
    "respondent": "grid_code",
    "respondent-name": "grid_name",
    "type-name": "energy_type",
    "value": "demand_mwh",
    "value-units": "units"
})

# Convert data types
df["timestamp"] = pd.to_datetime(
    df["timestamp"], format="%Y-%m-%dT%H", errors="coerce"
)

df["demand_mwh"] = pd.to_numeric(
    df["demand_mwh"], errors="coerce"
)

# Check data quality
missing = df[["timestamp", "demand_mwh"]].isna().sum()
duplicates = df.duplicated().sum()
negative = (df["demand_mwh"] < 0).sum()

print("\nDATA QUALITY REPORT")
print(missing)
print(f"Duplicate records: {duplicates}")
print(f"Negative demand values: {negative}")

# Remove exact duplicate records
df = df.drop_duplicates()

# Stop if invalid data is detected
if missing.sum() > 0 or negative > 0:
    raise SystemExit("Validation failed. Review raw data.")

if df["timestamp"].duplicated().any():
    raise SystemExit("Conflicting timestamps detected.")

# Sort chronologically
df = df.sort_values("timestamp")

# Export cleaned dataset
df.to_csv(output_path, index=False)

print("\nTRANSFORMATION COMPLETED")
print(f"Cleaned records: {len(df)}")
print("Cleaned CSV saved successfully!")

import pandas as pd
from pathlib import Path

# Locate project folders
BASE_DIR = Path(__file__).resolve().parent.parent

input_path = BASE_DIR / "01 Raw Data" / "ercot_demand.json"
output_path = BASE_DIR / "02 Processed Data" / "ercot_demand_clean.csv"

# Load raw JSON data
df = pd.read_json(input_path)

print("DATA TRANSFORMATION STARTED")
print(f"Original records: {len(df)}")

# Rename columns
df = df.rename(columns={
    "period": "timestamp",
    "respondent": "grid_code",
    "respondent-name": "grid_name",
    "type-name": "energy_type",
    "value": "demand_mwh",
    "value-units": "units"
})

# Convert data types
df["timestamp"] = pd.to_datetime(
    df["timestamp"], format="%Y-%m-%dT%H", errors="coerce"
)

df["demand_mwh"] = pd.to_numeric(
    df["demand_mwh"], errors="coerce"
)

# Check data quality
missing = df[["timestamp", "demand_mwh"]].isna().sum()
duplicates = df.duplicated().sum()
negative = (df["demand_mwh"] < 0).sum()

print("\nDATA QUALITY REPORT")
print(missing)
print(f"Duplicate records: {duplicates}")
print(f"Negative demand values: {negative}")

# Remove exact duplicate records
df = df.drop_duplicates()

# Stop if invalid data is detected
if missing.sum() > 0 or negative > 0:
    raise SystemExit("Validation failed. Review raw data.")

if df["timestamp"].duplicated().any():
    raise SystemExit("Conflicting timestamps detected.")

# Sort chronologically
df = df.sort_values("timestamp")

# Export cleaned dataset
df.to_csv(output_path, index=False)

print("\nTRANSFORMATION COMPLETED")
print(f"Cleaned records: {len(df)}")
print("Cleaned CSV saved successfully!")
