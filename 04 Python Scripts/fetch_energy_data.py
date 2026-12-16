import os
import json
import requests
from pathlib import Path
from dotenv import load_dotenv

# Locate our project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load our private API key
load_dotenv(BASE_DIR / ".env")
api_key = os.getenv("EIA_API_KEY")

if not api_key:
    raise SystemExit("API key not found.")

# EIA electricity data endpoint
url = "https://api.eia.gov/v2/electricity/rto/region-data/data/"

# Define our data request
params = {
    "api_key": api_key,
    "frequency": "hourly",
    "data[0]": "value",
    "facets[respondent][]": "ERCO",
    "facets[type][]": "D",
    "sort[0][column]": "period",
    "sort[0][direction]": "desc",
    "length": 168
}

# Request data from EIA
print("Connecting to EIA API...")

try:
    response = requests.get(url, params=params, timeout=30)
except requests.RequestException as error:
    raise SystemExit(f"Connection failed: {type(error).__name__}")

if response.status_code != 200:
    raise SystemExit(f"API error: {response.status_code}")

data = response.json()["response"]["data"]

# Save the raw data
output_path = BASE_DIR / "01 Raw Data" / "ercot_demand.json"

with open(output_path, "w") as file:
    json.dump(data, file, indent=4)

print("API connection successful!")
print(f"Records collected: {len(data)}")
print("Energy data saved successfully!")
