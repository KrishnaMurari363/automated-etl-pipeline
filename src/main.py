from extract import extract_data
from transform import transform_data
from load import load_data
from logger import logger
import shutil
import time

def run_pipeline():
    
    try:
        start_time = time.time()
        logger.info("ETL Pipeline Started")

        extracted_data = extract_data()
        
        for file_name, df in extracted_data.items():

            try:

                logger.info(
                    f"Starting transformation for {file_name}"
                )

                transformed_df = transform_data(df)

                logger.info(
                    f"Starting load for {file_name}"
                )

                load_data(transformed_df, file_name)

                # Move successful files to archive
                source_path = f"data/{file_name}"
                destination_path = f"archive/{file_name}"

                shutil.move(source_path, destination_path)

                logger.info(
                    f"{file_name} moved to archive folder"
                )

            except Exception as file_error:

                logger.error(
                    f"{file_name} failed: {file_error}"
                )

                # Move failed file
                failed_source = f"data/{file_name}"
                failed_destination = f"failed/{file_name}"

                shutil.move(
                    failed_source,
                    failed_destination
                )

                logger.info(
                    f"{file_name} moved to failed folder"
                )
                
        end_time = time.time()
                
        execution_time = round(end_time - start_time,2)
        logger.info(f"Pipeline execution time: {execution_time} seconds")

        logger.info("ETL Pipeline Completed")
            
    except Exception as e:
        logger.error(f"Pipeline failed: {e}")

if __name__ == "__main__":
    run_pipeline()