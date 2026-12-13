from pathlib import Path
import pandas as pd

RAW_FILE = Path("data/raw/orders.csv")
CLEAN_FILE = Path("data/processed/orders_cleaned.csv")
SUMMARY_FILE = Path("data/processed/orders_quality_summary.csv")

print("=== CLEANED ORDERS VALIDATION ===")

# 1. Check output files
assert RAW_FILE.exists(), "Raw file is missing"
assert CLEAN_FILE.exists(), "Cleaned file is missing"
assert SUMMARY_FILE.exists(), "Quality summary is missing"

raw = pd.read_csv(RAW_FILE)
clean = pd.read_csv(CLEAN_FILE)

# 2. Check record preservation
assert len(raw) == len(clean), "Record count mismatch"

assert clean["source_record_number"].is_unique
assert clean["source_record_number"].tolist() == list(
    range(1, len(raw) + 1)
)

print("PASS: Record count and source references")

# 3. Check original columns are unchanged
pd.testing.assert_frame_equal(
    raw.reset_index(drop=True),
    clean[raw.columns].reset_index(drop=True),
    check_dtype=False
)

print("PASS: Original source columns preserved")

# 4. Check currency normalization
expected_currency = (
    raw["currency"]
    .astype("string")
    .str.strip()
    .str.upper()
)

assert clean["currency_clean"].astype("string").equals(expected_currency)

assert clean["currency_clean"].value_counts().to_dict() == {
    "INR": 150279,
    "USD": 2
}

print("PASS: Currency normalization")

# 5. Check quality flags
assert clean["missing_restaurant_id"].sum() == 1617
assert clean["negative_sales_amount"].sum() == 2
assert clean["zero_sales_amount"].sum() == 1609
assert clean["invalid_order_date"].sum() == 0
assert clean["unsupported_currency"].sum() == 0
assert clean["high_quantity_flag"].sum() == 1499

print("PASS: Data quality flags")

# 6. Check date parsing
parsed_dates = pd.to_datetime(
    raw["order_date"],
    errors="coerce"
)

assert clean["order_date_clean"].equals(
    parsed_dates.astype("str").replace("NaT", pd.NA)
) or (
    pd.to_datetime(clean["order_date_clean"], errors="coerce")
    .equals(parsed_dates)
)

print("PASS: Date parsing")

# 7. Check quality summary
summary = pd.read_csv(SUMMARY_FILE)

assert summary.loc[
    summary["metric"] == "total_records", "count"
].iloc[0] == len(raw)

print("PASS: Quality summary")

print("\nALL CLEANED DATA VALIDATIONS PASSED")
