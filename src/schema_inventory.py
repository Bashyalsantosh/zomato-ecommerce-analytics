from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
REPORT = ROOT / "reports" / "schema_inventory.md"

FILES = ["users.csv", "orders.csv", "food.csv"]

tables = {}

lines = [
    "# Zomato Analytics — Schema Inventory",
    "",
    "Educational dataset; not verified official Zomato data.",
    "Raw files are read-only.",
    ""
]

for filename in FILES:
    df = pd.read_csv(RAW / filename, low_memory=False)
    tables[filename] = df

    lines.extend([
        f"## {filename}",
        "",
        f"- Rows: {len(df):,}",
        f"- Columns: {len(df.columns)}",
        f"- Exact duplicate rows: {df.duplicated().sum():,}",
        "",
        "| Column | Type | Missing | Unique | Candidate key |",
        "|---|---|---:|---:|---|"
    ])

    keys = []

    for col in df.columns:
        s = df[col]
        is_key = (
            (filename == "users.csv" and col == "user_id")
            or (filename == "food.csv" and col == "f_id")
        )

        if is_key:
            keys.append(col)

        lines.append(
            f"| `{col}` | `{s.dtype}` | {s.isna().sum():,} "
            f"| {s.nunique():,} | {'Yes' if is_key else 'No'} |"
        )

    lines.extend([
        "",
        "**Candidate keys:** " + (", ".join(keys) if keys else "None"),
        ""
    ])

users = tables["users.csv"]
orders = tables["orders.csv"]

if "user_id" in users.columns and "user_id" in orders.columns:
    valid_ids = set(users["user_id"].dropna())
    refs = orders["user_id"].dropna()
    unmatched = int((~refs.isin(valid_ids)).sum())
    relationship = f"{len(refs):,} references; {unmatched:,} unmatched"
else:
    relationship = "Required columns unavailable"

lines.extend([
    "## Relationships",
    "",
    f"- users.user_id -> orders.user_id: {relationship}",
    "- orders.f_id -> food.f_id: Not possible; orders has no f_id.",
    "- food.r_id -> orders.r_id: Not possible; food has no r_id.",
    "- orders.r_id -> restaurant master: No master dataset available.",
    "",
    "## Limitations",
    "",
    "- Candidate keys are not database constraints.",
    "- Business order grain remains unconfirmed.",
    "- Do not invent joins or deduplicate without evidence.",
    "- Sensitive customer values are excluded.",
    ""
])

REPORT.parent.mkdir(parents=True, exist_ok=True)
REPORT.write_text("\n".join(lines), encoding="utf-8")

print("SCHEMA INVENTORY COMPLETED")
print(f"Report: {REPORT.relative_to(ROOT)}")

for filename, df in tables.items():
    print(f"{filename}: {len(df):,} rows, {len(df.columns)} columns")

print("Sensitive values: NOT printed")
print("Raw files: NOT modified")
