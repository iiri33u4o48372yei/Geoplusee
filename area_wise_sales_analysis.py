
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Locate the original dataset
matches = list(BASE_DIR.rglob("geopulse_retail_mobility.csv"))

if not matches:
    raise FileNotFoundError("GeoPulse dataset not found.")

df = pd.read_csv(matches[0])

# Detect area and sales columns
area_candidates = [
    "area", "location", "neighborhood", "neighbourhood",
    "zone", "locality", "store_area"
]

sales_candidates = [
    "sales", "revenue", "sales_amount",
    "purchase_amount", "amount", "total_sales"
]

area_col = next(
    (c for c in df.columns if c.lower() in area_candidates),
    None
)

sales_col = next(
    (c for c in df.columns if c.lower() in sales_candidates),
    None
)

if area_col is None or sales_col is None:
    print("Required area or sales column was not found.")
    print("Available columns:", df.columns.tolist())
    raise SystemExit("Please check the dataset column names.")

# Convert sales values to numeric
df[sales_col] = pd.to_numeric(df[sales_col], errors="coerce")
df = df.dropna(subset=[area_col, sales_col])

# Calculate area-wise sales
analysis = (
    df.groupby(area_col)[sales_col]
    .agg(["sum", "mean", "count"])
    .reset_index()
)

analysis.columns = [
    "Area", "Total_Sales", "Average_Sales", "Record_Count"
]

analysis = analysis.sort_values(
    "Total_Sales", ascending=False
)

# Save results
output_dir = BASE_DIR / "outputs"
output_dir.mkdir(exist_ok=True)

analysis.to_csv(
    output_dir / "area_wise_sales.csv",
    index=False
)

print("Area-wise sales analysis completed!")
print(analysis.to_string(index=False))
