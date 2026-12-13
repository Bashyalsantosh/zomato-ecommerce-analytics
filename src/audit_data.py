from pathlib import Path
import pandas as pd

RAW = Path("data/raw")

for file in sorted(RAW.glob("*.csv")):
    df = pd.read_csv(file, low_memory=False)

    print(f"\n{'=' * 65}")
    print(f"FILE: {file.name}")
    print(f"ROWS: {len(df):,}")
    print(f"COLUMNS: {len(df.columns)}")

    print("\nCOLUMN TYPES:")
    print(df.dtypes.to_string())

    print("\nMISSING VALUES:")
    print(df.isna().sum().to_string())

    print("\nCANDIDATE KEY CHECKS:")
    for col in df.columns:
        if col.lower() in {
            "user_id", "order_id", "r_id", "f_id", "id"
        }:
            print(
                f"{col}: unique={df[col].nunique(dropna=True):,}, "
                f"null={df[col].isna().sum():,}"
            )

    if file.name == "orders.csv":
        print("\nORDER DATA CHECKS:")
        print("Negative sales_amount:", (df["sales_amount"] < 0).sum())
        print("Zero sales_amount:", (df["sales_amount"] == 0).sum())
        print("Negative sales_qty:", (df["sales_qty"] < 0).sum())
        print("Zero sales_qty:", (df["sales_qty"] == 0).sum())

        dates = pd.to_datetime(df["order_date"], errors="coerce")
        print("Invalid dates:", dates.isna().sum())
        print("Date range:", dates.min(), "to", dates.max())

        print("\nCurrency distribution:")
        print(df["currency"].value_counts(dropna=False).to_string())

    if file.name == "users.csv":
        print("\nUSER DATA CHECKS:")
        for col in ["Age", "Gender", "Occupation", "Marital Status"]:
            if col in df.columns:
                print(f"\n{col}:")
                print(df[col].value_counts(dropna=False).head(15).to_string())

    if file.name == "food.csv":
        print("\nFOOD CATEGORY CHECK:")
        if "veg_or_non_veg" in df.columns:
            print(df["veg_or_non_veg"].value_counts(dropna=False).to_string())

print("\nAudit completed. No personal field values were printed.")
