# main.py
# Author: Raj Sudhir More
# Purpose: Run the complete Mumbai Train Delay Analysis pipeline

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from load_data import load_dataset
from clean_data import clean_dataset
from analyze import run_analysis
from visualize import run_all_charts
from report import generate_report

def main():
    print("\n" + "=" * 60)
    print("  MUMBAI LOCAL TRAIN DELAY ANALYZER")
    print("  Author: Raj Sudhir More")
    print("  github.com/rajmore151")
    print("=" * 60)

    print("\n[STEP 1] Loading dataset...")
    df = load_dataset()
    print(f"  Loaded {len(df)} records successfully")

    print("\n[STEP 2] Cleaning data...")
    df = clean_dataset(df)

    print("\n[STEP 3] Running analysis...")
    run_analysis(df)

    print("\n[STEP 4] Generating charts...")
    run_all_charts(df)

    print("\n[STEP 5] Creating report...")
    generate_report(df)

    print("\n" + "=" * 60)
    print("  PIPELINE COMPLETE")
    print("  Charts and report saved in: outputs/")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    main()