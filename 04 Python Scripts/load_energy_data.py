
import sqlite3
import pandas as pd
from pathlib import Path

# Locate project files
BASE_DIR = Path(__file__).resolve().parent.parent

csv_path = BASE_DIR / "02 Processed Data" / "ercot_demand_clean.csv"
db_path = BASE_DIR / "02 Processed Data" / "energy_monitoring.db"

# Load cleaned data
df = pd.read_csv(csv_path)

print("DATABASE LOADING STARTED")

# Connect to SQLite
conn = sqlite3.connect(db_path)

try:
    with conn:
        # Create database table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS energy_demand (
                timestamp TEXT PRIMARY KEY,
                grid_code TEXT NOT NULL,
                demand_mwh REAL NOT NULL
                    CHECK (demand_mwh >= 0),
                units TEXT NOT NULL
            )
        """)

        # Prepare records
        records = df[
            ["timestamp", "grid_code",
             "demand_mwh", "units"]
        ].itertuples(index=False, name=None)

        # Insert or update records
        conn.executemany("""
            INSERT INTO energy_demand
            (timestamp, grid_code, demand_mwh, units)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(timestamp) DO UPDATE SET
                grid_code = excluded.grid_code,
                demand_mwh = excluded.demand_mwh,
                units = excluded.units
        """, records)

        # Count database records
        count = conn.execute(
            "SELECT COUNT(*) FROM energy_demand"
        ).fetchone()[0]

    print("DATABASE LOADING COMPLETED")
    print(f"Total database records: {count}")
    print("Database saved successfully!")

finally:
    conn.close()
