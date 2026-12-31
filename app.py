from pathlib import Path

import pandas as pd
import streamlit as st


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Transaction Monitoring Dashboard",
    page_icon="🏦",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_csv(file_name):
    file_path = DATA_DIR / file_name

    if not file_path.exists():
        return pd.DataFrame()

    try:
        return pd.read_csv(file_path)
    except pd.errors.EmptyDataError:
        return pd.DataFrame()


transactions = load_csv("scored_transactions.csv")
alerts = load_csv("fraud_alerts.csv")
accounts = load_csv("account_behavior_summary.csv")


# --------------------------------------------------
# 3. VALIDATE DATA
# --------------------------------------------------

st.title("🏦 Financial Transaction Monitoring System")
st.subheader("Interactive Transaction Dashboard")

if transactions.empty:
    st.error("Transaction data not found or the CSV file is empty.")
    st.info("Please check data/scored_transactions.csv")
    st.stop()

required_columns = [
    "transaction_id",
    "account_id",
    "amount",
    "timestamp"
]

missing_columns = [
    column for column in required_columns
    if column not in transactions.columns
]

if missing_columns:
    st.error(f"Missing transaction columns: {missing_columns}")
    st.stop()

transactions["amount"] = pd.to_numeric(
    transactions["amount"], errors="coerce"
)

transactions["timestamp"] = pd.to_datetime(
    transactions["timestamp"], errors="coerce"
)

transactions = transactions.dropna(
    subset=["amount", "timestamp"]
)

if "risk_score" in transactions.columns:
    transactions["risk_score"] = pd.to_numeric(
        transactions["risk_score"], errors="coerce"
    ).fillna(0)

if "alert_count" in transactions.columns:
    transactions["alert_count"] = pd.to_numeric(
        transactions["alert_count"], errors="coerce"
    ).fillna(0)


# --------------------------------------------------
# 4. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

filtered_df = transactions.copy()

min_date = transactions["timestamp"].min().date()
max_date = transactions["timestamp"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date)
)

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range

    filtered_df = filtered_df[
        (filtered_df["timestamp"].dt.date >= start_date)
        & (filtered_df["timestamp"].dt.date <= end_date)
    ]

min_amount = float(transactions["amount"].min())
max_amount = float(transactions["amount"].max())

st.sidebar.subheader("Amount Filter")

if min_amount < max_amount:
    amount_range = st.sidebar.slider(
        "Transaction Amount (₹)",
        min_value=min_amount,
        max_value=max_amount,
        value=(min_amount, max_amount)
    )

    filtered_df = filtered_df[
        filtered_df["amount"].between(
            amount_range[0], amount_range[1]
        )
    ]

if "transaction_type" in filtered_df.columns:
    types = sorted(
        filtered_df["transaction_type"].dropna().unique().tolist()
    )

    selected_types = st.sidebar.multiselect(
        "Transaction Type",
        options=types,
        default=types
    )

    filtered_df = filtered_df[
        filtered_df["transaction_type"].isin(selected_types)
    ]

search_id = st.sidebar.text_input(
    "Search Transaction ID"
).strip()

search_account = st.sidebar.text_input(
    "Search Account ID"
).strip()

if search_id:
    filtered_df = filtered_df[
        filtered_df["transaction_id"].astype(str).str.contains(
            search_id, case=False, na=False
        )
    ]

if search_account:
    filtered_df = filtered_df[
        filtered_df["account_id"].astype(str).str.contains(
            search_account, case=False, na=False
        )
    ]


# --------------------------------------------------
# 5. DASHBOARD METRICS
# --------------------------------------------------

st.subheader("Transaction Overview")

total_transactions = len(filtered_df)
total_amount = filtered_df["amount"].sum()

if "alert_count" in filtered_df.columns:
    flagged_transactions = int(
        (filtered_df["alert_count"] > 0).sum()
    )
else:
    flagged_transactions = 0

