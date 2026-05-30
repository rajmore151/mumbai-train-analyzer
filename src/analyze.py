# analyze.py
# Author: Raj Sudhir More
# Purpose: Generate key insights from the cleaned dataset

import pandas as pd
from load_data import load_dataset
from clean_data import clean_dataset

def run_analysis(df):
    print("=" * 50)
    print("MUMBAI TRAIN DELAY - KEY INSIGHTS")
    print("=" * 50)

    # Insight 1: Average delay by railway line
    print("\n--- 1. Average Delay by Railway Line (minutes) ---")
    line_delay = df.groupby('line')['delay_minutes'].mean().round(2).sort_values(ascending=False)
    print(line_delay)

    # Insight 2: Average delay by weather
    print("\n--- 2. Average Delay by Weather Condition ---")
    weather_delay = df.groupby('weather')['delay_minutes'].mean().round(2)
    print(weather_delay)

    # Insight 3: Peak vs non-peak delay comparison
    print("\n--- 3. Peak Hour vs Non-Peak Hour Average Delay ---")
    peak_delay = df.groupby('peak_hour')['delay_minutes'].mean().round(2)
    print(peak_delay)

    # Insight 4: Worst delayed trains
    print("\n--- 4. Top 5 Most Delayed Trains (average) ---")
    train_delay = df.groupby('train_name')['delay_minutes'].mean().round(2).sort_values(ascending=False).head(5)
    print(train_delay)

    # Insight 5: Weekday vs Weekend
    print("\n--- 5. Weekday vs Weekend Average Delay ---")
    daytype_delay = df.groupby('day_type')['delay_minutes'].mean().round(2)
    print(daytype_delay)

    # Insight 6: Worst day of the week
    print("\n--- 6. Average Delay by Day of Week ---")
    dow_delay = df.groupby('day_of_week')['delay_minutes'].mean().round(2).sort_values(ascending=False)
    print(dow_delay)

    # Insight 7: On-time performance by line
    print("\n--- 7. On-Time Performance by Line (%) ---")
    ontime = df.groupby('line').apply(
        lambda x: round((x['delay_minutes'] == 0).sum() / len(x) * 100, 1)
    )
    print(ontime)

    return df

if __name__ == "__main__":
    df = load_dataset()
    df = clean_dataset(df)
    print()
    run_analysis(df)