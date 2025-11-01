import pandas as pd
import sqlite3
import os

def load_to_csv(df:pd.DataFrame, output_path: str):
    #saves the cleaned data to a csv file
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"cleaned data saved to {output_path}")

def load_to_sqlite(df:pd.DataFrame, db_path: str):
    #loads the cleanedd data into SQLite database
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    df.to_sql("service_requests", conn, if_exists="replace", index=False)
    conn.close()
    print(f"data loaded into SQLITE database {db_path}")