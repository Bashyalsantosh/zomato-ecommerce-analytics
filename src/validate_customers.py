from pathlib import Path
import pandas as pd

# Dataset location
file_path = Path("data/raw/users.csv")

# Load customer dataset
df = pd.read_csv(file_path, low_memory=False)

print("=== CUSTOMER TABLE VALIDATION ===")

# 1. Total records
print("\nTOTAL RECORDS")
print("Total rows:", len(df))

# 2. Primary key validation
print("\nUSER ID VALIDATION")

print("Null user IDs:", df["user_id"].isna().sum())
print("Duplicate user IDs:", df["user_id"].duplicated().sum())
print("Unique user IDs:", df["user_id"].nunique())

# 3. Age validation
print("\nAGE VALIDATION")

print("Missing age:", df["Age"].isna().sum())
print("Minimum age:", df["Age"].min())
print("Maximum age:", df["Age"].max())
print("Age below 0:", (df["Age"] < 0).sum())

# 4. Category validation
print("\nCATEGORY VALIDATION")

for column in ["Gender", "Occupation", "Marital Status"]:
    print(f"\n{column}")

    print("Missing:", df[column].isna().sum())

    print("Distinct categories:", df[column].nunique())

    print(df[column].value_counts(dropna=False).to_string())

# 5. Missing value summary
print("\nMISSING VALUE SUMMARY")
print(df.isna().sum().to_string())

print("\nCUSTOMER VALIDATION COMPLETED")
