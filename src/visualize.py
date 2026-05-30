# visualize.py
# Author: Raj Sudhir More
# Purpose: Create charts to visualize Mumbai train delay patterns

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns
import os
import sys

matplotlib.use('Agg')

from load_data import load_dataset
from clean_data import clean_dataset

def setup_output_folder():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(base_dir, 'outputs')
    os.makedirs(output_dir, exist_ok=True)
    return output_dir

def set_style():
    sns.set_theme(style="whitegrid")
    plt.rcParams['font.family'] = 'DejaVu Sans'
    plt.rcParams['figure.dpi'] = 150

def chart1_delay_by_line(df, output_dir):
    fig, ax = plt.subplots(figsize=(8, 5))
    line_delay = df.groupby('line')['delay_minutes'].mean().round(2).sort_values(ascending=False)
    colors = ['#d62728', '#ff7f0e', '#2ca02c']
    bars = ax.bar(line_delay.index, line_delay.values, color=colors, width=0.5, edgecolor='white')
    ax.set_title('Average Delay by Railway Line\nMumbai Local Trains (Jan 2025)', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Railway Line', fontsize=12)
    ax.set_ylabel('Average Delay (minutes)', fontsize=12)
    for bar, val in zip(bars, line_delay.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3, f'{val} min', ha='center', fontsize=11, fontweight='bold')
    ax.set_ylim(0, 16)
    plt.tight_layout()
    path = os.path.join(output_dir, 'chart1_delay_by_line.png')
    plt.savefig(path)
    plt.close()
    print(f"[SAVED] chart1_delay_by_line.png")

def chart2_weather_impact(df, output_dir):
    fig, ax = plt.subplots(figsize=(7, 5))
    weather_delay = df.groupby('weather')['delay_minutes'].mean().round(2)
    colors = ['#1f77b4', '#aec7e8']
    bars = ax.bar(weather_delay.index, weather_delay.values, color=colors, width=0.4, edgecolor='white')
    ax.set_title('Weather Impact on Train Delays\nClear vs Rain Days', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Weather Condition', fontsize=12)
    ax.set_ylabel('Average Delay (minutes)', fontsize=12)
    for bar, val in zip(bars, weather_delay.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, f'{val} min', ha='center', fontsize=12, fontweight='bold')
    ax.set_ylim(0, 38)
    plt.tight_layout()
    path = os.path.join(output_dir, 'chart2_weather_impact.png')
    plt.savefig(path)
    plt.close()
    print(f"[SAVED] chart2_weather_impact.png")

def chart3_delay_by_day(df, output_dir):
    fig, ax = plt.subplots(figsize=(9, 5))
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    dow_delay = df.groupby('day_of_week')['delay_minutes'].mean().round(2).reindex(day_order)
    colors = ['#e74c3c' if d in ['Monday', 'Friday'] else '#3498db' if d in ['Saturday', 'Sunday'] else '#95a5a6' for d in day_order]
    bars = ax.bar(dow_delay.index, dow_delay.values, color=colors, width=0.6, edgecolor='white')
    ax.set_title('Average Delay by Day of Week\nRed = High Delay  |  Blue = Weekend', fontsize=13, fontweight='bold', pad=15)
    ax.set_xlabel('Day of Week', fontsize=12)
    ax.set_ylabel('Average Delay (minutes)', fontsize=12)
    for bar, val in zip(bars, dow_delay.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3, f'{val}', ha='center', fontsize=10, fontweight='bold')
    ax.set_ylim(0, 24)
    plt.tight_layout()
    path = os.path.join(output_dir, 'chart3_delay_by_day.png')
    plt.savefig(path)
    plt.close()
    print(f"[SAVED] chart3_delay_by_day.png")

def chart4_delay_category_pie(df, output_dir):
    fig, ax = plt.subplots(figsize=(7, 7))
    cat_counts = df['delay_category'].value_counts()
    colors = ['#2ecc71', '#f39c12', '#e67e22', '#e74c3c']
    wedges, texts, autotexts = ax.pie(
        cat_counts.values,
        labels=cat_counts.index,
        autopct='%1.1f%%',
        colors=colors,
        startangle=140,
        wedgeprops={'edgecolor': 'white', 'linewidth': 2}
    )
    for text in autotexts:
        text.set_fontsize(12)
        text.set_fontweight('bold')
    ax.set_title('Train Delay Category Distribution\nMumbai Local Trains (Jan 2025)', fontsize=13, fontweight='bold', pad=20)
    plt.tight_layout()
    path = os.path.join(output_dir, 'chart4_delay_categories.png')
    plt.savefig(path)
    plt.close()
    print(f"[SAVED] chart4_delay_categories.png")

def chart5_peak_vs_nonpeak(df, output_dir):
    fig, ax = plt.subplots(figsize=(7, 5))
    peak_delay = df.groupby('peak_hour')['delay_minutes'].mean().round(2)
    labels = ['Non-Peak Hours', 'Peak Hours']
    colors = ['#27ae60', '#c0392b']
    bars = ax.bar(labels, peak_delay.values, color=colors, width=0.4, edgecolor='white')
    ax.set_title('Peak Hour vs Non-Peak Hour Delays\nMumbai Local Trains', fontsize=13, fontweight='bold', pad=15)
    ax.set_xlabel('Time Period', fontsize=12)
    ax.set_ylabel('Average Delay (minutes)', fontsize=12)
    for bar, val in zip(bars, peak_delay.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3, f'{val} min', ha='center', fontsize=12, fontweight='bold')
    ax.set_ylim(0, 15)
    plt.tight_layout()
    path = os.path.join(output_dir, 'chart5_peak_vs_nonpeak.png')
    plt.savefig(path)
    plt.close()
    print(f"[SAVED] chart5_peak_vs_nonpeak.png")

def chart6_worst_trains(df, output_dir):
    fig, ax = plt.subplots(figsize=(9, 5))
    train_delay = df.groupby('train_name')['delay_minutes'].mean().round(2).sort_values(ascending=True)
    colors = ['#c0392b' if v > 15 else '#e67e22' if v > 10 else '#27ae60' for v in train_delay.values]
    bars = ax.barh(train_delay.index, train_delay.values, color=colors, edgecolor='white')
    ax.set_title('Average Delay by Train\nRed = Severe  |  Orange = Moderate  |  Green = Good', fontsize=12, fontweight='bold', pad=15)
    ax.set_xlabel('Average Delay (minutes)', fontsize=12)
    for bar, val in zip(bars, train_delay.values):
        ax.text(val + 0.3, bar.get_y() + bar.get_height()/2, f'{val} min', va='center', fontsize=10, fontweight='bold')
    ax.set_xlim(0, 28)
    plt.tight_layout()
    path = os.path.join(output_dir, 'chart6_worst_trains.png')
    plt.savefig(path)
    plt.close()
    print(f"[SAVED] chart6_worst_trains.png")

def run_all_charts(df):
    output_dir = setup_output_folder()
    set_style()
    print("\n" + "=" * 50)
    print("GENERATING CHARTS")
    print("=" * 50)
    chart1_delay_by_line(df, output_dir)
    chart2_weather_impact(df, output_dir)
    chart3_delay_by_day(df, output_dir)
    chart4_delay_category_pie(df, output_dir)
    chart5_peak_vs_nonpeak(df, output_dir)
    chart6_worst_trains(df, output_dir)
    print(f"\nAll charts saved to: {output_dir}")

if __name__ == "__main__":
    df = load_dataset()
    df = clean_dataset(df)
    run_all_charts(df)