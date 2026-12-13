from pathlib import Path
import pandas as pd

orders = pd.read_csv(
    Path("data/raw/orders.csv"),
    usecols=["order_date", "r_id"]
)

orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)

orders["period"] = "Before 2019-03"

orders.loc[
    orders["order_date"] >= "2019-03-01",
    "period"
] = "2019-03 onward"

summary = orders.groupby("period").agg(
    total_records=("r_id", "size"),
    missing_ids=("r_id", lambda x: x.isna().sum())
)

summary["missing_rate_pct"] = (
    summary["missing_ids"]
    / summary["total_records"]
    * 100
)

print("=== RESTAURANT ID MISSING RATE SHIFT ===")
print(summary.round(3).to_string())

before = summary.loc[
    "Before 2019-03", "missing_rate_pct"
]

after = summary.loc[
    "2019-03 onward", "missing_rate_pct"
]

print(
    "\nMissing rate increase:",
    round(after / before, 2),
    "times"
)

print("\nSHIFT ANALYSIS COMPLETED")
