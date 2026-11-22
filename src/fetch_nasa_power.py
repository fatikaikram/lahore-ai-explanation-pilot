#!/usr/bin/env python3
"""
Fetch daily temperature data for Lahore from NASA POWER API.

This script downloads T2M, T2M_MAX, and T2M_MIN for the approximate
Lahore study area and saves a cleaned CSV that can be used with the
pilot notebook.

Requirements:
    pip install requests pandas

Usage:
    python src/fetch_nasa_power.py
"""

import requests
import pandas as pd
from pathlib import Path
from datetime import datetime

# Approximate centroid of the study bounding box
LAT = 31.50
LON = 74.35

START = "20240101"
END   = "20260812"   # matches the paper's end date

BASE_URL = "https://power.larc.nasa.gov/api/temporal/daily/point"

PARAMS = {
    "parameters": "T2M,T2M_MAX,T2M_MIN",
    "community": "RE",
    "longitude": LON,
    "latitude": LAT,
    "start": START,
    "end": END,
    "format": "JSON",
}

OUTPUT = Path(__file__).resolve().parents[1] / "data" / "temperature_cleaned.csv"


def fetch():
    print(f"Requesting NASA POWER data for lat={LAT}, lon={LON} ...")
    r = requests.get(BASE_URL, params=PARAMS, timeout=60)
    r.raise_for_status()
    data = r.json()

    properties = data["properties"]["parameter"]
    dates = list(properties["T2M"].keys())

    rows = []
    for d in dates:
        rows.append({
            "date": datetime.strptime(d, "%Y%m%d").date(),
            "year": int(d[:4]),
            "month": int(d[4:6]),
            "day": int(d[6:8]),
            "T2M": properties["T2M"][d],
            "T2M_MAX": properties["T2M_MAX"][d],
            "T2M_MIN": properties["T2M_MIN"][d],
        })

    df = pd.DataFrame(rows)
    # NASA POWER uses -999 for missing; replace if any appear
    df = df.replace(-999, pd.NA).dropna()
    df = df.sort_values("date").reset_index(drop=True)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT, index=False)
    print(f"Saved {len(df)} rows to {OUTPUT}")
    return df


if __name__ == "__main__":
    fetch()
