# Enterprise-Grade Intelligent Transaction Monitoring & Financial Risk Detection System

## Project ID
PY-W1-001

## Project Overview

The Enterprise-Grade Intelligent Transaction Monitoring System is a Python-based application designed to monitor financial transactions, detect suspicious activities, calculate transaction risk scores, and generate automated reports.

The system processes transaction data from CSV and JSON files and uses multiple fraud detection techniques to identify potentially fraudulent transactions.

## Objectives

- Automate financial transaction monitoring.
- Detect suspicious and fraudulent transactions.
- Calculate risk scores for financial transactions.
- Analyze account transaction behavior.
- Store transaction information in an SQLite database.
- Generate automated reports and data visualizations.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing and analysis |
| NumPy | Numerical operations |
| SQLite | Database management |
| Matplotlib | Data visualization |
| Streamlit | Dashboard development |
| PyTest | Unit testing |
| Git & GitHub | Version control |

## Project Modules

### Day 1 – Project Setup and Configuration
- Python environment setup.
- Project folder structure.
- Configuration management.
- Dependency installation.

### Day 2 – Data Ingestion Engine
- CSV file loading.
- JSON file loading.
- Input data validation.
- Invalid record handling.

### Day 3 – Data Cleaning and Processing
- Duplicate transaction removal.
- Missing value handling.
- Data type conversion.
- Timestamp standardization.
- Cleaned transaction export.

### Day 4 – Fraud Detection Engine
- High-value transaction detection.
- Transaction velocity detection.
- Repeated amount detection.
- Unusual transaction time detection.
- Abnormal transaction frequency detection.
- Multiple location detection.

### Day 5 – Risk Scoring and Account Behavior Analysis
- Automated transaction risk scoring.
- Risk classification.
- Account behavior analysis.
- Risk summary generation.

### Day 6 – SQLite Database Integration
- SQLite database connection.
- Transaction data storage.
- Fraud alert storage.
- Account behavior storage.
- Database retrieval and verification.

### Day 7 – Reporting and Visualization Engine
- Transaction summary report.
- Fraud detection report.
- Risk summary report.
- Account behavior report.
- Fraud detection visualization.
- Risk distribution chart.
- Transaction amount chart.

## Project Structure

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
├── logs/
├── processing/
├── reports/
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
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/vaishn-stack/transaction-monitoring-system-daily.git
```

### 2. Navigate to the Project Folder

```bash
cd transaction-monitoring-system-daily
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows Git Bash:

```bash
source venv/Scripts/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

Execute the project modules in the following order:

```bash
python main.py
python run_processing.py
python run_detection.py
python run_analytics.py
python run_database.py
python run_reports.py
```

To launch the Streamlit application, if configured in `app.py`:

```bash
streamlit run app.py
```

## Running Unit Tests

Run the complete test suite:

```bash
python -m pytest -v
```

Run individual module tests:

```bash
python -m pytest tests/test_ingestion.py -v
python -m pytest tests/test_processing.py -v
python -m pytest tests/test_detection.py -v
python -m pytest tests/test_analytics.py -v
python -m pytest tests/test_database.py -v
python -m pytest tests/test_reports.py -v
```

## Expected Outputs

The system generates:

- Cleaned transaction CSV files.
- Fraud alert CSV files.
- Scored transaction records.
- Account behavior summary.
- SQLite database records.
- Automated text and CSV reports.
- Fraud and risk visualization charts.

## Testing

The project includes unit tests for data ingestion, processing, fraud detection, risk scoring, database integration, and report generation.

The reporting module's 8 unit tests have passed successfully.

## Version Control

The project is maintained using Git and GitHub with separate commits for each development milestone from Day 1 to Day 7.

**GitHub Repository:**  
https://github.com/vaishn-stack/transaction-monitoring-system-daily

## Conclusion

This project demonstrates the development of a modular financial transaction monitoring system using Python. It combines data ingestion, transaction cleaning, fraud detection, risk scoring, database integration, and automated reporting to support financial transaction analysis.

---

**Project Type:** Python Internship Project  
**Duration:** 7 Days  
**Domain:** Financial Technology / Fraud Detection
