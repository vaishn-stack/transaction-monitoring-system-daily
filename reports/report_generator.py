
from pathlib import Path
import json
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


def export_json(data, output_file):
    """Data JSON format मध्ये export करणे."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / output_file

    if isinstance(data, pd.DataFrame):
        data.to_json(
            output_file,
            orient="records",
            indent=4,
            date_format="iso",
            force_ascii=False
        )
    else:
        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    return output_file


def generate_transaction_summary(transactions_df):
    """Transaction summary text report तयार करणे."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    total_transactions = len(transactions_df)

    total_amount = (
        pd.to_numeric(
            transactions_df["amount"],
            errors="coerce"
        ).sum()
        if "amount" in transactions_df.columns
        else 0
    )

    average_amount = (
        pd.to_numeric(
            transactions_df["amount"],
            errors="coerce"
        ).mean()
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


def generate_json_reports(
    transactions_df,
    fraud_df,
    scored_df,
    account_df
):
    """सर्व JSON reports तयार करणे."""

    amount = (
        pd.to_numeric(
            transactions_df["amount"],
            errors="coerce"
        )
        if "amount" in transactions_df.columns
        else pd.Series(dtype=float)
    )

    transaction_summary = {
        "total_transactions": int(len(transactions_df)),
        "total_transaction_amount": float(amount.sum()),
        "average_transaction_amount": (
            float(amount.mean()) if amount.notna().any() else 0.0
        ),
        "total_fraud_alerts": int(len(fraud_df)),
        "total_accounts": (
            int(account_df["account_id"].nunique())
            if "account_id" in account_df.columns
            else 0
        )
    }

    export_json(
        transaction_summary,
        "transaction_summary.json"
    )

    export_json(
        fraud_df,
        "fraud_report.json"
    )

    export_json(
        scored_df,
        "risk_summary.json"
    )

    export_json(
        account_df,
        "account_report.json"
    )



def generate_all_reports():
    """सर्व CSV, TXT आणि JSON reports तयार करणे."""

    transactions_df = load_csv(
        DATA_DIR / "cleaned_transactions.csv"
    )

    fraud_df = load_csv(
        DATA_DIR / "fraud_alerts.csv"
    )

    scored_df = load_csv(
        DATA_DIR / "scored_transactions.csv"
    )

    account_df = load_csv(
        DATA_DIR / "account_behavior_summary.csv"
    )

    # Load rejected records
    rejected_df = load_csv(
        BASE_DIR / "logs" / "rejected_records.csv"
    )

    # Existing TXT and CSV reports
    generate_transaction_summary(transactions_df)
    generate_fraud_report(fraud_df)
    generate_risk_summary(scored_df)
    generate_account_report(account_df)

    # Existing JSON reports
    generate_json_reports(
        transactions_df,
        fraud_df,
        scored_df,
        account_df
    )

    # Rejected records reports
    generate_rejected_records_report(rejected_df)

    print("All CSV, TXT and JSON reports generated successfully!")

    return True



def generate_rejected_records_report(rejected_df):

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Export rejected records to CSV
    csv_file = OUTPUT_DIR / "rejected_records_report.csv"
    rejected_df.to_csv(csv_file, index=False)

    # 2. Generate rejection reason summary
    summary_file = OUTPUT_DIR / "rejected_records_summary.txt"

    reason_counts = rejected_df["rejection_reason"].value_counts()

    with open(summary_file, "w", encoding="utf-8") as file:

        file.write("REJECTED RECORDS REPORT\n")
        file.write("=======================\n\n")

        file.write(f"Total Rejected Records: {len(rejected_df)}\n\n")

        file.write("Rejection Reasons:\n")

        for reason, count in reason_counts.items():
            file.write(f"{reason}: {count}\n")

    # 3. Export rejected records to JSON
    json_file = OUTPUT_DIR / "rejected_records_report.json"

    json_data = json.loads(
        rejected_df.to_json(orient="records")
    )

    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(json_data, file, indent=4)

    print("Rejected Records CSV, TXT and JSON reports generated successfully!")



if __name__ == "__main__":
    generate_all_reports()
