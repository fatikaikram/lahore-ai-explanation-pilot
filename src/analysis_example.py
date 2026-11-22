"""
Minimal reproducible analysis for the Lahore temperature–NDVI pilot.

Run from the repository root:
    python src/analysis_example.py
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIGS = ROOT / "figures"
FIGS.mkdir(exist_ok=True)

# ------------------------------------------------------------------
# 1. Load matched observations
# ------------------------------------------------------------------
matched = pd.read_csv(DATA / "ndvi_matched.csv", parse_dates=["date"])
print("Matched observations:")
print(matched.to_string(index=False))
print()

# ------------------------------------------------------------------
# 2. (Optional) Load full temperature series if available
# ------------------------------------------------------------------
temp_path = DATA / "temperature_cleaned.csv"
if temp_path.exists():
    temp = pd.read_csv(temp_path, parse_dates=["date"])
    print(f"Temperature series: {len(temp)} rows")
    print(temp[["date", "T2M"]].head())
else:
    print("Full temperature series not found – skipping time-series plot.")
    print("Run src/fetch_nasa_power.py to download it.")
    temp = None

# ------------------------------------------------------------------
# 3. Time-series plot (if data available)
# ------------------------------------------------------------------
if temp is not None:
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(temp["date"], temp["T2M"], linewidth=0.8)
    ax.set_title("Daily average temperature in Lahore, 2024–2026")
    ax.set_xlabel("Date")
    ax.set_ylabel("Average temperature (°C)")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    out = FIGS / "daily_temperature_2024_2026.png"
    fig.savefig(out, dpi=150)
    print(f"Saved {out}")
    plt.close()

# ------------------------------------------------------------------
# 4. Scatter plot of the three matched points
# ------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6, 5))
ax.scatter(matched["mean_ndvi"], matched["matched_avg_temp_c"], s=80)

for _, row in matched.iterrows():
    ax.annotate(
        str(row["date"].year),
        (row["mean_ndvi"], row["matched_avg_temp_c"]),
        textcoords="offset points",
        xytext=(6, 4),
        fontsize=10,
    )

ax.set_xlabel("Mean NDVI")
ax.set_ylabel("Matched average temperature (°C)")
ax.set_title("Lahore Pilot: NDVI and Nearby Temperature Dates")
ax.grid(True, alpha=0.3)
fig.tight_layout()
out = FIGS / "ndvi_temperature_scatter.png"
fig.savefig(out, dpi=150)
print(f"Saved {out}")
plt.close()

print("\nDone. No correlation or causal claim is made (n = 3).")
