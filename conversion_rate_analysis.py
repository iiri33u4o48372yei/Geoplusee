
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Locate dataset
matches = list(BASE_DIR.rglob("geopulse_retail_mobility.csv"))

if not matches:
    raise FileNotFoundError("GeoPulse dataset not found.")

df = pd.read_csv(matches[0])

# Find visitor and transaction columns
visitor_candidates = [
    "visitors", "footfall", "customer_visits",
    "total_visitors", "visitor_count"
]

transaction_candidates = [
    "transactions", "purchases", "orders",
    "purchase_count", "total_transactions"
]

visitor_col = next(
    (c for c in df.columns if c.lower() in visitor_candidates),
    None
)

transaction_col = next(
    (c for c in df.columns if c.lower() in transaction_candidates),
    None
)

if visitor_col is None or transaction_col is None:
    print("Visitor or transaction column not found.")
    print("Available columns:", df.columns.tolist())
    raise SystemExit("Please check dataset column names.")

# Convert values to numeric
df[visitor_col] = pd.to_numeric(
    df[visitor_col], errors="coerce"
)

df[transaction_col] = pd.to_numeric(
    df[transaction_col], errors="coerce"
)

df = df.dropna(subset=[visitor_col, transaction_col])

# Calculate conversion rate
total_visitors = df[visitor_col].sum()
total_transactions = df[transaction_col].sum()

if total_visitors > 0:
    conversion_rate = (
        total_transactions / total_visitors
    ) * 100
else:
    conversion_rate = 0

# Create report
report = [
    "# GeoPulse - Conversion Rate Analysis",
    "",
    f"- Total visitors: {total_visitors}",
    f"- Total transactions: {total_transactions}",
    f"- Conversion rate: {conversion_rate:.2f}%",
    "",
    "## Formula",
    "Conversion Rate = (Transactions / Visitors) x 100",
]

output_dir = BASE_DIR / "outputs"
output_dir.mkdir(exist_ok=True)

report_path = output_dir / "conversion_rate_report.md"
report_path.write_text("\n".join(report), encoding="utf-8")

print("Conversion rate analysis completed!")
print(f"Total visitors: {total_visitors}")
print(f"Total transactions: {total_transactions}")
print(f"Conversion rate: {conversion_rate:.2f}%")
