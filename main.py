

import logging
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

# Configure logging
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    print("=" * 50)
    print("SALES ETL PIPELINE STARTED")
    print("=" * 50)

    logging.info("ETL Pipeline Started")

    try:
        # Step 1: Extract
        print("\nSTEP 1: EXTRACTING DATA")
        logging.info("Starting data extraction")

        customers, products, sales = extract_data()

        logging.info("Data extraction completed")

        # Step 2: Transform
        print("\nSTEP 2: TRANSFORMING DATA")
        logging.info("Starting data transformation")

        transform_data()

        logging.info("Data transformation completed")

        # Step 3: Load
        print("\nSTEP 3: LOADING DATA")
        logging.info("Starting database loading")

        load_data()

        logging.info("Data loading completed")

        print("\nETL PIPELINE COMPLETED SUCCESSFULLY!")
        logging.info("ETL Pipeline Completed Successfully")

    except Exception:
        logging.exception("ETL Pipeline Failed")
        raise


if __name__ == "__main__":
    main()
