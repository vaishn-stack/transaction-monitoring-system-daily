from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "reports" / "generated"


def load_csv(file_path):
    """CSV file load करणे."""
    file_path = Path(file_path)

    if not file_path.exists():
        return pd.DataFrame()

    return pd.read_csv(file_path)


def generate_transaction_summary(transactions_df):
    """Transaction summary text report तयार करणे."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    total_transactions = len(transactions_df)

    total_amount = (
        pd.to_numeric(transactions_df["amount"], errors="coerce").sum()
        if "amount" in transactions_df.columns
        else 0
    )

    average_amount = (
        pd.to_numeric(transactions_df["amount"], errors="coerce").mean()
        if "amount" in transactions_df.columns and total_transactions > 0
        else 0
    )

    summary = (
        "TRANSACTION SUMMARY REPORT\n"
        "==========================\n"
        f"Total Transactions: {total_transactions}\n"
        f"Total Transaction Amount: {total_amount:.2f}\n"
        f"Average Transaction Amount: {average_amount:.2f}\n"
    )

    output_file = OUTPUT_DIR / "transaction_summary.txt"
    output_file.write_text(summary, encoding="utf-8")

    return output_file


def generate_fraud_report(fraud_df):
    """Fraud alerts CSV report तयार करणे."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "fraud_report.csv"
    fraud_df.to_csv(output_file, index=False)

    return output_file


def generate_risk_summary(scored_df):
    """Risk level नुसार summary तयार करणे."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if scored_df.empty or "risk_level" not in scored_df.columns:
        risk_summary = pd.DataFrame(
            columns=["risk_level", "transaction_count"]
        )
    else:
        risk_summary = (
            scored_df.groupby("risk_level")
            .size()
            .reset_index(name="transaction_count")
        )

    output_file = OUTPUT_DIR / "risk_summary.csv"
    risk_summary.to_csv(output_file, index=False)

    return output_file


def generate_account_report(account_df):
    """Account behavior report तयार करणे."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "account_report.csv"
    account_df.to_csv(output_file, index=False)

    return output_file


def generate_all_reports():
    """सर्व reports तयार करणे."""
    transactions_df = load_csv(DATA_DIR / "cleaned_transactions.csv")
    fraud_df = load_csv(DATA_DIR / "fraud_alerts.csv")
    scored_df = load_csv(DATA_DIR / "scored_transactions.csv")
    account_df = load_csv(DATA_DIR / "account_behavior_summary.csv")

    generate_transaction_summary(transactions_df)
    generate_fraud_report(fraud_df)
    generate_risk_summary(scored_df)
    generate_account_report(account_df)

    print("All reports generated successfully!")

    return True