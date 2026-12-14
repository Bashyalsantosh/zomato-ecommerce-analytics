import streamlit as st
import plotly.express as px
import pandas as pd

from dashboards.data_loader import load_dashboard_data


st.set_page_config(
    page_title="Zomato Analytics Dashboard",
    page_icon="🍽️",
    layout="wide",
)


@st.cache_data
def get_data():
    return load_dashboard_data()


st.title("🍽️ Zomato E-commerce Analytics")
st.caption(
    "Business Overview | Based on validated processed datasets"
)

try:
    orders, users, validation = get_data()
except Exception as exc:
    st.error(f"Dashboard data loading failed: {exc}")
    st.stop()


# Sidebar filters
st.sidebar.header("Dashboard Filters")

min_date = orders["order_date_clean"].min().date()
max_date = orders["order_date_clean"].max().date()

date_range = st.sidebar.date_input(
    "Select date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

if not isinstance(date_range, (tuple, list)) or len(date_range) != 2:
    st.warning("Please select both start and end dates.")
    st.stop()

start_date, end_date = date_range

if start_date > end_date:
    st.error("Start date cannot be after end date.")
    st.stop()


filtered_orders = orders[
    orders["order_date_clean"].dt.date.between(start_date, end_date)
].copy()

if filtered_orders.empty:
    st.warning("No activity records found for the selected date range.")
    st.stop()


# KPI calculations
activity_records = len(filtered_orders)
active_customers = filtered_orders["user_id"].nunique()
active_restaurants = filtered_orders["r_id"].nunique()

inr_records = filtered_orders[
    filtered_orders["currency_clean"] == "INR"
]

inr_recorded_amount = inr_records["sales_amount"].sum()


st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Activity Records",
    f"{activity_records:,}"
)

col2.metric(
    "Active Customers",
    f"{active_customers:,}"
)

col3.metric(
    "Active Restaurants",
    f"{active_restaurants:,}"
)

col4.metric(
    "INR Recorded Sales Amount",
    f"₹{inr_recorded_amount:,.0f}"
)


st.caption(
    "Note: Activity records are not confirmed unique orders. "
    "Recorded sales amount is not independently verified revenue. "
    "USD records are excluded from the INR amount KPI."
)


# Activity trend
st.divider()
st.subheader("Monthly Activity Trend")

first_activity_date = filtered_orders["order_date_clean"].min()
last_activity_date = filtered_orders["order_date_clean"].max()

partial_months = []

if first_activity_date.day != 1:
    partial_months.append(first_activity_date.strftime("%B %Y"))

if last_activity_date.day != last_activity_date.days_in_month:
    last_month = last_activity_date.strftime("%B %Y")
    if last_month not in partial_months:
        partial_months.append(last_month)

if partial_months:
    st.caption(
        "Note: Partial month coverage: "
        + ", ".join(partial_months)
        + ". Monthly comparisons should be interpreted with caution."
    )
else:
    st.caption("Note: The selected date range covers complete calendar months.")

monthly_activity = (
    filtered_orders
    .assign(
        month=filtered_orders["order_date_clean"].dt.to_period("M").astype(str)
    )
    .groupby("month", as_index=False)
    .agg(activity_records=("user_id", "size"))
)

fig = px.line(
    monthly_activity,
    x="month",
    y="activity_records",
    markers=True,
    title="Monthly Activity Records",
    labels={
        "month": "Month",
        "activity_records": "Activity Records",
    },
)

fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Activity Records",
    hovermode="x unified",
)

st.plotly_chart(fig, use_container_width=True)


# Currency distribution
st.subheader("Currency Distribution")

currency_counts = (
    filtered_orders["currency_clean"]
    .fillna("Missing")
    .value_counts()
    .rename_axis("Currency")
    .reset_index(name="Records")
)

currency_fig = px.bar(
    currency_counts,
    x="Currency",
    y="Records",
    text="Records",
    title="Activity Records by Currency",
)

