from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

from reports.report_generator import DATA_DIR, OUTPUT_DIR, load_csv


def generate_fraud_chart(fraud_df):
    """Detection rule नुसार fraud alerts chart."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "fraud_by_rule.png"

    plt.figure(figsize=(10, 5))

    if not fraud_df.empty and "rule_name" in fraud_df.columns:
        fraud_df["rule_name"].value_counts().plot(
            kind="bar",
            title="Fraud Alerts by Detection Rule"
        )
        plt.xlabel("Detection Rule")
        plt.ylabel("Number of Alerts")
        plt.xticks(rotation=30, ha="right")
    else:
        plt.title("Fraud Alerts by Detection Rule")
        plt.text(0.5, 0.5, "No fraud data available", ha="center")

    plt.tight_layout()
    plt.savefig(output_file)
    plt.close()

    return output_file


def generate_risk_chart(scored_df):
    """Risk level distribution chart."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "risk_distribution.png"

    plt.figure(figsize=(8, 5))

    if not scored_df.empty and "risk_level" in scored_df.columns:
        scored_df["risk_level"].value_counts().plot(
            kind="bar",
            title="Transaction Risk Distribution"
        )
        plt.xlabel("Risk Level")
        plt.ylabel("Number of Transactions")
        plt.xticks(rotation=0)
    else:
        plt.title("Transaction Risk Distribution")
        plt.text(0.5, 0.5, "No risk data available", ha="center")

    plt.tight_layout()
    plt.savefig(output_file)
    plt.close()

    return output_file


def generate_transaction_amount_chart(transactions_df):
    """Transaction amounts chart."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "transaction_amounts.png"

    plt.figure(figsize=(10, 5))

    if not transactions_df.empty and "amount" in transactions_df.columns:
        amounts = pd.to_numeric(
            transactions_df["amount"],
            errors="coerce"
        ).dropna()

        plt.plot(
            range(1, len(amounts) + 1),
            amounts,
            marker="o"
        )

        plt.title("Transaction Amount Analysis")
        plt.xlabel("Transaction Number")
        plt.ylabel("Amount")
    else:
        plt.title("Transaction Amount Analysis")
        plt.text(0.5, 0.5, "No transaction data available", ha="center")

    plt.tight_layout()
    plt.savefig(output_file)
    plt.close()

    return output_file


def generate_all_charts():
    """सर्व visualization charts तयार करणे."""
    fraud_df = load_csv(DATA_DIR / "fraud_alerts.csv")
    scored_df = load_csv(DATA_DIR / "scored_transactions.csv")
    transactions_df = load_csv(DATA_DIR / "cleaned_transactions.csv")

    generate_fraud_chart(fraud_df)
    generate_risk_chart(scored_df)
    generate_transaction_amount_chart(transactions_df)

    print("All charts generated successfully!")

    return True