# 📊 Sales ETL Pipeline & Analytics Dashboard

<p align="center">
  <b>An End-to-End Data Engineering Project for Sales Data Processing, Transformation, SQL Analytics, and Interactive Visualization.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit" />
  <img src="https://img.shields.io/badge/Plotly-Visualization-3F4F75?logo=plotly" />
  <img src="https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest" />
</p>

---

## 🚀 Project Overview

The **Sales ETL Pipeline** is an end-to-end data engineering project that automates the process of extracting, cleaning, transforming, and loading sales data into an SQLite database.

The project uses Python and Pandas for data processing, SQL for business analysis, and Streamlit with Plotly to build an interactive sales analytics dashboard.

It transforms raw sales data into structured, meaningful insights that help understand revenue trends, product performance, customer activity, and payment preferences.

## 🎯 Project Objectives

- Build an automated ETL workflow.
- Extract sales data from multiple CSV files.
- Clean and validate inconsistent datasets.
- Identify duplicate and invalid records.
- Store cleaned data in an SQLite database.
- Perform business analysis using SQL queries.
- Visualize sales performance through an interactive dashboard.
- Implement automated testing and execution logging.

## 🏗️ Project Architecture

```text
       RAW CSV DATA
             |
             v
     +---------------+
     |    EXTRACT    |
     | Python/Pandas |
     +---------------+
             |
             v
     +---------------+
     |   TRANSFORM   |
     | Data Cleaning |
     | Validation    |
     | Duplicate Removal
     +---------------+
             |
       +-----+------+
       |            |
       v            v
  CLEAN DATA   REJECTED DATA
       |
       v
     +---------------+
     |      LOAD     |
     | SQLite Database|
     +---------------+
             |
             v
     +---------------+
     |  SQL ANALYSIS |
     | Business KPIs |
     +---------------+
             |
             v
     +---------------+
     |   STREAMLIT   |
     |   DASHBOARD   |
     +---------------+
             |
             v
      SALES INSIGHTS
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data extraction and transformation |
| NumPy | Numerical data processing |
| SQLite | Relational database storage |
| SQL | Sales analysis and reporting |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## ✨ Key Features

### 1. Data Generation
- Generates sample customers, products, and sales datasets.
- Creates 200 customer records.
- Creates 20 product records.
- Generates 1,000 sales records.
- Includes intentionally invalid records for testing data cleaning.

### 2. Data Extraction
- Reads multiple CSV datasets.
- Uses Pandas for structured data ingestion.
- Extracts customer, product, and sales information.

### 3. Data Transformation
- Removes duplicate sales records.
- Handles missing customer identifiers.
- Validates quantity and unit price.
- Converts and validates order dates.
- Calculates total sales amount.
- Separates rejected records from processed data.

### 4. Data Loading
- Stores cleaned sales data in SQLite.
- Creates the sales database table.
- Loads transformed records into the database.

### 5. SQL Analytics

The project includes SQL queries for:

- Total revenue.
- Total number of orders.
- Average order value.
- Top 10 customers.
- Top 10 products.
- Monthly revenue analysis.
- Payment method analysis.
- Daily sales analysis.

### 6. Interactive Dashboard

The Streamlit dashboard provides:

- 💰 Total Revenue
- 📦 Total Orders
- 🧾 Average Order Value
- 👥 Unique Customers
- 📈 Monthly Revenue Trend
- 🏆 Top 10 Products
- 💳 Payment Method Distribution
- 📋 Sales Transaction Details
- 🎛️ Interactive Payment Method Filters
- 📥 Downloadable Sales Report in CSV format

### 7. Testing and Logging
- Automated pipeline validation using Pytest.
- Checks database and processed file availability.
- Validates database table and loaded records.
- Maintains execution logs with timestamps.
- Tracks successful pipeline execution and errors.

## 📂 Project Structure

```text
sales-etl-pipeline/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── raw/
│   │   ├── customers.csv
│   │   ├── products.csv
│   │   └── sales.csv
│   │
│   ├── processed/
│   │   └── cleaned_sales.csv
│   │
│   └── rejected_records/
│       └── rejected_sales.csv
│
├── database/
│   └── sales.db
│
├── logs/
│   └── pipeline.log
│
├── reports/
│
├── scripts/
│   └── generate_data.py
│
├── sql/
│   └── analysis.sql
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── run_sql.py
│
├── tests/
│   └── test_pipeline.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.x
- Git
- VS Code (recommended)

### Step 1: Clone the repository

```bash
git clone https://github.com/parul0204/sales-etl-pipeline.git
```

### Step 2: Navigate to the project directory

```bash
cd sales-etl-pipeline
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Generate sample datasets

```bash
python scripts/generate_data.py
```

### Step 7: Execute the complete ETL pipeline

```bash
python main.py
```

### Step 8: Run SQL analysis

```bash
python src/run_sql.py
```

### Step 9: Launch the interactive dashboard

```bash
streamlit run dashboard/app.py
```

Open the dashboard at:

```text
http://localhost:8501
```

## 🧪 Testing

Run the automated test suite:

```bash
python -m pytest tests/test_pipeline.py -v
```

The tests validate:

- Database file availability.
- Processed CSV availability.
- Existence of the sales table.
- Successful loading of sales records.
- Validity of processed sales data.

## 📊 Dashboard Preview

The dashboard provides an overview of sales performance through KPI cards, revenue charts, product analysis, payment distribution, and transaction details.

**Dashboard features include:**

- Business performance overview.
- Monthly revenue visualization.
- Product revenue comparison.
- Payment method distribution.
- Interactive filters.
- CSV report export.

*Add your actual dashboard screenshot here after uploading it to the repository.*

## 📈 Project Results

| Metric | Result |
|---|---:|
| Customer Records Generated | 200 |
| Product Records Generated | 20 |
| Raw Sales Records Generated | 1,000 |
| Cleaned Sales Records Loaded | 995 |
| Automated Tests | 5 Passed |
| Database | SQLite |

## 🔮 Future Enhancements

- Integrate MySQL or PostgreSQL as an alternative database.
- Introduce Apache Airflow for workflow orchestration.
- Add PySpark for large-scale data processing.
- Implement scheduled ETL execution.
- Add advanced customer segmentation and sales forecasting.
- Deploy the dashboard to a cloud hosting platform.

## 👩‍💻 Author

**Parul Yadav**

B.Tech – Computer Science and Engineering

**GitHub:** [parul0204](https://github.com/parul0204)

**Project Repository:** [Sales ETL Pipeline](https://github.com/parul0204/sales-etl-pipeline)

---

<p align="center">
  <b>Built with Python, SQL, and Data Engineering Concepts ❤️</b>
</p>

<p align="center">
  ⭐ If you find this project useful, consider giving it a star!
</p>