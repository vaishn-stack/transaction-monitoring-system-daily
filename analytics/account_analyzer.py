import pandas as pd

from analytics.risk_scorer import classify_risk
from config.settings import (
    HISTORICAL_MIN_TRANSACTIONS,
    HISTORICAL_AMOUNT_MULTIPLIER
)


def analyze_historical_average(transactions_df):

    if transactions_df is None or transactions_df.empty:
        return pd.DataFrame()

    df = transactions_df.copy()

    required_columns = [
        "transaction_id",
        "account_id",
        "amount",
        "timestamp"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    df["historical_average"] = float("nan")
    df["historical_transaction_count"] = 0
    df["amount_ratio"] = float("nan")
    df["historical_anomaly"] = False

    # Analyze each account separately
    for account_id, group in df.groupby("account_id"):

        group = group.sort_values(
            ["timestamp", "transaction_id"]
        )

        previous_amounts = []

        for index, row in group.iterrows():

            current_amount = row["amount"]

            # Calculate baseline using previous transactions only
            if len(previous_amounts) >= HISTORICAL_MIN_TRANSACTIONS:

                historical_average = sum(
                    previous_amounts
                ) / len(previous_amounts)

                df.loc[index, "historical_average"] = (
                    round(historical_average, 2)
                )

                df.loc[
                    index, "historical_transaction_count"
                ] = len(previous_amounts)

                if historical_average > 0:

                    ratio = (
                        current_amount / historical_average
                    )

                    df.loc[index, "amount_ratio"] = round(
                        ratio, 2
                    )

                    if (
                        current_amount >
                        historical_average *
                        HISTORICAL_AMOUNT_MULTIPLIER
                    ):

                        df.loc[
                            index, "historical_anomaly"
                        ] = True

            # Add current amount only after checking it
            if pd.notna(current_amount):
                previous_amounts.append(current_amount)

    return df


def analyze_account_behavior(scored_df):

    if scored_df is None or scored_df.empty:
        return pd.DataFrame()

    df = scored_df.copy()

    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )

    df["risk_score"] = pd.to_numeric(
        df["risk_score"],
        errors="coerce"
    ).fillna(0)

    df["alert_count"] = pd.to_numeric(
        df["alert_count"],
        errors="coerce"
    ).fillna(0)

    df["status"] = (
        df["status"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.lower()
    )

    # Add default historical columns if unavailable
    if "historical_anomaly" not in df.columns:
        df["historical_anomaly"] = False

    if "historical_average" not in df.columns:
        df["historical_average"] = float("nan")

    df["historical_anomaly"] = (
        df["historical_anomaly"]
        .fillna(False)
        .astype(bool)
    )

    account_summary = df.groupby("account_id").agg(
        total_transactions=("transaction_id", "count"),
        total_amount=("amount", "sum"),
        average_amount=("amount", "mean"),

        failed_transactions=(
            "status",
            lambda values: (values == "failed").sum()
        ),

        total_alerts=("alert_count", "sum"),

        high_risk_transactions=(
            "risk_score",
            lambda values: (values >= 50).sum()
        ),

        maximum_risk_score=("risk_score", "max"),

        historical_anomalies=(
            "historical_anomaly",
            "sum"
        ),

        average_historical_amount=(
            "historical_average",
            "mean"
        )

    ).reset_index()

    account_summary["account_risk_level"] = (
        account_summary["maximum_risk_score"]
        .apply(classify_risk)
    )

    account_summary["total_amount"] = (
        account_summary["total_amount"].round(2)
    )

    account_summary["average_amount"] = (
        account_summary["average_amount"].round(2)
    )

    account_summary["average_historical_amount"] = (
        account_summary["average_historical_amount"].round(2)
    )

    account_summary = account_summary.sort_values(
        by="maximum_risk_score",
        ascending=False
    ).reset_index(drop=True)

    return account_summary