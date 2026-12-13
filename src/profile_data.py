from pathlib import Path
import pandas as pd
import json

RAW_DIR = Path("data/raw")
REPORT_DIR = Path("reports/profiling")

REPORT_DIR.mkdir(parents=True, exist_ok=True)

files = list(RAW_DIR.glob("*.csv"))

if not files:
    raise SystemExit("ERROR: No CSV files found in data/raw")

summary = []

for file in files:

    print(f"\nProcessing: {file.name}")

    try:
        df = pd.read_csv(file, low_memory=False)

        profile = {
            "file_name": file.name,
            "total_rows": int(len(df)),
            "total_columns": int(len(df.columns)),
            "columns": []
        }

        for col in df.columns:

            profile["columns"].append({
                "column_name": str(col),
                "data_type": str(df[col].dtype),
                "missing_values": int(df[col].isna().sum()),
                "missing_percentage": round(
                    float(df[col].isna().mean() * 100), 2
                ),
                "unique_values": int(df[col].nunique())
            })

        profile["duplicate_rows"] = int(df.duplicated().sum())

        summary.append(profile)

        print("Rows:", len(df))
        print("Columns:", len(df.columns))
        print("Duplicates:", df.duplicated().sum())
        print("\nSample:")
        print(df.head(3).to_string(index=False))

        output = REPORT_DIR / f"{file.stem}_profile.json"

        with open(output, "w") as f:
            json.dump(profile, f, indent=4)

    except Exception as error:
        print(f"ERROR processing {file.name}: {error}")

with open(REPORT_DIR / "summary.json", "w") as f:
    json.dump(summary, f, indent=4)

print("\nProfiling completed.")
