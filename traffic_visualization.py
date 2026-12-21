import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Locate dataset
matches = list(
    BASE_DIR.rglob("geopulse_retail_mobility.csv")
)

if not matches:
    raise FileNotFoundError("GeoPulse dataset not found.")

df = pd.read_csv(matches[0])

# Identify time column
hour_candidates = [
    "hour", "visit_hour", "transaction_hour"
]

time_candidates = [
    "timestamp", "datetime",
    "visit_time", "transaction_time"
]

hour_col = next(
    (c for c in df.columns
     if c.lower() in hour_candidates),
    None
)

time_col = next(
    (c for c in df.columns
     if c.lower() in time_candidates),
    None
)

# Extract hour from timestamp if needed
if hour_col is None and time_col is not None:
    df[time_col] = pd.to_datetime(
        df[time_col], errors="coerce"
    )
    df["analysis_hour"] = df[time_col].dt.hour
    hour_col = "analysis_hour"

if hour_col is None:
    print("Hour or timestamp column not found.")
    print("Available columns:", df.columns.tolist())
    raise SystemExit()

# Calculate traffic
df[hour_col] = pd.to_numeric(
    df[hour_col], errors="coerce"
)

traffic = (
    df.dropna(subset=[hour_col])
    .groupby(hour_col)
    .size()
    .sort_index()
)

# Create output folder
output_dir = BASE_DIR / "outputs"
output_dir.mkdir(exist_ok=True)

# Generate chart
plt.figure(figsize=(12, 6))

traffic.plot(
    kind="line",
    marker="o",
    title="GeoPulse - Hourly Customer Traffic"
)

plt.xlabel("Hour of the Day")
plt.ylabel("Customer Records")
plt.xticks(range(0, 24))
plt.grid(True)
plt.tight_layout()

chart_path = output_dir / "customer_traffic_chart.png"

plt.savefig(chart_path, dpi=300)
plt.close()

print("Customer traffic visualization completed!")
print("Chart saved:", chart_path)
