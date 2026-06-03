from sqlalchemy import create_engine
from dotenv import load_dotenv
from urllib.parse import quote_plus
import os
from logger import logger

load_dotenv()

def load_data(df,file_name):

    try:
        host = os.getenv("DB_HOST")
        user = os.getenv("DB_USER")
        password = quote_plus(os.getenv("DB_PASSWORD"))
        database = os.getenv("DB_NAME")

        engine = create_engine(
            f"mysql+pymysql://{user}:{password}@{host}/{database}"
        )
        
        # CREATE DYNAMIC TABLE NAME
        table_name = (
            file_name
            .replace('.csv','')
            .replace(' ','_')
            .lower()
            )
        logger.info(
            f"Loading data into table: {table_name}")
            
        #load data

        df.to_sql(
            name=table_name,
            con=engine,
            if_exists='replace',
            index=False
        )

        logger.info(
            f"Data loaded into table: {table_name}"
        )

    except Exception as e:
        logger.error(f"Loading error: {e}")
        raise