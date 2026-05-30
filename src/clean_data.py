# clean_data.py
# Author: Raj Sudhir More
# Purpose: Clean and prepare the dataset for analysis

import pandas as pd
from load_data import load_dataset

def clean_dataset(df):
    print("=" * 50)
    print("DATA CLEANING STARTED")
    print("=" * 50)

    # Step 1: Convert date column from string to proper date format
    df['date'] = pd.to_datetime(df['date'], format='%d-%m-%Y')
    print("\n[OK] Date column converted to datetime")

    # Step 2: Extract useful time features from date
    df['month'] = df['date'].dt.month
    df['month_name'] = df['date'].dt.strftime('%B')
    df['day_of_week'] = df['date'].dt.strftime('%A')
    df['week_number'] = df['date'].dt.isocalendar().week.astype(int)
    print("[OK] Extracted month, day_of_week, week_number from date")

    # Step 3: Create delay category column
    def categorize_delay(minutes):
        if minutes == 0:
            return 'On Time'
        elif minutes <= 5:
            return 'Slight Delay'
        elif minutes <= 15:
            return 'Moderate Delay'
        else:
            return 'Severe Delay'

    df['delay_category'] = df['delay_minutes'].apply(categorize_delay)
    print("[OK] Delay category column created")

    # Step 4: Convert peak_hour to boolean
    df['is_peak'] = df['peak_hour'].map({'Yes': True, 'No': False})
    print("[OK] Peak hour converted to boolean")

    # Step 5: Remove duplicates if any
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)
    print(f"[OK] Duplicates removed: {before - after} rows dropped")

    print("\nCleaning complete!")
    print(f"Final dataset shape: {df.shape}")
    print(f"\nDelay category distribution:")
    print(df['delay_category'].value_counts())

    return df

if __name__ == "__main__":
    df = load_dataset()
    df_clean = clean_dataset(df)