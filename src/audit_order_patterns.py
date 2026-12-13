from pathlib import Path
import pandas as pd

orders = pd.read_csv(
    Path("data/raw/orders.csv"),
    usecols=[
        "order_date",
        "sales_qty",
        "sales_amount",
        "currency",
        "r_id"
    ]
)

orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)

# Normalize currency for analysis only; raw data remains unchanged.
orders["currency_clean"] = (
    orders["currency"]
    .astype("string")
    .str.strip()
    .str.upper()
)

orders["month"] = orders["order_date"].dt.to_period("M")

print("=== ORDER ANOMALY PATTERN ANALYSIS ===")

# 1. Zero sales by month
print("\n1. ZERO SALES BY MONTH")
zero_sales = orders[orders["sales_amount"] == 0]
print(
    zero_sales.groupby("month")
    .size()
    .sort_values(ascending=False)
    .to_string()
)

# 2. Missing restaurant IDs by month
print("\n2. MISSING RESTAURANT IDs BY MONTH")
missing_rid = orders[orders["r_id"].isna()]
print(
    missing_rid.groupby("month")
    .size()
    .sort_values(ascending=False)
    .to_string()
)

# 3. Currency distribution after whitespace normalization
print("\n3. NORMALIZED CURRENCY DISTRIBUTION")
print(
    orders["currency_clean"]
    .value_counts(dropna=False)
    .to_string()
)

# 4. Sales amount per quantity
print("\n4. SALES AMOUNT PER QUANTITY")

valid_unit_records = orders[
    (orders["sales_qty"] > 0)
    & (orders["sales_amount"] > 0)
].copy()

valid_unit_records["amount_per_qty"] = (
    valid_unit_records["sales_amount"]
    / valid_unit_records["sales_qty"]
)

print(
    valid_unit_records["amount_per_qty"]
    .describe(percentiles=[0.25, 0.50, 0.75, 0.95, 0.99])
    .to_string()
)

# 5. Highest quantities without exposing user IDs
print("\n5. TOP 10 QUANTITY RECORDS")
print(
    orders.nlargest(10, "sales_qty")[
        ["order_date", "sales_qty", "sales_amount", "currency_clean"]
    ].to_string(index=False)
)

# 6. Highest amounts without exposing user IDs
print("\n6. TOP 10 SALES AMOUNT RECORDS")
print(
    orders.nlargest(10, "sales_amount")[
        ["order_date", "sales_qty", "sales_amount", "currency_clean"]
    ].to_string(index=False)
)

print("\nPATTERN ANALYSIS COMPLETED")
