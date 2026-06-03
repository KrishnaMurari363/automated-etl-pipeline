import pandas as pd
import os
from logger import logger

def extract_data():

    try:
        files = os.listdir('data')

        csv_files = [file for file in files if file.endswith('.csv')]

        if not csv_files:
            raise FileNotFoundError("No CSV files found in data folder")

        logger.info(f"{len(csv_files)} CSV file(s) detected")

        extracted_Data = {}

        for file in csv_files:

            file_path = f"data/{file}"

            logger.info(f"Processing file: {file}")

            df = pd.read_csv(file_path, encoding='latin1')
            
            df['source_file'] = file

            extracted_Data[file] = df 

            logger.info(f"{file} loaded successfully")
            
        return extracted_Data

    except Exception as e:
        logger.error(f"Error loading CSV files: {e}")
        raise