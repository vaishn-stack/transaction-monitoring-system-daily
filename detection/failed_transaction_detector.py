import pandas as pd

from detection.common import create_alert
from config.settings import (
    FAILED_TRANSACTION_WINDOW_MINUTES,
    FAILED_TRANSACTION_LIMIT
)


def detect_multiple_failed_transactions(df):

    alerts = []

    if df is None or df.empty:
        return alerts

    # Failed transactions only
    failed_df = df[
        df["status"]
        .astype(str)
        .str.strip()
        .str.lower()
        .isin(["failed", "failure", "rejected"])
    ].copy()

    if failed_df.empty:
        return alerts

    failed_df["timestamp"] = pd.to_datetime(
        failed_df["timestamp"],
        errors="coerce"
    )

    failed_df = failed_df.dropna(
        subset=["account_id", "timestamp"]
    )

    # Check each account separately
    for account_id, group in failed_df.groupby("account_id"):

        group = group.sort_values("timestamp").reset_index(drop=True)

        for index, row in group.iterrows():

            start_time = (
                row["timestamp"]
                - pd.Timedelta(
                    minutes=FAILED_TRANSACTION_WINDOW_MINUTES
                )
            )

            matching = group[
                (group["timestamp"] >= start_time)
                & (group["timestamp"] <= row["timestamp"])
            ]

            if len(matching) >= FAILED_TRANSACTION_LIMIT:

                alert = create_alert(
                    row,
                    "MULTIPLE_FAILED_TRANSACTIONS",
                    "HIGH",
                    f"{len(matching)} failed transactions detected "
                    f"for account {account_id} within "
                    f"{FAILED_TRANSACTION_WINDOW_MINUTES} minutes"
                )

                alerts.append(alert)

    return alerts