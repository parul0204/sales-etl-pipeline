
import pandas as pd
import os

# Project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")
REJECTED_DIR = os.path.join(BASE_DIR, "data", "rejected_records")


def transform_data():

    print("\n========== DATA TRANSFORMATION STARTED ==========")

    # Read raw sales data
    sales = pd.read_csv(os.path.join(RAW_DIR, "sales.csv"))

    print("Original records:", len(sales))

    # 1. Remove duplicate records
    sales = sales.drop_duplicates()
    print("After removing duplicates:", len(sales))

    # 2. Handle missing customer IDs
    sales = sales.dropna(subset=["customer_id"])
    print("After removing missing customer IDs:", len(sales))

    # 3. Convert numeric columns
    sales["quantity"] = pd.to_numeric(
        sales["quantity"], errors="coerce"
    )

    sales["unit_price"] = pd.to_numeric(
        sales["unit_price"], errors="coerce"
    )

    # 4. Convert order date
    sales["order_date"] = pd.to_datetime(
        sales["order_date"], errors="coerce"
    )

    # 5. Identify invalid records
    invalid_records = sales[
        (sales["quantity"] <= 0) |
        (sales["unit_price"] <= 0) |
        (sales["order_date"].isna())
    ].copy()

    # Save rejected records
    os.makedirs(REJECTED_DIR, exist_ok=True)

    invalid_records.to_csv(
        os.path.join(REJECTED_DIR, "rejected_sales.csv"),
        index=False
    )

    # 6. Keep only valid records
    sales = sales[
        (sales["quantity"] > 0) &
        (sales["unit_price"] > 0) &
        (sales["order_date"].notna())
    ].copy()

    # 7. Calculate total sales
    sales["total_amount"] = (
        sales["quantity"] * sales["unit_price"]
    )

    # Save cleaned data
    os.makedirs(PROCESSED_DIR, exist_ok=True)

    sales.to_csv(
        os.path.join(PROCESSED_DIR, "cleaned_sales.csv"),
        index=False
    )

    print("\nValid records:", len(sales))
    print("Rejected records:", len(invalid_records))
    print("Cleaned data saved successfully!")

    print("========== DATA TRANSFORMATION COMPLETED ==========")

    return sales


if __name__ == "__main__":
    transform_data()
