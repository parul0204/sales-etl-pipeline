
# ETL Pipeline for Sales Data Analysis

## Project Overview
This project implements an ETL (Extract, Transform, Load) pipeline
to process sales data, clean invalid records, store processed data
in an SQLite database, and analyze sales performance through an
interactive Streamlit dashboard.

## Project Architecture

CSV Files
   |
   v
Extract (Python + Pandas)
   |
   v
Transform (Data Cleaning)
   |
   +----> Rejected Records
   |
   v
Load (SQLite Database)
   |
   v
SQL Analysis
   |
   v
Streamlit Dashboard

## Technologies Used
- Python
- Pandas
- NumPy
- SQLite
- SQL
- Streamlit
- Plotly
- Pytest
- Git and GitHub

## Dataset
The project uses three CSV datasets:
- Customers: 200 records
- Products: 20 records
- Sales: 1,000 generated records

## Key Features
- Automated ETL pipeline
- CSV data extraction
- Duplicate removal
- Missing and invalid data handling
- Data validation
- Rejected records storage
- SQLite database integration
- SQL-based sales analysis
- Interactive Streamlit dashboard
- Logging and error tracking
- Automated testing using Pytest

## Project Structure

sales-etl-pipeline/
- data/
  - raw/
  - processed/
  - rejected_records/
- src/
  - extract.py
  - transform.py
  - load.py
  - run_sql.py
- sql/
  - analysis.sql
- dashboard/
  - app.py
- scripts/
  - generate_data.py
- tests/
  - test_pipeline.py
- database/
- logs/
- reports/
- main.py
- requirements.txt

## How to Run the Project

### 1. Clone the repository
git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Create virtual environment
python -m venv venv

### 3. Activate environment (Windows)
venv\Scripts\activate

### 4. Install dependencies
pip install -r requirements.txt

### 5. Generate sample data
python scripts/generate_data.py

### 6. Run ETL pipeline
python main.py

### 7. Run SQL analysis
python src/run_sql.py

### 8. Launch dashboard
streamlit run dashboard/app.py

## Testing
Run the following command:

python -m pytest tests/test_pipeline.py -v

## Logging
Pipeline execution details are stored in:

logs/pipeline.log

## Author
Parul Yadav
