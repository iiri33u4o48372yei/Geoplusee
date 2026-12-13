
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Locate dataset
matches = list(BASE_DIR.rglob("geopulse_retail_mobility.csv"))

if not matches:
    raise FileNotFoundError("GeoPulse dataset not found.")

df = pd.read_csv(matches[0])

# Find hour and timestamp columns
hour_col = next(
    (c for c in df.columns if c.lower() in
     ["hour", "visit_hour", "transaction_hour"]),
    None
)

time_col = next(
    (c for c in df.columns if c.lower() in
     ["timestamp", "datetime", "visit_time", "transaction_time"]),
    None
)

# Extract hour from timestamp if needed
if hour_col is None and time_col is not None:
    df[time_col] = pd.to_datetime(df[time_col], errors="coerce")
    df["analysis_hour"] = df[time_col].dt.hour
    hour_col = "analysis_hour"

if hour_col is None:
    print("Hour or timestamp column not found.")
    print("Available columns:", df.columns.tolist())
    raise SystemExit("Please check dataset columns.")

# Calculate hourly traffic
df[hour_col] = pd.to_numeric(df[hour_col], errors="coerce")
hourly_traffic = (
    df.dropna(subset=[hour_col])
    .groupby(hour_col)
    .size()
    .reset_index(name="Customer_Records")
    .sort_values(hour_col)
)

# Save results
output_dir = BASE_DIR / "outputs"
output_dir.mkdir(exist_ok=True)

hourly_traffic.to_csv(
    output_dir / "hourly_customer_traffic.csv",
    index=False
)

print("Hourly traffic analysis completed!")
print(hourly_traffic.to_string(index=False))

if not hourly_traffic.empty:
    peak = hourly_traffic.loc[
        hourly_traffic["Customer_Records"].idxmax()
    ]
    print(
        "Peak traffic hour:",
        int(peak[hour_col]),
        "with",
        int(peak["Customer_Records"]),
        "records"
    )
  
