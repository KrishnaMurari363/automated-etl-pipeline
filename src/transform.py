from logger import logger
import pandas as pd


def transform_data(df):

    try:
        logger.info(f"Initial row count: {len(df)}")
        
        # Remove duplicates
        duplicate_count = df.duplicated().sum()
        logger.info(f"Duplicate rows found: {duplicate_count}")
        df.drop_duplicates(inplace=True)
        logger.info(f"Row count after duplicate removal: {len(df)}")


        # Handle missing values
        null_count = df.isnull().sum().sum()
        logger.info(f"Total null values found: {null_count}")
        df.dropna(inplace=True)
        logger.info(f"Row count after null removal: {len(df)}")

        # Standardize column names
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(' ', '_')
            )
        logger.info("Column names standardized")
        
        # DATE CONVERSION
        df['order_date'] = pd.to_datetime(df['order_date'])
        df['ship_date'] = pd.to_datetime(df['ship_date'])
        logger.info("Date columns converted successfully")
        
        # TEXT CLEANING
        text_columns = ['customer_name','city','state']
        for col in text_columns:
            df[col] = df[col].str.strip()
        logger.info("Text columns cleaned")
        
        # DATA VALIDATION
        required_columns = [
            'order_id',
            'order_date',
            'sales'
            ]
        missing_columns = [
            col for col in required_columns if col not in df.columns
            ]
        if missing_columns:
            raise ValueError(
                f"Missing required columns: {missing_columns}"
            )
        
        logger.info("Data validation passed")

        logger.info("Data transformed successfully")

        return df

    except Exception as e:
        logger.error(f"Transformation error: {e}")
        raise