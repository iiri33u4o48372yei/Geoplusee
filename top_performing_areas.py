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

# Identify area and revenue columns
area_candidates = [
    "area", "location", "neighborhood",
    "neighbourhood", "zone", "locality"
]

revenue_candidates = [
    "revenue", "sales", "sales_amount",
    "purchase_amount", "amount", "total_sales"
]

area_col = next(
    (c for c in df.columns
     if c.lower() in area_candidates),
    None
)

revenue_col = next(
    (c for c in df.columns
     if c.lower() in revenue_candidates),
    None
)

if area_col is None or revenue_col is None:
    print("Required columns not found.")
    print("Available columns:", df.columns.tolist())
    raise SystemExit("Check dataset column names.")

# Prepare data
df[revenue_col] = pd.to_numeric(
    df[revenue_col], errors="coerce"
)

df = df.dropna(subset=[area_col, revenue_col])

# Analyse area performance
performance = (
    df.groupby(area_col)
    .agg(
        Total_Revenue=(revenue_col, "sum"),
        Average_Revenue=(revenue_col, "mean"),
        Total_Transactions=(revenue_col, "count")
    )
    .reset_index()
)

performance = performance.sort_values(
    "Total_Revenue",
    ascending=False
)

performance["Performance_Rank"] = range(
    1, len(performance) + 1
)

# Save results
output_dir = BASE_DIR / "outputs"
output_dir.mkdir(exist_ok=True)

performance.to_csv(
    output_dir / "top_performing_areas.csv",
    index=False
)

print("Top Performing Areas Analysis Completed!")
print(performance.head(10).to_string(index=False))
