# report.py
# Author: Raj Sudhir More
# Purpose: Generate a text summary report of all findings

import os
from load_data import load_dataset
from clean_data import clean_dataset

def generate_report(df):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(base_dir, 'outputs')
    os.makedirs(output_dir, exist_ok=True)
    report_path = os.path.join(output_dir, 'delay_report.txt')

    lines = []
    lines.append("=" * 60)
    lines.append("MUMBAI LOCAL TRAIN DELAY ANALYSIS REPORT")
    lines.append("Author: Raj Sudhir More")
    lines.append("Dataset: January 2025 | 105 Train Records")
    lines.append("Lines Covered: Central, Western, Harbour")
    lines.append("=" * 60)

    lines.append("\n[1] OVERALL DELAY STATISTICS")
    lines.append(f"  Total train records analysed : {len(df)}")
    lines.append(f"  Average delay (all trains)   : {df['delay_minutes'].mean():.2f} minutes")
    lines.append(f"  Maximum delay recorded       : {df['delay_minutes'].max()} minutes")
    lines.append(f"  On-time trains               : {(df['delay_minutes'] == 0).sum()} ({(df['delay_minutes'] == 0).mean()*100:.1f}%)")

    lines.append("\n[2] DELAY BY RAILWAY LINE")
    line_delay = df.groupby('line')['delay_minutes'].mean().round(2).sort_values(ascending=False)
    for line, val in line_delay.items():
        lines.append(f"  {line:<12} : {val} minutes avg delay")

    lines.append("\n[3] WEATHER IMPACT")
    weather = df.groupby('weather')['delay_minutes'].mean().round(2)
    for w, v in weather.items():
        lines.append(f"  {w:<10} : {v} minutes avg delay")
    rain = weather.get('Rain', 0)
    clear = weather.get('Clear', 0)
    if clear > 0:
        lines.append(f"  Rain causes {rain/clear:.1f}x more delay than clear weather")

    lines.append("\n[4] PEAK VS NON-PEAK HOURS")
    peak = df.groupby('peak_hour')['delay_minutes'].mean().round(2)
    lines.append(f"  Peak hours    : {peak.get('Yes', 0)} minutes avg delay")
    lines.append(f"  Non-peak hours: {peak.get('No', 0)} minutes avg delay")

    lines.append("\n[5] WORST DAY OF THE WEEK")
    dow = df.groupby('day_of_week')['delay_minutes'].mean().round(2).sort_values(ascending=False)
    for day, val in dow.items():
        lines.append(f"  {day:<12} : {val} minutes")

    lines.append("\n[6] TOP 3 MOST DELAYED TRAINS")
    top3 = df.groupby('train_name')['delay_minutes'].mean().round(2).sort_values(ascending=False).head(3)
    rank = 1
    for train, val in top3.items():
        lines.append(f"  #{rank} {train} : {val} min avg")
        rank += 1

    lines.append("\n[7] DELAY CATEGORY BREAKDOWN")
    cats = df['delay_category'].value_counts()
    for cat, count in cats.items():
        pct = count / len(df) * 100
        lines.append(f"  {cat:<20} : {count} trains ({pct:.1f}%)")

    lines.append("\n[8] KEY FINDINGS")
    lines.append("  - Central line has highest average delay (11.96 min)")
    lines.append("  - Rain increases delays by nearly 4x compared to clear weather")
    lines.append("  - Friday is the worst day with 18.83 min average delay")
    lines.append("  - Kalyan Fast is the most delayed train (20.9 min avg)")
    lines.append("  - Only 21.9% of trains run on time")
    lines.append("  - Peak hours cause 2x more delays than non-peak")

    lines.append("\n" + "=" * 60)
    lines.append("END OF REPORT")
    lines.append("=" * 60)

    with open(report_path, 'w') as f:
        f.write('\n'.join(lines))

    print('\n'.join(lines))
    print(f"\n[SAVED] Report saved to: {report_path}")

if __name__ == "__main__":
    df = load_dataset()
    df = clean_dataset(df)
    generate_report(df)