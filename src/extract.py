
import pandas as pd
import os

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Raw data directory
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")


def extract_data():

    print("\n========== DATA EXTRACTION STARTED ==========")

    customers = pd.read_csv(os.path.join(RAW_DIR, "customers.csv"))
    products = pd.read_csv(os.path.join(RAW_DIR, "products.csv"))
    sales = pd.read_csv(os.path.join(RAW_DIR, "sales.csv"))

    print("Customers extracted:", len(customers))
    print("Products extracted:", len(products))
    print("Sales extracted:", len(sales))

    print("========== DATA EXTRACTION COMPLETED ==========")

    return customers, products, sales


if __name__ == "__main__":
    extract_data()
