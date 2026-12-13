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

orders["currency_clean"] = (
    orders["currency"]
    .astype("string")
    .str.strip()
    .str.upper()
)

orders["month"] = orders["order_date"].dt.to_period("M")

print("=== ORDER METRICS INVESTIGATION ===")

# 1. Monthly restaurant ID missing rate
print("\n1. MONTHLY RESTAURANT ID MISSING RATE")

monthly = orders.groupby("month").agg(
    total_records=("r_id", "size"),
    missing_restaurant_ids=("r_id", lambda x: x.isna().sum())
)

monthly["missing_rate_pct"] = (
    monthly["missing_restaurant_ids"]
    / monthly["total_records"]
    * 100
)

print(
    monthly.sort_values(
        "missing_rate_pct",
        ascending=False
    ).round(2).to_string()
)

# 2. Amount per quantity by currency
print("\n2. AMOUNT PER QUANTITY BY CURRENCY")

valid = orders[
    (orders["sales_qty"] > 0)
    & (orders["sales_amount"] > 0)
].copy()

valid["amount_per_qty"] = (
    valid["sales_amount"] / valid["sales_qty"]
)

for currency, group in valid.groupby("currency_clean"):
    print(f"\nCurrency: {currency}")
    print("Records:", len(group))
    print(
        group["amount_per_qty"]
        .describe(percentiles=[0.50, 0.95, 0.99])
        .round(2)
        .to_string()
    )

# 3. Negative and zero amounts by currency
print("\n3. NEGATIVE AND ZERO AMOUNTS BY CURRENCY")

currency_quality = orders.groupby("currency_clean").agg(
    total_records=("sales_amount", "size"),
    negative_amounts=("sales_amount", lambda x: (x < 0).sum()),
    zero_amounts=("sales_amount", lambda x: (x == 0).sum())
)

print(currency_quality.to_string())

print("\nORDER METRICS INVESTIGATION COMPLETED")
