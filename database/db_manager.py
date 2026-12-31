
import sqlite3
import logging
import pandas as pd

from pathlib import Path
from config.settings import DATABASE_NAME


BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / DATABASE_NAME


def get_connection():
    try:
        connection = sqlite3.connect(DATABASE_PATH)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    except sqlite3.Error as error:
        logging.error("Database connection failed: %s", error)
        raise


def create_tables():

    connection = get_connection()

    try:
        cursor = connection.cursor()

        # Transactions
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id TEXT PRIMARY KEY,
                account_id TEXT,
                amount REAL,
                timestamp TEXT,
                transaction_type TEXT,
                status TEXT,
                location TEXT,
                risk_score INTEGER,
                risk_level TEXT,
                alert_count INTEGER
            )
        """)

        # Fraud Alerts
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS fraud_alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_id TEXT,
                account_id TEXT,
                amount REAL,
                timestamp TEXT,
                location TEXT,
                rule_name TEXT,
                risk_level TEXT,
                description TEXT,
                UNIQUE(transaction_id, rule_name)
            )
        """)

        # Account Behavior
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS account_behavior (
                account_id TEXT PRIMARY KEY,
                total_transactions INTEGER,
                total_amount REAL,
                average_amount REAL,
                failed_transactions INTEGER,
                total_alerts INTEGER,
                high_risk_transactions INTEGER,
                maximum_risk_score INTEGER,
                account_risk_level TEXT
            )
        """)

        # Customers
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id TEXT PRIMARY KEY,
                customer_name TEXT NOT NULL,
                email TEXT,
                phone TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Bank Accounts
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS bank_accounts (
                account_id TEXT PRIMARY KEY,
                customer_id TEXT,
                bank_name TEXT,
                account_type TEXT,
                account_status TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (customer_id)
                REFERENCES customers(customer_id)
            )
        """)

        # Audit Logs
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS audit_logs (
                log_id INTEGER PRIMARY KEY AUTOINCREMENT,
                action TEXT NOT NULL,
                table_name TEXT NOT NULL,
                record_id TEXT,
                details TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()
        logging.info("All six database tables created successfully.")

    except sqlite3.Error as error:
        connection.rollback()
        logging.error("Table creation failed: %s", error)
        raise

    finally:
        connection.close()


def save_transactions(df):

    if df is None or df.empty:
        return 0

    columns = [
        "transaction_id", "account_id", "amount",
        "timestamp", "transaction_type", "status",
        "location", "risk_score", "risk_level", "alert_count"
    ]

    df = df.copy()

    for column in columns:
        if column not in df.columns:
            df[column] = None

    df = df[columns]
    df = df.astype(object).where(pd.notna(df), None)

    records = list(df.itertuples(index=False, name=None))

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.executemany("""
            INSERT OR REPLACE INTO transactions (
                transaction_id, account_id, amount,
                timestamp, transaction_type, status,
                location, risk_score, risk_level, alert_count
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, records)

        connection.commit()
        return len(records)

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def save_fraud_alerts(df):

    if df is None or df.empty:
        return 0

    columns = [
        "transaction_id", "account_id", "amount",
        "timestamp", "location", "rule_name",
        "risk_level", "description"
    ]

    df = df.copy()

    for column in columns:
        if column not in df.columns:
            df[column] = None

    df = df[columns]
    df = df.astype(object).where(pd.notna(df), None)

    records = list(df.itertuples(index=False, name=None))

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.executemany("""
            INSERT OR IGNORE INTO fraud_alerts (
                transaction_id, account_id, amount,
                timestamp, location, rule_name,
                risk_level, description
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, records)

        connection.commit()
        return len(records)

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def save_account_behavior(df):

    if df is None or df.empty:
        return 0

    columns = [
        "account_id", "total_transactions", "total_amount",
        "average_amount", "failed_transactions", "total_alerts",
        "high_risk_transactions", "maximum_risk_score",
        "account_risk_level"
    ]

    df = df.copy()

    for column in columns:
        if column not in df.columns:
            df[column] = None

    df = df[columns]
    df = df.astype(object).where(pd.notna(df), None)

    records = list(df.itertuples(index=False, name=None))

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.executemany("""
            INSERT OR REPLACE INTO account_behavior (
                account_id, total_transactions, total_amount,
                average_amount, failed_transactions, total_alerts,
                high_risk_transactions, maximum_risk_score,
                account_risk_level
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, records)

        connection.commit()
        return len(records)

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def save_customers(df):

    if df is None or df.empty:
        return 0

    columns = [
        "customer_id", "customer_name", "email", "phone"
    ]

    missing = [col for col in columns if col not in df.columns]

    if missing:
        raise ValueError(f"Missing customer columns: {missing}")

    df = df[columns].copy()
    df = df.astype(object).where(pd.notna(df), None)

    records = list(df.itertuples(index=False, name=None))

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.executemany("""
            INSERT OR REPLACE INTO customers (
                customer_id, customer_name, email, phone
            )
            VALUES (?, ?, ?, ?)
        """, records)

        connection.commit()
        return len(records)

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def save_bank_accounts(df):

    if df is None or df.empty:
        return 0

    columns = [
        "account_id", "customer_id", "bank_name",
        "account_type", "account_status"
    ]

    missing = [col for col in columns if col not in df.columns]

    if missing:
        raise ValueError(f"Missing bank account columns: {missing}")

    df = df[columns].copy()
    df = df.astype(object).where(pd.notna(df), None)

    records = list(df.itertuples(index=False, name=None))

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.executemany("""
            INSERT OR REPLACE INTO bank_accounts (
                account_id, customer_id, bank_name,
                account_type, account_status
            )
            VALUES (?, ?, ?, ?, ?)
        """, records)

        connection.commit()
        return len(records)

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def save_audit_log(
    action,
    table_name,
    record_id=None,
    details=None
):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO audit_logs (
                action, table_name, record_id, details
            )
            VALUES (?, ?, ?, ?)
        """, (action, table_name, record_id, details))

        connection.commit()
        return cursor.lastrowid

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def fetch_data(table_name):

    allowed_tables = {
        "transactions",
        "fraud_alerts",
        "account_behavior",
        "customers",
        "bank_accounts",
        "audit_logs"
    }

    if table_name not in allowed_tables:
        raise ValueError("Invalid database table name.")

    connection = get_connection()

    try:
        query = f"SELECT * FROM {table_name}"

        return pd.read_sql_query(query, connection)

    finally:
        connection.close()


if __name__ == "__main__":

    logging.basicConfig(level=logging.INFO)

    create_tables()

    print("Database initialized successfully!")
    print("Database location:", DATABASE_PATH)
