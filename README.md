# Mumbai Local Train Delay Analyzer

A data analysis project that examines delay patterns across Mumbai's Central, Western, and Harbour railway lines using Python.

## Why I Built This

I live in Navi Mumbai and use local trains daily. I wanted to understand which lines, trains, and time periods have the worst delays — and whether weather actually makes things worse. This project answers those questions with data.

## What I Found

- **Central line** has the highest average delay at 11.96 minutes
- **Rain causes 3.7x more delays** than clear weather (31 min vs 8.3 min average)
- **Friday is the worst day** with 18.83 minutes average delay
- **Kalyan Fast** is the most delayed train at 20.9 minutes average
- Only **21.9% of trains run on time**
- Peak hours cause **2x more delays** than non-peak hours

## Project Structure

mumbai-train-analyzer/
│
├── data/
│   └── train_data.csv        # Dataset with 105 train records
│
├── src/
│   ├── main.py               # Run the full pipeline
│   ├── load_data.py          # Load and inspect data
│   ├── clean_data.py         # Clean and feature engineering
│   ├── analyze.py            # Key insights and statistics
│   ├── visualize.py          # Generate charts
│   └── report.py             # Generate text report
│
├── outputs/
│   ├── chart1_delay_by_line.png
│   ├── chart2_weather_impact.png
│   ├── chart3_delay_by_day.png
│   ├── chart4_delay_categories.png
│   ├── chart5_peak_vs_nonpeak.png
│   ├── chart6_worst_trains.png
│   └── delay_report.txt
│
└── README.md

## Tech Stack

- Python 3.x
- Pandas — data loading and analysis
- Matplotlib — chart generation
- Seaborn — chart styling

## How to Run

**Step 1 — Clone the repository**

git clone https://github.com/rajmore151/mumbai-train-analyzer.git
cd mumbai-train-analyzer

**Step 2 — Install dependencies**

pip install pandas matplotlib seaborn

**Step 3 — Run the full pipeline**

python src/main.py

All charts and the report will be saved in the `outputs/` folder.

## Charts Generated

| Chart | What it shows |
|-------|--------------|
| Delay by Railway Line | Which line is most delayed |
| Weather Impact | Clear vs rain day delays |
| Delay by Day of Week | Worst and best days to travel |
| Delay Categories | On time vs delayed breakdown |
| Peak vs Non-Peak | Rush hour impact |
| Worst Trains | Most delayed trains ranked |

## Key Skills Demonstrated

- Data loading and inspection with Pandas
- Data cleaning and feature engineering
- Exploratory Data Analysis (EDA)
- Data visualization with Matplotlib and Seaborn
- Modular Python project structure

## Author

**Raj Sudhir More**
- LinkedIn: [linkedin.com/in/rajmore151](https://linkedin.com/in/rajmore151)
- GitHub: [github.com/rajmore151](https://github.com/rajmore151)
- Email: rajmore0102@gmail.com