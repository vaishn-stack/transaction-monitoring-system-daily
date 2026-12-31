import os
import logging
import pandas as pd

from analytics.risk_scorer import score_transactions

from analytics.account_analyzer import (
    analyze_account_behavior,
    analyze_historical_average
)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    transactions_file = "data/cleaned_transactions.csv"
    alerts_file = "data/fraud_alerts.csv"

    scored_output = "data/scored_transactions.csv"
    account_output = "data/account_behavior_summary.csv"
    historical_output = "data/historical_analysis.csv"

    os.makedirs("data", exist_ok=True)

    try:

        if not os.path.exists(transactions_file):
            logging.error(
                "Cleaned transactions file not found."
            )
            return

        transactions_df = pd.read_csv(
            transactions_file
        )

        if os.path.exists(alerts_file):
            alerts_df = pd.read_csv(alerts_file)
        else:
            alerts_df = pd.DataFrame(
                columns=["transaction_id", "rule_name"]
            )

        logging.info(
            "Transactions loaded: %s",
            len(transactions_df)
        )

        logging.info(
            "Fraud alerts loaded: %s",
            len(alerts_df)
        )

        # Step 1: Risk scoring
        scored_df = score_transactions(
            transactions_df,
            alerts_df
        )

        # Step 2: Historical average analysis
        historical_df = analyze_historical_average(
            scored_df
        )

        historical_df.to_csv(
            historical_output,
            index=False
        )

        # Step 3: Account behavior analysis
        account_df = analyze_account_behavior(
            historical_df
        )

        # Save output files
        historical_df.to_csv(
            scored_output,
            index=False
        )

        account_df.to_csv(
            account_output,
            index=False
        )

        # Display summary
        print("\n========== ANALYTICS SUMMARY ==========")

        print("Total Transactions:", len(scored_df))
        print("Total Accounts:", len(account_df))

        print("\nHistorical Anomalies:")

        print(
            int(historical_df["historical_anomaly"].sum())
        )

        print("\nAccount Historical Summary:")

        if not account_df.empty:
            print(
                account_df[
                    [
                        "account_id",
                        "average_amount",
                        "historical_anomalies",
                        "average_historical_amount"
                    ]
                ].to_string(index=False)
            )

        print("\nGenerated Files:")
        print(scored_output)
        print(account_output)
        print(historical_output)

        print("\nHistorical analysis completed successfully!")

    except Exception as error:

        logging.exception(
            "Analytics execution failed: %s",
            error
        )


if __name__ == "__main__":
    main()