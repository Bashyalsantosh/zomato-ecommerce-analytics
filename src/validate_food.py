from pathlib import Path
import pandas as pd

RAW_FILE = Path("data/raw/food.csv")

print("=== FOOD DATA VALIDATION ===")

food = pd.read_csv(RAW_FILE)

total_rows = len(food)

# 1. Dataset structure
print("\n1. DATASET STRUCTURE")
print("Total records:", total_rows)
print("Columns:", food.columns.tolist())

print("\nData types:")
print(food.dtypes)

# 2. Missing values
print("\n2. MISSING VALUE ANALYSIS")
print(food.isna().sum())

# 3. Candidate Primary Key validation
print("\n3. F_ID KEY VALIDATION")

if "f_id" in food.columns:
    print("Missing f_id:", food["f_id"].isna().sum())
    print("Unique f_id:", food["f_id"].nunique())
    print("Duplicate f_id rows:", food["f_id"].duplicated().sum())

    print(
        "f_id candidate primary key:",
        food["f_id"].notna().all()
        and food["f_id"].is_unique
    )
else:
    print("f_id column not found")

# 4. Source index investigation
print("\n4. UNNAMED COLUMN INVESTIGATION")

if "Unnamed: 0" in food.columns:
    source_index = pd.to_numeric(
        food["Unnamed: 0"],
        errors="coerce"
    )

    print("Missing values:", source_index.isna().sum())
    print("Unique values:", source_index.nunique())
    print("Duplicate values:", source_index.duplicated().sum())
    print("Minimum:", source_index.min())
    print("Maximum:", source_index.max())

    expected_index = pd.Series(range(total_rows))

    print(
        "Matches zero-based row sequence:",
        source_index.reset_index(drop=True).equals(expected_index)
    )

# 5. Item validation
print("\n5. ITEM VALIDATION")

if "item" in food.columns:
    print("Missing item:", food["item"].isna().sum())
    print("Unique item names:", food["item"].nunique())
    print("Duplicate item-name rows:", food["item"].duplicated().sum())

# 6. Food category validation
print("\n6. FOOD CATEGORY DISTRIBUTION")

if "veg_or_non_veg" in food.columns:
    print("Missing categories:", food["veg_or_non_veg"].isna().sum())
    print("\nCategory values:")
    print(food["veg_or_non_veg"].value_counts(dropna=False))

# 7. Exact duplicate records
print("\n7. EXACT DUPLICATE ROWS")
print("Exact duplicate rows:", food.duplicated().sum())

# 8. Relationship availability
print("\n8. RELATIONSHIP CHECK")

orders = pd.read_csv("data/raw/orders.csv")

print("f_id exists in orders:", "f_id" in orders.columns)
print("r_id exists in food:", "r_id" in food.columns)

print("\nFOOD DATA VALIDATION COMPLETED")
