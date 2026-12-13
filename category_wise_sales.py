
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Locate the original dataset
matches = list(BASE_DIR.rglob("geopulse_retail_mobility.csv"))

if not matches:
    raise FileNotFoundError("GeoPulse dataset not found.")

df = pd.read_csv(matches[0])

# Identify category and sales columns
category_candidates = [
    "category", "product_category",
    "product_type", "item_category"
]

sales_candidates = [
    "sales", "revenue", "sales_amount",
    "purchase_amount", "amount", "total_sales"
]

category_col = next(
    (c for c in df.columns if c.lower() in category_candidates),
    None
)

sales_col = next(
    (c for c in df.columns if c.lower() in sales_candidates),
    None
)

if category_col is None or sales_col is None:
    print("Required columns were not found.")
    print("Available columns:", df.columns.tolist())
    raise SystemExit("Please check dataset column names.")

# Prepare data
df[sales_col] = pd.to_numeric(
    df[sales_col], errors="coerce"
)

df = df.dropna(subset=[category_col, sales_col])

# Category-wise analysis
analysis = (
    df.groupby(category_col)[sales_col]
    .agg(["sum", "mean", "count"])
    .reset_index()
)

analysis.columns = [
    "Category",
    "Total_Sales",
    "Average_Sales",
    "Record_Count"
]

analysis = analysis.sort_values(
    "Total_Sales", ascending=False
)

# Save results
output_dir = BASE_DIR / "outputs"
output_dir.mkdir(exist_ok=True)

analysis.to_csv(
    output_dir / "category_wise_sales.csv",
    index=False
)

print("Category-wise sales analysis completed!")
print(analysis.to_string(index=False))
