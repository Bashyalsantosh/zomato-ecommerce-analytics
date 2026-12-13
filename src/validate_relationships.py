from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")

# Load only the columns required for relationship validation
customers = pd.read_csv(
    RAW_DIR / "users.csv",
    usecols=["user_id"]
)

orders = pd.read_csv(
    RAW_DIR / "orders.csv",
    usecols=["user_id", "r_id"]
)

print("=== CUSTOMER-ORDER RELATIONSHIP VALIDATION ===")

# 1. Check data types
print("\nDATA TYPES")
print("Customer user_id:", customers["user_id"].dtype)
print("Order user_id:", orders["user_id"].dtype)

# 2. Normalize IDs for comparison
customer_ids = pd.to_numeric(
    customers["user_id"],
    errors="coerce"
)

order_user_ids = pd.to_numeric(
    orders["user_id"],
    errors="coerce"
)

# 3. Check invalid IDs
print("\nINVALID ID CHECK")
print("Invalid customer IDs:", customer_ids.isna().sum())
print("Invalid order user IDs:", order_user_ids.isna().sum())

# 4. Check customer key uniqueness
print("\nCUSTOMER KEY CHECK")
print("Customer IDs:", len(customer_ids))
print("Unique customer IDs:", customer_ids.nunique())
print("Duplicate customer IDs:", customer_ids.duplicated().sum())

# 5. Check referential integrity
valid_customer_ids = set(customer_ids.dropna())

orphan_mask = (
    order_user_ids.notna()
    & ~order_user_ids.isin(valid_customer_ids)
)

print("\nREFERENTIAL INTEGRITY")
print("Total order records:", len(orders))
print("Orders with valid user IDs:",
      order_user_ids.isin(valid_customer_ids).sum())
print("Orders with invalid user IDs:", orphan_mask.sum())

# 6. Check restaurant ID availability
print("\nRESTAURANT ID CHECK")
print("Missing restaurant IDs:", orders["r_id"].isna().sum())
print("Unique restaurant IDs:", orders["r_id"].nunique())

print("\nRELATIONSHIP VALIDATION COMPLETED")
