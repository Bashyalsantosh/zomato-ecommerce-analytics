from pathlib import Path
import pandas as pd

orders = pd.read_csv(
    Path("data/raw/orders.csv"),
    usecols=[
        "order_date",
        "sales_qty",
        "sales_amount",
        "currency",
        "user_id",
        "r_id"
    ]
)

print("=== ANOMALOUS ORDER RECORDS INVESTIGATION ===")

# 1. Negative sales amounts
print("\n1. NEGATIVE SALES AMOUNTS")
negative = orders[orders["sales_amount"] < 0]
print("Count:", len(negative))
print(negative.to_string(index=False))

# 2. Zero sales amounts
print("\n2. ZERO SALES AMOUNTS")
zero = orders[orders["sales_amount"] == 0]
print("Count:", len(zero))
print(zero.head(10).to_string(index=False))

# 3. USD currency records
print("\n3. USD RECORDS")
usd = orders[
    orders["currency"].astype("string").str.strip().str.upper() == "USD"
]
print("Count:", len(usd))
print(usd.to_string(index=False))

# 4. Currency values with exact representations
print("\n4. EXACT CURRENCY VALUES")
for value, count in orders["currency"].value_counts(dropna=False).items():
    print(repr(value), ":", count)

# 5. Highest sales amounts
print("\n5. TOP 10 SALES AMOUNTS")
print(
    orders.nlargest(10, "sales_amount").to_string(index=False)
)

# 6. Highest sales quantities
print("\n6. TOP 10 SALES QUANTITIES")
print(
    orders.nlargest(10, "sales_qty").to_string(index=False)
)

# 7. Missing restaurant IDs
print("\n7. MISSING RESTAURANT ID RECORDS")
missing_restaurant = orders[orders["r_id"].isna()]
print("Count:", len(missing_restaurant))
print(missing_restaurant.head(10).to_string(index=False))

print("\nINVESTIGATION COMPLETED")
