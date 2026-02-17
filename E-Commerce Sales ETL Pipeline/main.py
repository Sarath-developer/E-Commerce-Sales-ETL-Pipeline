import logging
from extract import extract_data
from validate import validate_data
from transform import transform_data
from load import load_data

logging.basicConfig(
    filename='logs/etl.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_pipeline():

    try:
        logging.info("ETL Process Started")

        df = extract_data("data/sales.csv")
        df = validate_data(df)
        df = transform_data(df)
        load_data(df)

        logging.info("ETL Process Completed Successfully")

    except Exception as e:
        logging.error("Error Occurred: %s", str(e))

if __name__ == "__main__":
    run_pipeline()
