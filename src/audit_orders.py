from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")

# Load required order columns only
orders = pd.read_csv(
    RAW_DIR / "orders.csv",
    usecols=[
        "order_date",
        "sales_qty",
        "sales_amount",
        "currency",
        "user_id",
        "r_id"
    ]
)

print("=== ORDERS DATA QUALITY AUDIT ===")

# 1. Basic record information
print("\nRECORD SUMMARY")
print("Total rows:", len(orders))
print("Total columns:", len(orders.columns))

# 2. Restaurant ID investigation
print("\nRESTAURANT ID INVESTIGATION")

print("Missing restaurant IDs:", orders["r_id"].isna().sum())

print("Non-null restaurant IDs:", orders["r_id"].count())

print("Distinct restaurant IDs:", orders["r_id"].nunique())

print("Repeated restaurant ID rows:",
      orders["r_id"].notna().sum()
      - orders["r_id"].nunique())

print("\nMost frequent restaurant IDs:")
print(orders["r_id"].value_counts().head(10).to_string())

# 3. Sales amount investigation
print("\nSALES AMOUNT INVESTIGATION")

print("Missing sales amounts:", orders["sales_amount"].isna().sum())
print("Negative sales amounts:", (orders["sales_amount"] < 0).sum())
print("Zero sales amounts:", (orders["sales_amount"] == 0).sum())

print("Minimum sales amount:", orders["sales_amount"].min())
print("Maximum sales amount:", orders["sales_amount"].max())

# 4. Sales quantity investigation
print("\nSALES QUANTITY INVESTIGATION")

print("Missing quantities:", orders["sales_qty"].isna().sum())
print("Negative quantities:", (orders["sales_qty"] < 0).sum())
print("Zero quantities:", (orders["sales_qty"] == 0).sum())

print("Minimum quantity:", orders["sales_qty"].min())
print("Maximum quantity:", orders["sales_qty"].max())

# 5. Currency investigation
print("\nCURRENCY DISTRIBUTION")
print(orders["currency"].value_counts(dropna=False).to_string())

# 6. Date investigation
print("\nDATE INVESTIGATION")

dates = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)

print("Missing or invalid dates:", dates.isna().sum())
print("Earliest date:", dates.min())
print("Latest date:", dates.max())

print("\nYEAR DISTRIBUTION")
print(dates.dt.year.value_counts().sort_index().to_string())

print("\nORDERS AUDIT COMPLETED")
