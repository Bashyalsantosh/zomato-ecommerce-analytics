from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_DIR / "data" / "raw"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

CONFIG = {
    "users": {
        "source": "users.csv",
        "columns": [
            "user_id",
            "Age",
            "Gender",
            "Marital Status",
            "Occupation",
            "Monthly Income",
            "Educational Qualifications",
            "Family size",
        ],
        "output": "users_staging.csv",
    },
    "orders": {
        "source": "orders.csv",
        "columns": [
            "order_date",
            "sales_qty",
            "sales_amount",
            "currency",
            "user_id",
            "r_id",
        ],
        "output": "orders_staging.csv",
    },
    "food": {
        "source": "food.csv",
        "columns": [
            "f_id",
            "item",
            "veg_or_non_veg",
        ],
        "output": "food_staging.csv",
    },
}

for name, config in CONFIG.items():
    source = RAW_DIR / config["source"]
    output = PROCESSED_DIR / config["output"]

    df = pd.read_csv(source)

    missing = set(config["columns"]) - set(df.columns)
    if missing:
        raise ValueError(f"{name}: Missing expected columns: {sorted(missing)}")

    staging = df[config["columns"]].copy()
    staging.columns = [column.lower().replace(" ", "_") for column in staging.columns]

    staging.insert(
        0,
        "source_record_number",
        range(1, len(staging) + 1),
    )

    staging.to_csv(output, index=False)

    print(
        f"{name}: {len(staging):,} rows prepared | "
        f"{len(staging.columns)} columns | {output.name}"
    )

print("STAGING CSV PREPARATION COMPLETED")
