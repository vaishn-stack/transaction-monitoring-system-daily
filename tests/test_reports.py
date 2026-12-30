import pandas as pd

from reports import report_generator as rg
from reports import visualization as vz


def test_transaction_summary(tmp_path, monkeypatch):
    monkeypatch.setattr(rg, "OUTPUT_DIR", tmp_path)

    df = pd.DataFrame({
        "transaction_id": ["T001", "T002"],
        "amount": [1000, 2000]
    })

    output = rg.generate_transaction_summary(df)

    assert output.exists()
    assert "Total Transactions: 2" in output.read_text()


def test_fraud_report(tmp_path, monkeypatch):
    monkeypatch.setattr(rg, "OUTPUT_DIR", tmp_path)

    df = pd.DataFrame({
        "transaction_id": ["T001"],
        "rule_name": ["HIGH_VALUE_TRANSACTION"]
    })

    output = rg.generate_fraud_report(df)

    assert output.exists()
    assert len(pd.read_csv(output)) == 1


def test_risk_summary(tmp_path, monkeypatch):
    monkeypatch.setattr(rg, "OUTPUT_DIR", tmp_path)

    df = pd.DataFrame({
        "risk_level": ["Low Risk", "High Risk", "Low Risk"]
    })

    output = rg.generate_risk_summary(df)
    result = pd.read_csv(output)

    assert output.exists()
    assert result["transaction_count"].sum() == 3


def test_account_report(tmp_path, monkeypatch):
    monkeypatch.setattr(rg, "OUTPUT_DIR", tmp_path)

    df = pd.DataFrame({
        "account_id": ["A101", "A102"],
        "total_transactions": [5, 10]
    })

    output = rg.generate_account_report(df)

    assert output.exists()
    assert len(pd.read_csv(output)) == 2


def test_empty_transaction_summary(tmp_path, monkeypatch):
    monkeypatch.setattr(rg, "OUTPUT_DIR", tmp_path)

    df = pd.DataFrame()

    output = rg.generate_transaction_summary(df)

    assert output.exists()
    assert "Total Transactions: 0" in output.read_text()


def test_fraud_chart(tmp_path, monkeypatch):
    monkeypatch.setattr(vz, "OUTPUT_DIR", tmp_path)

    df = pd.DataFrame({
        "rule_name": [
            "HIGH_VALUE_TRANSACTION",
            "UNUSUAL_TRANSACTION_TIME"
        ]
    })

    output = vz.generate_fraud_chart(df)

    assert output.exists()


def test_risk_chart(tmp_path, monkeypatch):
    monkeypatch.setattr(vz, "OUTPUT_DIR", tmp_path)

    df = pd.DataFrame({
        "risk_level": ["Low Risk", "High Risk", "Medium Risk"]
    })

    output = vz.generate_risk_chart(df)

    assert output.exists()


def test_transaction_amount_chart(tmp_path, monkeypatch):
    monkeypatch.setattr(vz, "OUTPUT_DIR", tmp_path)

    df = pd.DataFrame({
        "amount": [1000, 2500, 5000, 7500]
    })

    output = vz.generate_transaction_amount_chart(df)

    assert output.exists()