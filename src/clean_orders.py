from pathlib import Path
import pandas as pd

RAW_FILE = Path("data/raw/orders.csv")
OUTPUT_DIR = Path("data/processed")

OUTPUT_FILE = OUTPUT_DIR / "orders_cleaned.csv"
SUMMARY_FILE = OUTPUT_DIR / "orders_quality_summary.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=== ORDERS CLEANING PIPELINE ===")

# 1. Load source data
orders = pd.read_csv(RAW_FILE)

original_rows = len(orders)

# Do not assume this is a unique business order ID.
# It is only a source-file row reference.
orders.insert(
    0,
    "source_record_number",
    range(1, original_rows + 1)
)

# 2. Normalize currency without overwriting original currency
orders["currency_clean"] = (
    orders["currency"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# 3. Parse dates while preserving original date column
orders["order_date_clean"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)

# 4. Create data quality flags
orders["missing_restaurant_id"] = orders["r_id"].isna()

orders["negative_sales_amount"] = (
    orders["sales_amount"] < 0
)

orders["zero_sales_amount"] = (
    orders["sales_amount"] == 0
)

orders["invalid_order_date"] = (
    orders["order_date_clean"].isna()
)

orders["unsupported_currency"] = (
    ~orders["currency_clean"].isin(["INR", "USD"])
)

# 5. Calculate high-quantity flag using the observed 99th percentile.
# This is an investigation flag, NOT a deletion rule.
quantity_threshold = orders["sales_qty"].quantile(0.99)

orders["high_quantity_flag"] = (
    orders["sales_qty"] > quantity_threshold
)

# 6. Validate record preservation
assert len(orders) == original_rows
assert orders["source_record_number"].is_unique

# 7. Create quality summary
summary = pd.DataFrame({
    "metric": [
        "total_records",
        "missing_restaurant_id",
        "negative_sales_amount",
        "zero_sales_amount",
        "invalid_order_date",
        "unsupported_currency",
        "high_quantity_flag"
    ],
    "count": [
        len(orders),
        int(orders["missing_restaurant_id"].sum()),
        int(orders["negative_sales_amount"].sum()),
        int(orders["zero_sales_amount"].sum()),
        int(orders["invalid_order_date"].sum()),
        int(orders["unsupported_currency"].sum()),
        int(orders["high_quantity_flag"].sum())
    ]
})

# 8. Save cleaned dataset and quality summary
orders.to_csv(OUTPUT_FILE, index=False)
summary.to_csv(SUMMARY_FILE, index=False)

print("\nRECORD VALIDATION")
print("Original records:", original_rows)
print("Cleaned records:", len(orders))

print("\nCURRENCY DISTRIBUTION")
print(orders["currency_clean"].value_counts().to_string())

print("\nDATA QUALITY SUMMARY")
print(summary.to_string(index=False))

print("\nOUTPUT FILES")
print(OUTPUT_FILE)
print(SUMMARY_FILE)

print("\nORDERS CLEANING COMPLETED")
