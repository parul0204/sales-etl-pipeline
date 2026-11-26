
import pandas as pd
import numpy as np
import os

# Reproducible random data
np.random.seed(42)

# Project data directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

os.makedirs(RAW_DIR, exist_ok=True)

# ---------------------------------
# 1. GENERATE CUSTOMER DATA
# ---------------------------------

customers = pd.DataFrame({
    "customer_id": range(1, 201),
    "customer_name": [
        f"Customer_{i}" for i in range(1, 201)
    ],
    "email": [
        f"customer{i}@gmail.com" for i in range(1, 201)
    ],
    "city": np.random.choice(
        ["Delhi", "Mumbai", "Bangalore", "Pune", "Hyderabad"],
        200
    ),
    "state": np.random.choice(
        ["Delhi", "Maharashtra", "Karnataka", "Telangana"],
        200
    ),
    "registration_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2024-01-01", "2025-12-31"),
            200
        )
    )
})

customers.to_csv(
    os.path.join(RAW_DIR, "customers.csv"),
    index=False
)

# ---------------------------------
# 2. GENERATE PRODUCT DATA
# ---------------------------------

products = pd.DataFrame({
    "product_id": range(101, 121),
    "product_name": [
        f"Product_{i}" for i in range(1, 21)
    ],
    "category": np.random.choice(
        ["Electronics", "Clothing", "Furniture", "Grocery"],
        20
    ),
    "unit_cost": np.random.randint(100, 2000, 20),
    "selling_price": np.random.randint(500, 3000, 20)
})

products.to_csv(
    os.path.join(RAW_DIR, "products.csv"),
    index=False
)

# ---------------------------------
# 3. GENERATE SALES DATA
# ---------------------------------

sales = pd.DataFrame({
    "order_id": range(1001, 2001),
    "order_date": np.random.choice(
        pd.date_range("2025-01-01", "2025-12-31"),
        1000
    ),
    "customer_id": np.random.randint(1, 201, 1000),
    "product_id": np.random.randint(101, 121, 1000),
    "quantity": np.random.randint(1, 10, 1000),
    "unit_price": np.random.randint(500, 3000, 1000),
    "discount": np.random.choice(
        [0, 0.05, 0.10, 0.15, 0.20],
        1000
    ),
    "region": np.random.choice(
        ["North", "South", "East", "West"],
        1000
    ),
    "payment_method": np.random.choice(
        ["UPI", "Credit Card", "Debit Card", "Cash"],
        1000
    )
})

# ---------------------------------
# 4. INTRODUCE DIRTY DATA
# ---------------------------------

# Missing values
sales.loc[5, "customer_id"] = np.nan

# Duplicate record
sales.loc[10] = sales.loc[9]

# Invalid quantity
sales.loc[15, "quantity"] = -5 

# Invalid unit price
sales.loc[20, "unit_price"] = -100

# Convert dates to string first
sales["order_date"] = sales["order_date"].astype(str)

# Introduce invalid date
sales.loc[25, "order_date"] = "invalid-date"

# Save sales data
sales.to_csv(
    os.path.join(RAW_DIR, "sales.csv"),
    index=False
)

# ---------------------------------
# 5. DISPLAY SUMMARY
# ---------------------------------

print("\nDATA GENERATION COMPLETED!")
print("-" * 40)

print("Customers:", len(customers))
print("Products:", len(products))
print("Sales:", len(sales))

print("\nFiles saved in:", RAW_DIR)

print("\nGenerated files:")
print("1. customers.csv")
print("2. products.csv")
print("3. sales.csv")
