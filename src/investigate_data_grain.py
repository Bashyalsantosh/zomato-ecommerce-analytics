from pathlib import Path
import pandas as pd

RAW_FILE = Path("data/raw/orders.csv")

print("=== DATA GRAIN INVESTIGATION ===")

orders = pd.read_csv(RAW_FILE)

total_rows = len(orders)

# 1. Inspect available columns
print("\n1. DATASET STRUCTURE")
print("Total records:", total_rows)
print("Columns:", orders.columns.tolist())

# 2. Investigate Unnamed: 0
print("\n2. UNNAMED COLUMN INVESTIGATION")

if "Unnamed: 0" in orders.columns:
    index_col = orders["Unnamed: 0"]

    print("Missing values:", index_col.isna().sum())
    print("Unique values:", index_col.nunique())
    print("Duplicate values:", index_col.duplicated().sum())

    numeric_index = pd.to_numeric(index_col, errors="coerce")

    print("Numeric conversion failures:", numeric_index.isna().sum())
    print("Minimum value:", numeric_index.min())
    print("Maximum value:", numeric_index.max())
    print("Monotonically increasing:", numeric_index.is_monotonic_increasing)

    expected_index = pd.Series(range(total_rows))

    print(
        "Exactly matches 0-based row sequence:",
        numeric_index.reset_index(drop=True).equals(expected_index)
    )
else:
    print("Unnamed: 0 column not found")

# 3. Normalize date for investigation only
orders["investigation_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
).dt.date

# 4. Check repeated customer-date-restaurant combinations
print("\n3. CUSTOMER + DATE + RESTAURANT COMBINATION")

business_key = [
    "user_id",
    "investigation_date",
    "r_id"
]

duplicate_mask = orders.duplicated(
    subset=business_key,
    keep=False
)

duplicate_groups = (
    orders.groupby(business_key, dropna=False)
    .size()
)

repeated_groups = duplicate_groups[duplicate_groups > 1]

print("Total records:", total_rows)
print("Records belonging to repeated combinations:", int(duplicate_mask.sum()))
print("Number of repeated combinations:", len(repeated_groups))
print("Extra records beyond first occurrence:", int((repeated_groups - 1).sum()))

# 5. Check whether repeated combinations have identical quantities and amounts
print("\n4. REPEATED COMBINATION WITH QUANTITY AND AMOUNT")

extended_key = business_key + [
    "sales_qty",
    "sales_amount",
    "currency"
]

extended_groups = (
    orders.groupby(extended_key, dropna=False)
    .size()
)

identical_groups = extended_groups[extended_groups > 1]

print("Repeated exact combinations:", len(identical_groups))
print(
    "Records in repeated exact combinations:",
    int(identical_groups.sum())
)

# 6. Check repeated customer-date combinations across restaurants
print("\n5. CUSTOMER + DATE COMBINATION")

customer_date_groups = (
    orders.groupby(
        ["user_id", "investigation_date"],
        dropna=False
    )
    .size()
)

repeated_customer_dates = customer_date_groups[
    customer_date_groups > 1
]

print("Repeated customer-date combinations:", len(repeated_customer_dates))
print(
    "Records in repeated customer-date combinations:",
    int(repeated_customer_dates.sum())
)

# 7. Check date and restaurant null patterns
print("\n6. KEY FIELD QUALITY")

for column in ["user_id", "order_date", "r_id"]:
    print(f"{column} missing:", orders[column].isna().sum())

print("\nDATA GRAIN INVESTIGATION COMPLETED")
