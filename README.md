# 🍽️ Zomato E-commerce Analytics

<p align="center">
  <strong>Customer, order and food data — from raw CSVs to trustworthy analytics.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12+"/>
  <img src="https://img.shields.io/badge/Analytics-Data%20Quality-0F766E?style=for-the-badge" alt="Data quality"/>
  <img src="https://img.shields.io/badge/Status-In%20Progress-F59E0B?style=for-the-badge" alt="Project in progress"/>
  <img src="https://img.shields.io/badge/Platform-Google%20Cloud%20Shell-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white" alt="Google Cloud Shell"/>
</p>

---

## 📌 Project overview

This portfolio project explores an educational Zomato-themed dataset using Python and pandas. The work focuses on understanding the source data before drawing business conclusions: profiling the CSV files, auditing data quality, investigating record grain, validating relationships, and documenting the schema.

**The goal is not simply to produce charts. It is to build an evidence-based analytics workflow in which every metric and join has a defensible meaning.**

> **Dataset disclaimer:** This is an educational/public dataset, not verified official Zomato operational data. Findings should not be interpreted as statements about Zomato's actual business performance.

## 🎯 Current project status

<details>
<summary><strong>Completed — data inspection and validation</strong></summary>

- [x] Project structure and Git setup
- [x] Initial profiling of users, orders and food datasets
- [x] Customer data validation
- [x] Customer-to-orders reference validation
- [x] Orders data-quality audit and anomaly investigation
- [x] Orders cleaning pipeline with source-row traceability
- [x] Cleaned-orders validation
- [x] Orders record-grain investigation
- [x] Food dataset validation
- [x] Schema inventory and candidate-key review

</details>

<details>
<summary><strong>Planned — modeling and analytics</strong></summary>

- [ ] Evidence-based relational data model and ERD
- [ ] SQL data model and analytical queries
- [ ] Customer behavior analysis
- [ ] Business questions, insights and recommendations
- [ ] Dashboard and visual storytelling
- [ ] Final project documentation

</details>

**Current stage:** Data profiling, quality assurance and schema discovery. SQL analytics and dashboard results are not yet presented as completed work.

## 📂 Dataset inventory

| File | Records | Columns | Purpose |
|---|---:|---:|---|
| `users.csv` | 100,000 | 12 | Customer attributes |
| `orders.csv` | 150,281 | 7 | Order-related sales records |
| `food.csv` | 371,561 | 4 | Food item attributes |

Raw CSVs are intentionally excluded from Git. Place the source files in `data/raw/` locally before running the scripts. Do not commit raw or processed customer-level data.

### Important data findings

| Area | Observed result | Interpretation |
|---|---|---|
| Customer IDs | 100,000 unique, non-null `user_id` values | Strong candidate key in the source |
| Customer references | 150,281 order-side references; 0 unmatched | Source-level customer reference validation passed |
| Restaurant IDs | 1,617 missing values in `orders.csv` | Restaurant attribution is incomplete |
| Sales amount | 2 negative and 1,609 zero values | Flagged for review; business meaning is not assumed |
| Currency | 150,279 INR and 2 USD after normalization | USD sample is too small for reliable comparison |
| Order identifier | No verified `order_id` column | Business order grain remains unresolved |
| Food relationship | `orders.csv` has no `f_id` | A direct food-to-order join cannot be established |

**Counting rule:** 150,281 is the number of order-related source records, not a confirmed count of unique business orders.

## 🔗 Relationship discovery

The only currently validated source-level relationship is:

```mermaid
erDiagram
    USERS ||--o{ ORDERS : "user_id reference"
    FOOD {
        string f_id PK
        string item
        string veg_or_non_veg
    }
    USERS {
        int user_id PK
    }
    ORDERS {
        int user_id
        float r_id
        string order_date
        int sales_qty
        int sales_amount
        string currency
    }
```

The diagram communicates the observed customer-reference relationship; it does **not** claim that a database foreign-key constraint exists. The food dataset is shown separately because no reliable join key to orders is present. A restaurant master dataset is also unavailable.

## 🧰 Tech stack

- **Python** — analysis and automation
- **pandas** — CSV profiling, validation and transformation
- **Git & GitHub** — version control and project history
- **Google Cloud Shell** — development environment
- **SQL and dashboarding** — planned next phases

## 🗂️ Repository structure

```text
zomato-ecommerce-analytics/
├── data/
│   ├── raw/                 # Source CSVs (not committed)
│   └── processed/           # Generated CSVs (not committed)
├── reports/
│   ├── profiling/           # Dataset profiling outputs
│   ├── data-dictionary/
│   ├── data_grain_investigation.md
│   ├── food_data_validation.md
│   └── schema_inventory.md
├── src/
│   ├── profile_data.py
│   ├── audit_data.py
│   ├── audit_orders.py
│   ├── audit_order_metrics.py
│   ├── audit_order_patterns.py
│   ├── investigate_orders.py
│   ├── investigate_data_grain.py
│   ├── investigate_customer_date_pairs.py
│   ├── check_restaurant_missing_shift.py
│   ├── clean_orders.py
│   ├── validate_cleaned_orders.py
│   ├── validate_customers.py
│   ├── validate_food.py
│   ├── validate_relationships.py
│   └── schema_inventory.py
├── tests/
├── dashboards/
├── notebooks/
├── sql/
├── logs/
└── README.md
```

## 🚀 Run locally

### 1. Clone the repository

```bash
git clone https://github.com/Bashyalsantosh/zomato-ecommerce-analytics.git
cd zomato-ecommerce-analytics
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install the current analysis dependency

```bash
python -m pip install --upgrade pip
python -m pip install pandas
```

### 4. Add the source datasets

Place these files in `data/raw/`:

```text
data/raw/
├── users.csv
├── orders.csv
└── food.csv
```

The source dataset is not stored in this repository. Obtain it from the dataset publisher and follow its usage terms. Do not add credentials, passwords, email addresses or other personal data to commits, logs, screenshots or reports.

### 5. Run the schema inventory

```bash
python -m py_compile src/schema_inventory.py
python src/schema_inventory.py
```

Expected report:

```text
reports/schema_inventory.md
```

Other scripts in `src/` perform profiling, audits, cleaning and validation. Run them only after the required source CSVs are available.

## 🛡️ Data quality and privacy principles

1. Preserve raw source files; write transformations to processed outputs.
2. Keep a traceable reference to each source row during cleaning.
3. Flag anomalies for investigation rather than silently deleting them.
4. Do not infer refunds, promotions, unique orders or item prices without evidence.
5. Do not invent joins where source keys are absent.
6. Never expose customer names, emails or passwords in reports or commits.
7. Distinguish observed source-level relationships from enforced database constraints.

## 📚 Documentation

- [Data grain investigation](reports/data_grain_investigation.md)
- [Food data validation](reports/food_data_validation.md)
- [Schema inventory](reports/schema_inventory.md)
- [Profiling outputs](reports/profiling/)

## 🧭 Roadmap

The next milestone is to design a relational model that reflects only supported relationships, documents unresolved grain, and avoids fabricated links between food, orders and restaurants. SQL analytics will follow after the model and its assumptions are reviewed.

## 👤 Author

**Bashyalsantosh**  
GitHub: [@Bashyalsantosh](https://github.com/Bashyalsantosh)

---

<p align="center">
  <sub>Built with a validation-first mindset: understand the data, test the assumptions, then communicate the insight.</sub>
</p>
