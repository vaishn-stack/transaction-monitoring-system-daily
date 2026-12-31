# TECHNICAL DOCUMENTATION

## Intelligent Transaction Monitoring System

**Project ID:** PY-W1-001  
**Version:** 1.0.0  
**Technology:** Python  
**Project Type:** Financial Transaction Monitoring System

---

## 1. Introduction

The Intelligent Transaction Monitoring System is a Python-based application designed to monitor banking transactions and identify suspicious financial activities.

The system processes transaction data from CSV and JSON files, validates and cleans the data, detects potentially fraudulent transactions, calculates risk scores, stores information in an SQLite database, and generates automated reports.

An interactive Streamlit dashboard provides a visual representation of transaction activities and fraud alerts.

## 2. Project Objectives

- To automate banking transaction monitoring.
- To identify suspicious and potentially fraudulent transactions.
- To validate and clean transaction records.
- To calculate risk scores for transactions.
- To analyze account behavior and historical transaction patterns.
- To store transaction information in an SQLite database.
- To generate CSV, TXT, and JSON reports.
- To provide an interactive dashboard for monitoring transactions.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing and analysis |
| NumPy | Numerical operations |
| SQLite | Database management |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboard |
| PyTest | Automated testing |
| JSON | Data exchange and reporting |
| CSV | Transaction data storage |

## 4. System Architecture

The system follows a modular architecture.

**Processing Flow:**

1. Transaction Data Input
2. Data Ingestion
3. Data Validation
4. Data Cleaning
5. Fraud Detection
6. Risk Scoring
7. Historical Analysis
8. Database Storage
9. Report Generation
10. Streamlit Dashboard

Each module performs a specific responsibility and works with the other modules to process transaction data.

## 5. Project Modules

### 5.1 Data Ingestion Module

Files:
- ingestion/csv_loader.py
- ingestion/json_loader.py
- ingestion/file_validator.py

Functions:
- Load CSV transaction files.
- Load JSON transaction files.
- Validate mandatory columns.
- Identify missing account IDs.
- Detect duplicate transaction IDs.
- Identify invalid transaction amounts.
- Detect invalid timestamps.
- Store rejected records.

### 5.2 Data Cleaning Module

Files:
- processing/data_cleaner.py
- processing/data_validator.py

Functions:
- Remove duplicate transactions.
- Handle missing values.
- Convert amount values into numeric format.
- Standardize timestamps.
- Validate transaction records.
- Export cleaned transaction data.

### 5.3 Fraud Detection Module

Main file: detection/fraud_engine.py

Detection rules include:

- High-value transaction detection.
- Transaction velocity detection.
- Repeated amount detection.
- Unusual transaction time detection.
- Increased transaction frequency detection.
- Location change detection.
- Multiple failed transaction detection.

The location detector uses approximate city coordinates and distance calculations to identify distant transactions within a defined time window.

### 5.4 Risk Scoring Module

File: analytics/risk_scorer.py

The system calculates risk scores using configured detection rules.

Risk classification:

| Risk Level | Score |
|---|---|
| Low | Below 25 |
| Medium | 25–49 |
| High | 50–69 |
| Critical | 70 and above |

The scoring system considers factors such as high transaction value, repeated transactions, unusual transaction time, failed transactions, abnormal frequency, and location anomalies.

### 5.5 Account Behavior Analysis

File: analytics/account_analyzer.py

Functions:
- Analyze account transaction activity.
- Calculate account behavior summaries.
- Analyze historical transaction averages.
- Identify transactions exceeding historical average thresholds.

### 5.6 Database Module

Files:
- database/db_connection.py
- database/db_manager.py
- database/db_operations.py

Database: SQLite

Database tables:

1. Transactions
2. Fraud Alerts
3. Account Behavior
4. Bank Accounts
5. Customers
6. Audit Logs

The database module manages table creation and transaction-related data storage.

### 5.7 Reporting Module

Files:
- reports/report_generator.py
- reports/visualization.py

The system generates:

- Transaction Summary Report.
- Fraud Report.
- Risk Summary Report.
- Account Behavior Report.
- Rejected Records Report.
- JSON Reports.
- Transaction and fraud visualization charts.

Rejected records are exported in CSV, TXT, and JSON formats.

### 5.8 Interactive Dashboard

File: app.py

The dashboard is developed using Streamlit.

It provides visual information about transaction activity, fraud alerts, risk analysis, and account-related information.

## 6. Configuration

File: config/settings.py

The configuration module contains detection thresholds and other system settings.

Examples include:

- High-value transaction limit.
- Transaction velocity window.
- Repeated transaction limit.
- Unusual transaction hours.
- Location monitoring time window.
- Location distance threshold.
- Historical transaction average multiplier.
- Failed transaction detection threshold.

## 7. Database Design

The system uses SQLite for structured data storage.

The database includes six tables:

- Transactions
- Fraud Alerts
- Account Behavior
- Bank Accounts
- Customers
- Audit Logs

These tables support transaction storage, fraud monitoring, account analysis, and audit-related records.

## 8. Execution Instructions

### Step 1: Activate Virtual Environment

```bash
source venv/Scripts/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run Data Ingestion

```bash
python main.py
```

### Step 4: Run Data Processing

```bash
python run_processing.py
```

### Step 5: Run Fraud Detection

```bash
python run_detection.py
```

### Step 6: Run Analytics

```bash
python run_analytics.py
```

### Step 7: Run Database

```bash
python run_database.py
```

### Step 8: Generate Reports

```bash
python run_reports.py
```

### Step 9: Start Dashboard

```bash
streamlit run app.py
```

Open the dashboard at:

http://localhost:8501

## 9. Testing

The project uses PyTest for automated testing.

Test modules:

- tests/test_ingestion.py
- tests/test_processing.py
- tests/test_detection.py
- tests/test_analytics.py
- tests/test_database.py
- tests/test_reports.py

Full test command:

```bash
python -m pytest -v
```

**Verified Test Result:**

52 tests passed successfully.

## 10. Screenshots

The project screenshots are stored in the `screenshots/` directory.

They demonstrate:

- Dashboard Overview.
- Fraud Detection and Risk Analysis.
- Historical Analysis.
- Rejected Records Report.
- Transaction Analysis.
- All Transaction Details.
- Database Tables.
- JSON Reports.

## 11. Project Advantages

- Automated transaction monitoring.
- Multiple fraud detection rules.
- Historical transaction analysis.
- Structured database storage.
- Automated report generation.
- Interactive dashboard.
- Modular and maintainable Python architecture.

## 12. Conclusion

The Intelligent Transaction Monitoring System demonstrates how Python can be used to develop a modular financial transaction monitoring application.

The project integrates data ingestion, validation, cleaning, fraud detection, risk scoring, historical analysis, database management, automated reporting, and dashboard visualization.

The application successfully passed 52 automated tests, validating the implemented modules.

**Project Status:** Core implementation and automated testing completed.

**Version:** 1.0.0
