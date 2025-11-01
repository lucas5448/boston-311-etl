import pandas as pd
import os

def extract_data(file_path: str) -> pd.DataFrame:
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found : {file_path}")
    print(f"Extracting data from {file_path}")
    df = pd.read_csv(file_path, encoding='ISO-8859-1')
    return df