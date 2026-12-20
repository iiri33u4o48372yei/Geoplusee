import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Locate dataset
matches = list(
    BASE_DIR.rglob("geopulse_retail_mobility.csv")
)

if not matches:
    raise FileNotFoundError("GeoPulse dataset not found.")

df = pd.read_csv(matches[0])

# Identify channel and revenue columns
channel_candidates = [
    "channel", "sales_channel",
    "purchase_channel", "order_channel",
    "transaction_channel"
]

revenue_candidates = [
    "revenue", "sales", "sales_amount",
    "purchase_amount", "amount", "total_sales"
]

channel_col = next(
    (c for c in df.columns
     if c.lower() in channel_candidates),
    None
)

revenue_col = next(
    (c for c in df.columns
     if c.lower() in revenue_candidates),
    None
)

if channel_col is None or revenue_col is None:
    print("Required columns not found.")
    print("Available columns:", df.columns.tolist())
    raise SystemExit("Check dataset column names.")

# Prepare data
df[revenue_col] = pd.to_numeric(
    df[revenue_col], errors="coerce"
)

df = df.dropna(subset=[channel_col, revenue_col])

# Analyse sales channels
analysis = (
    df.groupby(channel_col)
    .agg(
        Total_Revenue=(revenue_col, "sum"),
        Average_Revenue=(revenue_col, "mean"),
        Total_Transactions=(revenue_col, "count")
    )
    .reset_index()
)

analysis = analysis.sort_values(
    "Total_Revenue", ascending=False
)

# Calculate revenue contribution
total_revenue = analysis["Total_Revenue"].sum()

if total_revenue > 0:
    analysis["Revenue_Share_Percent"] = (
        analysis["Total_Revenue"] / total_revenue
    ) * 100
else:
    analysis["Revenue_Share_Percent"] = 0

# Save results
output_dir = BASE_DIR / "outputs"
output_dir.mkdir(exist_ok=True)

analysis.to_csv(
    output_dir / "sales_channel_analysis.csv",
    index=False
)

print("Sales Channel Analysis Completed!")
print(analysis.to_string(index=False))
