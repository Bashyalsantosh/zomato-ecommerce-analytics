from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

ORDERS_FILE = PROJECT_ROOT / "data" / "processed" / "orders_cleaned.csv"
USERS_FILE = PROJECT_ROOT / "data" / "processed" / "users_staging.csv"

ORDER_REQUIRED_COLUMNS = {
    "order_date_clean",
    "sales_qty",
    "sales_amount",
    "currency_clean",
    "user_id",
    "r_id",
}

USER_REQUIRED_COLUMNS = {
    "user_id",
    "age",
    "gender",
    "marital_status",
    "occupation",
    "monthly_income",
    "educational_qualifications",
    "family_size",
}


def load_dashboard_data():
    """Load and validate processed Zomato datasets."""

    if not ORDERS_FILE.exists():
        raise FileNotFoundError(
            f"Orders dataset not found: {ORDERS_FILE}"
        )

    if not USERS_FILE.exists():
        raise FileNotFoundError(
            f"Users dataset not found: {USERS_FILE}"
        )

    orders = pd.read_csv(ORDERS_FILE)
    users = pd.read_csv(USERS_FILE)

    missing_order_columns = ORDER_REQUIRED_COLUMNS - set(orders.columns)
    missing_user_columns = USER_REQUIRED_COLUMNS - set(users.columns)

    if missing_order_columns:
        raise ValueError(
            f"Missing columns in orders dataset: "
            f"{sorted(missing_order_columns)}"
        )

    if missing_user_columns:
        raise ValueError(
            f"Missing columns in users dataset: "
            f"{sorted(missing_user_columns)}"
        )

    # Prepare analytical data types.
    orders["order_date_clean"] = pd.to_datetime(
        orders["order_date_clean"],
        errors="coerce"
    )

    orders["sales_qty"] = pd.to_numeric(
        orders["sales_qty"],
        errors="coerce"
    )

    orders["sales_amount"] = pd.to_numeric(
        orders["sales_amount"],
        errors="coerce"
    )

    users["age"] = pd.to_numeric(users["age"], errors="coerce")
    users["family_size"] = pd.to_numeric(
        users["family_size"],
        errors="coerce"
    )

    # Normalize IDs for reliable join validation.
    order_ids = set(
        orders["user_id"].dropna().astype(str).str.strip()
    )
    user_ids = set(
        users["user_id"].dropna().astype(str).str.strip()
    )

    unmatched_ids = order_ids - user_ids

    validation = {
        "activity_records": len(orders),
        "customer_records": len(users),
        "matched_customer_ids": len(order_ids & user_ids),
        "unmatched_customer_ids": len(unmatched_ids),
        "currency_counts": (
            orders["currency_clean"]
            .fillna("Missing")
            .value_counts()
            .to_dict()
        ),
    }

    if unmatched_ids:
        raise ValueError(
            f"Customer join validation failed. "
            f"{len(unmatched_ids)} unmatched customer IDs found."
        )

    return orders, users, validation
