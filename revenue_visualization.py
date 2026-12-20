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

# Identify columns
date_candidates = [
    "date", "transaction_date", "visit_date",
    "order_date", "timestamp", "datetime"
]

revenue_candidates = [
    "revenue", "sales", "sales_amount",
    "purchase_amount", "amount", "total_sales"
]

date_col = next(
    (c for c in df.columns
     if c.lower() in date_candidates),
    None
)

revenue_col = next(
    (c for c in df.columns
     if c.lower() in revenue_candidates),
    None
)

if date_col is None or revenue_col is None:
    print("Required columns not found.")
    print("Available columns:", df.columns.tolist())
    raise SystemExit()

# Prepare data
df[date_col] = pd.to_datetime(
    df[date_col], errors="coerce"
)

df[revenue_col] = pd.to_numeric(
    df[revenue_col], errors="coerce"
)

df = df.dropna(subset=[date_col, revenue_col])

df["Analysis_Date"] = df[date_col].dt.date

# Calculate daily revenue
daily_sales = (
    df.groupby("Analysis_Date")[revenue_col]
    .sum()
)

# Create output folder
output_dir = BASE_DIR / "outputs"
output_dir.mkdir(exist_ok=True)

# Generate revenue chart
plt.figure(figsize=(12, 6))

daily_sales.plot(
    kind="bar",
    title="GeoPulse - Daily Revenue Analysis"
)

plt.xlabel("Date")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

chart_path = output_dir / "daily_revenue_chart.png"

plt.savefig(chart_path, dpi=300)
plt.close()

print("Revenue visualization completed!")
print("Chart saved:", chart_path)
