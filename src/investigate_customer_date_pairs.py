import pandas as pd

orders = pd.read_csv("data/raw/orders.csv")

orders["investigation_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
).dt.date

grouped = orders.groupby(
    ["user_id", "investigation_date"],
    dropna=False
)

repeated = grouped.filter(lambda group: len(group) > 1)

print("=== CUSTOMER DATE PAIR ANALYSIS ===")

print("Repeated records:", len(repeated))

pair_summary = (
    repeated.groupby(
        ["user_id", "investigation_date"],
        dropna=False
    )
    .agg(
        record_count=("sales_qty", "size"),
        unique_restaurants=("r_id", "nunique"),
        missing_restaurant_ids=("r_id", lambda x: x.isna().sum()),
        unique_quantities=("sales_qty", "nunique"),
        unique_amounts=("sales_amount", "nunique"),
        unique_currencies=("currency", "nunique")
    )
    .reset_index()
)

print("\n1. GROUP SIZE DISTRIBUTION")
print(pair_summary["record_count"].value_counts().sort_index())

print("\n2. RESTAURANT ID PATTERNS")
print(
    pair_summary["missing_restaurant_ids"]
    .value_counts()
    .sort_index()
    .rename("number_of_groups")
)

print("\nGroups with two distinct non-null restaurants:",
      int(((pair_summary["unique_restaurants"] == 2) &
           (pair_summary["missing_restaurant_ids"] == 0)).sum()))

print("\nGroups with one missing restaurant ID:",
      int((pair_summary["missing_restaurant_ids"] == 1).sum()))

print("\n3. QUANTITY AND AMOUNT PATTERNS")
print("Groups with different quantities:",
      int((pair_summary["unique_quantities"] > 1).sum()))

print("Groups with different amounts:",
      int((pair_summary["unique_amounts"] > 1).sum()))

print("Groups with different currencies:",
      int((pair_summary["unique_currencies"] > 1).sum()))

print("\nCUSTOMER DATE PAIR ANALYSIS COMPLETED")
