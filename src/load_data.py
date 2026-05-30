# load_data.py
# Author: Raj Sudhir More
# Purpose: Load and inspect the Mumbai train delay dataset

import pandas as pd
import os

def load_dataset():
    # Build the path to our data file
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, 'data', 'train_data.csv')
    
    # Load the CSV file
    df = pd.read_csv(data_path)
    
    return df

def inspect_dataset(df):
    print("=" * 50)
    print("MUMBAI TRAIN DELAY DATASET - BASIC INFO")
    print("=" * 50)
    
    print(f"\nTotal records loaded: {len(df)}")
    print(f"Total columns: {len(df.columns)}")
    
    print("\nColumn names:")
    for col in df.columns:
        print(f"  - {col}")
    
    print("\nFirst 5 rows:")
    print(df.head())
    
    print("\nData types:")
    print(df.dtypes)
    
    print("\nAny missing values?")
    print(df.isnull().sum())

if __name__ == "__main__":
    df = load_dataset()
    inspect_dataset(df)