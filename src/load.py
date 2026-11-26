
import pandas as pd
import sqlite3
import os

# Project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")

DB_DIR = os.path.join(BASE_DIR, "database")

DB_PATH = os.path.join(DB_DIR, "sales.db")


def load_data():

    print("\n========== DATA LOADING STARTED ==========")

    # Create database folder
    os.makedirs(DB_DIR, exist_ok=True)

    # Read cleaned sales data
    sales = pd.read_csv(
        os.path.join(PROCESSED_DIR, "cleaned_sales.csv")
    )

    # Connect to SQLite database
    connection = sqlite3.connect(DB_PATH)

    # Load data into SQL table
    sales.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    # Verify loaded records
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM sales")

    count = cursor.fetchone()[0]

    print("Records loaded into database:", count)

    connection.close()

    print("Database created successfully!")
    print("========== DATA LOADING COMPLETED ==========")


if __name__ == "__main__":
    load_data()