st.plotly_chart(currency_fig, use_container_width=True)


# Data coverage
st.divider()
st.subheader("Dataset Coverage")

coverage_col1, coverage_col2 = st.columns(2)

coverage_col1.metric(
    "Total Customer Records",
    f"{len(users):,}"
)

coverage_col2.metric(
    "Matched Customer IDs",
    f"{validation['matched_customer_ids']:,}"
)

st.caption(
    "Customer records represent the users dataset. "
    "Active customers represent distinct customer IDs in the selected activity records."
)


# Customer Analytics
st.divider()
st.header("Customer Analytics")
st.caption(
    "Demographic distributions below represent all registered customer records, "
    "not only customers active in the selected date range."
)

st.subheader("Customer Demographics")

customer_col1, customer_col2 = st.columns(2)

with customer_col1:
    gender_data = (
        users["gender"]
        .value_counts()
        .rename_axis("Gender")
        .reset_index(name="Customers")
    )

    gender_fig = px.bar(
        gender_data,
        x="Gender",
        y="Customers",
        text="Customers",
        title="Customers by Gender",
    )
    st.plotly_chart(gender_fig, use_container_width=True)

with customer_col2:
    occupation_data = (
        users["occupation"]
        .value_counts()
        .rename_axis("Occupation")
        .reset_index(name="Customers")
    )

    occupation_fig = px.bar(
        occupation_data,
        x="Occupation",
        y="Customers",
        text="Customers",
        title="Customers by Occupation",
    )
    occupation_fig.update_layout(xaxis_tickangle=-35)
    st.plotly_chart(occupation_fig, use_container_width=True)


# Age distribution
users["age_group"] = pd.cut(
    users["age"],
    bins=[0, 17, 24, 34, 44, 54, 64, 120],
    labels=[
        "Under 18", "18–24", "25–34", "35–44",
        "45–54", "55–64", "65+"
    ],
)

age_data = (
    users["age_group"]
    .value_counts(sort=False)
    .rename_axis("Age Group")
    .reset_index(name="Customers")
)

age_fig = px.bar(
    age_data,
    x="Age Group",
    y="Customers",
    text="Customers",
    title="Customer Age Distribution",
)

st.plotly_chart(age_fig, use_container_width=True)


# Data Quality
st.divider()
st.header("Data Quality Monitoring")

st.caption(
    "Quality counts below apply to the selected date range. "
    "Flags may overlap; do not add them to calculate distinct affected records."
)

quality_flags = {
    "Missing Restaurant ID": "missing_restaurant_id",
    "Negative Sales Amount": "negative_sales_amount",
    "Zero Sales Amount": "zero_sales_amount",
    "Invalid Order Date": "invalid_order_date",
    "Unsupported Currency": "unsupported_currency",
    "High Quantity": "high_quantity_flag",
}

quality_results = []

for label, column in quality_flags.items():
    count = int(
        filtered_orders[column]
        .fillna(False)
        .astype(bool)
        .sum()
    )

    quality_results.append({
        "Quality Check": label,
        "Affected Records": count,
        "Percentage": round(
            count / len(filtered_orders) * 100, 2
        ),
    })

quality_df = pd.DataFrame(quality_results)

quality_col1, quality_col2 = st.columns(2)

with quality_col1:
    st.subheader("Quality Summary")
    st.dataframe(
        quality_df,
        hide_index=True,
        use_container_width=True,
    )

with quality_col2:
    quality_fig = px.bar(
        quality_df,
        x="Quality Check",
        y="Affected Records",
        text="Affected Records",
        title="Data Quality Flags",
    )
    quality_fig.update_layout(xaxis_tickangle=-35)
    st.plotly_chart(quality_fig, use_container_width=True)

st.caption(
    "High quantity is a statistical review flag, not proof of an error or fraud. "
    "Negative and zero amounts are shown as separate quality checks."
)
