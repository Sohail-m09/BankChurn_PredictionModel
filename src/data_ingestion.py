from config import Config
import pandas as pd 

def data_ingestion():
    try:

        df = pd.read_csv(Config.filepath)
    
    except Exception as e:
        print(f"Error occurred while reading the file: {e}")
        raise e
    
    return df