if "risk_level" in filtered_df.columns:
    high_risk_accounts = filtered_df[
        filtered_df["risk_level"]
        .astype(str)
        .str.contains("High|Critical", case=False, na=False)
    ]["account_id"].nunique()
else:
    high_risk_accounts = 0

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Transactions",
    total_transactions
)

col2.metric(
    "Fraud Flagged Transactions",
    flagged_transactions
)

col3.metric(
    "High-Risk Accounts",
    high_risk_accounts
)

col4.metric(
    "Total Transaction Value",
    f"₹{total_amount:,.2f}"
)


# --------------------------------------------------
# 6. RISK DISTRIBUTION
# --------------------------------------------------

st.divider()
st.subheader("Risk Distribution")

if "risk_level" in filtered_df.columns:
    risk_distribution = (
        filtered_df["risk_level"]
        .fillna("Unknown")
        .value_counts()
    )

    if not risk_distribution.empty:
        chart_col, table_col = st.columns(2)

        with chart_col:
            st.bar_chart(risk_distribution)

        with table_col:
            st.write("Risk Level Summary")
            st.dataframe(
    risk_distribution
    .rename("Transactions")
    .rename_axis("Risk Level")
    .reset_index(),
    use_container_width=True,
    hide_index=True
)
else:
    st.info("Risk level information is not available.")



# --------------------------------------------------
# 7. TRANSACTION ANALYSIS
# --------------------------------------------------

st.divider()
st.subheader("Transaction Analysis")

if not filtered_df.empty:

    daily_transactions = (
        filtered_df
        .set_index("timestamp")
        .resample("D")["amount"]
        .sum()
        .reset_index()
    )

    st.write("Daily Transaction Amount")

    st.bar_chart(
        daily_transactions,
        x="timestamp",
        y="amount",
        x_label="Date",
        y_label="Transaction Amount (₹)"
    )

else:
    st.info("No transactions match the selected filters.")



# --------------------------------------------------
# 8. ACCOUNT RISK ANALYSIS
# --------------------------------------------------

st.divider()
st.subheader("Account Risk Analysis")

if not accounts.empty:
    account_filtered = accounts.copy()

    if search_account:
        account_filtered = account_filtered[
            account_filtered["account_id"].astype(str).str.contains(
                search_account, case=False, na=False
            )
        ]

    st.dataframe(
        account_filtered,
        use_container_width=True,
        hide_index=True
    )
else:
    st.warning("Account behavior summary is not available.")


# --------------------------------------------------
# 9. FRAUD ALERTS
# --------------------------------------------------

st.divider()
st.subheader("Suspicious Transaction Alerts")


if not alerts.empty and "risk_level" in alerts.columns:

    st.write("Alert Severity Summary")

    severity_summary = (
        alerts["risk_level"]
        .fillna("Unknown")
        .value_counts()
    )

    st.bar_chart(severity_summary)


if not alerts.empty:
    alert_filtered = alerts.copy()

    if search_id and "transaction_id" in alert_filtered.columns:
        alert_filtered = alert_filtered[
            alert_filtered["transaction_id"].astype(str).str.contains(
                search_id, case=False, na=False
            )
        ]

    if search_account and "account_id" in alert_filtered.columns:
        alert_filtered = alert_filtered[
            alert_filtered["account_id"].astype(str).str.contains(
                search_account, case=False, na=False
            )
        ]

    st.dataframe(
        alert_filtered,
        use_container_width=True,
        hide_index=True
    )
else:
    st.success("No fraud alerts found.")


# --------------------------------------------------
# 10. ALL TRANSACTION RECORDS
# --------------------------------------------------

st.divider()
st.subheader("All Transaction Records")

st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True
)

# --------------------------------------------------
# 11. DOWNLOAD FILTERED DATA
# --------------------------------------------------

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Transactions CSV",
    data=csv_data,
    file_name="filtered_transactions.csv",
    mime="text/csv"
)

st.caption("Transaction Monitoring System | Dashboard")
