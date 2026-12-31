
import logging
import pandas as pd

from pathlib import Path

from database.db_manager import (
    create_tables,
    save_transactions,
    save_fraud_alerts,
    save_account_behavior,
    save_bank_accounts,
    save_audit_log,
    fetch_data
)


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    try:

        # Step 1: Create all database tables
        create_tables()

        print("\nDatabase tables initialized.")

        # Step 2: Load CSV files
        transactions_file = DATA_DIR / "scored_transactions.csv"
        alerts_file = DATA_DIR / "fraud_alerts.csv"
        accounts_file = DATA_DIR / "account_behavior_summary.csv"

        if not transactions_file.exists():
            raise FileNotFoundError(
                "scored_transactions.csv not found. "
                "Run analytics first."
            )

        transactions_df = pd.read_csv(transactions_file)

        alerts_df = (
            pd.read_csv(alerts_file)
            if alerts_file.exists()
            else pd.DataFrame()
        )

        accounts_df = (
            pd.read_csv(accounts_file)
            if accounts_file.exists()
            else pd.DataFrame()
        )

        # Step 3: Save existing records
        transaction_count = save_transactions(transactions_df)
        alert_count = save_fraud_alerts(alerts_df)
        account_count = save_account_behavior(accounts_df)

        # Step 4: Create bank account records from unique account IDs
        bank_accounts_df = (
            transactions_df[["account_id"]]
            .dropna()
            .drop_duplicates()
            .copy()
        )

        bank_accounts_df["customer_id"] = None
        bank_accounts_df["bank_name"] = None
        bank_accounts_df["account_type"] = None
        bank_accounts_df["account_status"] = None

        bank_account_count = save_bank_accounts(bank_accounts_df)

        # Step 5: Save audit logs
        save_audit_log(
            "INSERT_OR_REPLACE",
            "transactions",
            details=f"{transaction_count} transaction records processed"
        )

        save_audit_log(
            "INSERT_OR_IGNORE",
            "fraud_alerts",
            details=f"{alert_count} fraud alert records processed"
        )

        save_audit_log(
            "INSERT_OR_REPLACE",
            "account_behavior",
            details=f"{account_count} account records processed"
        )

        save_audit_log(
            "INSERT_OR_REPLACE",
            "bank_accounts",
            details=f"{bank_account_count} bank account records processed"
        )

        # Step 6: Fetch database records
        saved_transactions = fetch_data("transactions")
        saved_alerts = fetch_data("fraud_alerts")
        saved_accounts = fetch_data("account_behavior")
        saved_bank_accounts = fetch_data("bank_accounts")
        saved_customers = fetch_data("customers")
        saved_audit_logs = fetch_data("audit_logs")

        # Step 7: Display summary
        print("\n========== DATABASE SUMMARY ==========")

        print("Transactions processed:", transaction_count)
        print("Fraud alerts processed:", alert_count)
        print("Account records processed:", account_count)
        print("Bank accounts processed:", bank_account_count)

        print("\nDatabase Record Counts:")

        print("Transactions:", len(saved_transactions))
        print("Fraud Alerts:", len(saved_alerts))
        print("Account Behavior:", len(saved_accounts))
        print("Bank Accounts:", len(saved_bank_accounts))
        print("Customers:", len(saved_customers))
        print("Audit Logs:", len(saved_audit_logs))

        print("\nDatabase integration completed successfully!")
        print("======================================")

    except Exception as error:

        logging.exception(
            "Database execution failed: %s",
            error
        )


if __name__ == "__main__":
    main()
