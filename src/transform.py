import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    print("Cleaning data ")
    #convert date columns to datetime
    df['open_dt'] = pd.to_datetime(df['open_dt'], errors='coerce')
    df['closed_dt'] = pd.to_datetime(df['closed_dt'], errors='coerce')

    #drop rows with mising OPEN_DT(since they are unusable)
    df.dropna(subset=['open_dt'], inplace=True)

    #Fill missing Neighborhoods with 'Unknown'
    if 'neighborhood' in df.columns:
        df['neighborhood'] = df['neighborhood'].fillna("Unknown")
    
    #remove duplicate cases
    if 'case_enquiry_id' in df.columns:
        df.drop_duplicates(subset='case_enquiry_id', inplace=True)
    
    #Create new columsn ResolutionTime( days)
    df['resolution_time'] = (df['closed_dt'] - df['open_dt']).dt.days

    print("data cleaned sucessfully")
    print(f"Remaining rows : {len(df):,}")
    return df