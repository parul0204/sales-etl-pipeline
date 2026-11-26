
import os
import sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "database", "sales.db")
PROCESSED_PATH = os.path.join(
    BASE_DIR, "data", "processed", "cleaned_sales.csv"
)


def test_database_exists():
    assert os.path.exists(DB_PATH)


def test_processed_file_exists():
    assert os.path.exists(PROCESSED_PATH)


def test_database_has_sales_table():
    connection = sqlite3.connect(DB_PATH)

    cursor = connection.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    )

    tables = [row[0] for row in cursor.fetchall()]
    connection.close()

    assert "sales" in tables


def test_sales_records_are_loaded():
    connection = sqlite3.connect(DB_PATH)

    count = connection.execute(
        "SELECT COUNT(*) FROM sales"
    ).fetchone()[0]

    connection.close()

    assert count > 0


def test_sales_data_is_valid():
    df = pd.read_csv(PROCESSED_PATH)

    assert (df["quantity"] > 0).all()
    assert (df["unit_price"] > 0).all()
    assert df["order_date"].notna().all()
