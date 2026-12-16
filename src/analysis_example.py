"""Reproducible descriptive analysis for the Lahore temperature–NDVI pilot.

Run from the repository root:
    python src/analysis_example.py

This script summarizes the archived files only. It does not extract MODIS
pixels or perform inferential/causal analysis.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIGS = ROOT / "figures"
FIGS.mkdir(exist_ok=True)


def load_temperature():
    path = DATA / "temperature_cleaned.csv"
    if not path.exists():
        raise FileNotFoundError(f"Archived temperature file not found: {path}")
    temp = pd.read_csv(path, parse_dates=["date"])
    required = {"date", "year", "month", "day", "T2M", "T2M_MAX", "T2M_MIN"}
    missing = required.difference(temp.columns)
    if missing:
        raise ValueError(f"Missing required temperature columns: {sorted(missing)}")
    if temp[list(required)].isna().any().any():
        raise ValueError("Temperature data contain missing values in required fields.")
    return temp.sort_values("date").reset_index(drop=True)


def save_daily_temperature(temp):
    fig, ax = plt.subplots(figsize=(12, 4.8))
    ax.plot(temp["date"], temp["T2M"], color="#176B87", linewidth=0.8)
    ax.set_title("Daily mean 2-m air temperature, Lahore-area point (2024–2026)")
    ax.set_xlabel("Date")
    ax.set_ylabel("Daily mean temperature (°C)")
    ax.grid(True, alpha=0.25)
    ax.text(
        0.01, 0.02,
        "NASA POWER T2M; 2026 coverage ends 12 August",
        transform=ax.transAxes, fontsize=8, color="#444444",
    )
    fig.tight_layout()
    out = FIGS / "daily_temperature_2024_2026.png"
    fig.savefig(out, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def save_monthly_temperature(temp):
    monthly = (
        temp.assign(year=temp["date"].dt.year, month=temp["date"].dt.month)
        .groupby(["year", "month"], as_index=False)
        .agg(mean_t2m=("T2M", "mean"), days=("T2M", "size"))
    )
    colors = {2024: "#176B87", 2025: "#E07A2D", 2026: "#5B8E3E"}
    fig, ax = plt.subplots(figsize=(10, 5.2))
    for year, group in monthly.groupby("year"):
        ax.plot(
            group["month"], group["mean_t2m"], marker="o", linewidth=2,
            markersize=5, label=str(year), color=colors.get(year),
        )
    partial = monthly[(monthly["year"] == 2026) & (monthly["month"] == 8)]
    if not partial.empty:
        ax.annotate(
            "Aug 2026: 12 days",
            (8, float(partial["mean_t2m"].iloc[0])),
            xytext=(-92, 12), textcoords="offset points", fontsize=8,
            arrowprops={"arrowstyle": "->", "lw": 0.8, "color": "#555555"},
        )
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    ax.set_title("Monthly mean 2-m air temperature by year")
    ax.set_xlabel("Month")
    ax.set_ylabel("Mean of daily T2M (°C)")
    ax.grid(True, alpha=0.25)
    ax.legend(title="Year", frameon=False, ncols=3, loc="upper right")
    ax.text(
        0.01, 0.02,
        "2026 is partial; August uses 12 days. Monthly averages are descriptive.",
        transform=ax.transAxes, fontsize=8, color="#444444",
    )
    fig.tight_layout()
    out = FIGS / "monthly_mean_temperature_2024_2026.png"
    fig.savefig(out, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def save_ndvi_scatter():
    path = DATA / "ndvi_matched.csv"
    matched = pd.read_csv(path, parse_dates=["date"])
    required = {"date", "mean_ndvi", "matched_avg_temp_c"}
    missing = required.difference(matched.columns)
    if missing:
        raise ValueError(f"Missing required NDVI columns: {sorted(missing)}")
    fig, ax = plt.subplots(figsize=(7.2, 5.2))
    ax.scatter(matched["mean_ndvi"], matched["matched_avg_temp_c"], s=70, color="#7B4AB5", zorder=3)
    for _, row in matched.iterrows():
        ax.annotate(
            f"{row['date'].year} ({row['date'].strftime('%b')})",
            (row["mean_ndvi"], row["matched_avg_temp_c"]),
            textcoords="offset points", xytext=(6, 5), fontsize=9,
        )
    ax.set_xlabel("Reported mean NDVI")
    ax.set_ylabel("Matched daily mean T2M (°C)")
    ax.set_title("Three selected NDVI–temperature pairs")
    ax.grid(True, alpha=0.25)
    ax.text(
        0.01, 0.02,
        "n = 3; selected dates differ; descriptive only",
        transform=ax.transAxes, fontsize=8, color="#444444",
    )
    fig.tight_layout()
    out = FIGS / "ndvi_temperature_scatter.png"
    fig.savefig(out, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def main():
    temp = load_temperature()
    print(f"Temperature rows: {len(temp)}; dates: {temp['date'].min().date()} to {temp['date'].max().date()}")
    print("Missing values:")
    print(temp.isna().sum().to_string())
    print("\nAnnual T2M summary (2026 is partial):")
    print(temp.groupby(temp["date"].dt.year)["T2M"].agg(["count", "mean", "min", "max"]).round(2).to_string())
    print("\nMonthly T2M means and day counts:")
    summary = temp.assign(year=temp["date"].dt.year, month=temp["date"].dt.month).groupby(["year", "month"]).agg(days=("T2M", "size"), mean_t2m=("T2M", "mean"))
    print(summary.round(2).to_string())
    save_daily_temperature(temp)
    save_monthly_temperature(temp)
    save_ndvi_scatter()
    print("\nDone. Outputs are descriptive; no correlation or causal effect is estimated.")


if __name__ == "__main__":
    main()
