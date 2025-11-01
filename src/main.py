import argparse
from extract import extract_data
from transform import clean_data
from load import load_to_csv, load_to_sqlite

def main():
    """
    setups the etl pipeline for the boston 311 dataset
    """
    #parse command line arguments
    parser = argparse.ArgumentParser(description="Boston 311 Pipeline")
    parser.add_argument("--input", required=True, help="Path to raw CSV file")
    parser.add_argument("--output", required=True, help="Path to save cleaned CSV file")
    args=parser.parse_args()

    print("Starting the etl pipeline")

    #extact !
    df = extract_data(args.input)

    #transform
    df_clean = clean_data(df)

    #load
    load_to_csv(df_clean, args.output)
    load_to_sqlite(df_clean, "data/boston_311.db")

    print("ETL pipeline completed sucessfully")

if __name__ == "__main__":
    main()
