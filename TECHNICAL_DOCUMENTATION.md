# Transaction Monitoring System

## 1. Introduction

The Transaction Monitoring System is a Python-based application designed to monitor banking transactions and identify suspicious or potentially fraudulent activities.

The system processes transaction data from CSV and JSON files, performs data cleaning, detects fraud patterns, calculates risk scores, stores information in an SQLite database, and generates reports through an interactive Streamlit dashboard.

## 2. Project Objectives

- Import transaction data from CSV and JSON files.
- Validate and clean transaction records.
- Identify suspicious and fraudulent transactions.
- Calculate transaction risk scores.
- Analyze account behavior and historical transactions.
- Store transaction information in an SQLite database.
- Generate CSV, JSON and text reports.
- Display transaction analysis through a Streamlit dashboard.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data processing and analysis |
| SQLite | Database management |
| Streamlit | Interactive dashboard |
| Matplotlib | Data visualization |
| Pytest | Unit testing |
| Git and GitHub | Version control |

## 4. System Architecture

The project follows a modular architecture.

1. Data Ingestion Module
2. Data Processing Module
3. Fraud Detection Module
4. Risk Scoring and Analytics Module
5. Database Module
6. Reporting Module
7. Streamlit Dashboard

## 5. Module Description

### 5.1 Data Ingestion

The ingestion module imports CSV and JSON transaction files.

Features:
- CSV file loading.
- JSON file loading.
- File validation.
- Invalid record identification.
- Rejected records logging.

### 5.2 Data Processing

The processing module cleans and prepares transaction data.

Features:
- Duplicate transaction removal.
- Missing value handling.
- Data type conversion.
- Timestamp standardization.
- Cleaned transaction export.

### 5.3 Fraud Detection

The detection module identifies suspicious transaction patterns.

Detection types include:
- High-value transactions.
- Transaction velocity.
- Repeated transaction amounts.
- Unusual transaction times.
- Increased transaction frequency.
- Location changes.
- Multiple failed transactions.
- Distant location transactions.

### 5.4 Risk Scoring and Analytics

The analytics module calculates risk scores and analyzes account behavior.

Risk levels:
- Critical
- High
- Medium
- Low

It also performs historical transaction analysis to identify unusual activity compared with previous account behavior.

### 5.5 Database Management

The project uses SQLite for storing transaction and monitoring information.

Database tables:
- Transactions
- Fraud Alerts
- Account Behavior
- Bank Accounts
- Customers
- Audit Logs

### 5.6 Reporting Module

The reporting module generates automated reports.

Supported formats:
- CSV
- JSON
- TXT

Reports include transaction summaries, fraud alerts, risk summaries, account reports and rejected records reports.

### 5.7 Streamlit Dashboard

The dashboard provides an interactive interface to monitor transaction activity.

Features:
- Dashboard overview.
- Fraud and risk analysis.
- Historical analysis.
- Rejected records report.
- Transaction analysis.
- Complete transaction details.
- Database table information.
- JSON report information.

## 6. Project Structure

```text
transaction-monitoring-system/
│
├── analytics/
├── config/
├── dashboard/
├── data/
├── database/
├── detection/
├── ingestion/
├── processing/
├── reports/
│   └── generated/
├── screenshots/
├── tests/
│
├── app.py
├── main.py
├── run_processing.py
├── run_detection.py
├── run_analytics.py
├── run_database.py
├── run_reports.py
│
├── requirements.txt
├── README.md
└── TECHNICAL_DOCUMENTATION.md
```

## 7. Installation and Execution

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

`http://localhost:8501`

## 8. Testing

The project uses Pytest for automated testing.

Command:

```bash
python -m pytest -v
```

Final test result:

**52 tests passed successfully.**

The tests cover ingestion, processing, fraud detection, analytics, database operations and report generation.

## 9. Screenshots

The following screenshots demonstrate the working application:

1. Dashboard Overview
2. Fraud Risk Analysis
3. Historical Analysis
4. Rejected Records Report
5. Transaction Analysis
6. All Transaction Details
7. Database Tables
8. JSON Reports

Screenshots are stored in the `screenshots/` directory.

## 10. Advantages

- Automated transaction monitoring.
- Identification of suspicious activities.
- Multiple fraud detection techniques.
- Automated report generation.
- Centralized database storage.
- Interactive dashboard.
- Modular and maintainable code structure.

## 11. Conclusion

The Transaction Monitoring System successfully demonstrates how Python can be used to build an intelligent transaction monitoring application.

It combines data ingestion, processing, fraud detection, risk scoring, historical analysis, database management, automated reporting and interactive visualization.

The project helps identify suspicious transaction patterns and provides useful information for monitoring financial activities.
