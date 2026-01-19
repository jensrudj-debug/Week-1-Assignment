# visualize_results.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --- CONFIG ---
CSV_FILE = "results.csv"  # Make sure this matches your benchmark CSV
BAR_CHART_FILE = "ingestion_benchmark.png"
LINE_CHART_FILE = "ingestion_benchmark_line.png"

# --- LOAD DATA ---
if not os.path.exists(CSV_FILE):
    raise FileNotFoundError(f"{CSV_FILE} not found. Make sure benchmark_ingestion.py has been run.")

results_df = pd.read_csv(CSV_FILE)

# --- DISPLAY TABLE ---
print("Benchmark Results Table:")
print(results_df.to_string(index=False))

# --- SET STYLING ---
sns.set(style="whitegrid")

# --- BAR CHART ---
plt.figure(figsize=(8, 5))
bar_plot = sns.barplot(x="Library", y="Time_seconds", data=results_df, palette="viridis")

# Add values on top of bars
for index, row in results_df.iterrows():
    bar_plot.text(index, row.Time_seconds + 0.01, f"{row.Time_seconds:.2f}", ha='center')

plt.title("CSV Ingestion Benchmark (Bar Chart)")
plt.ylabel("Time (seconds)")
plt.xlabel("Python Library")
plt.tight_layout()
plt.savefig(BAR_CHART_FILE, dpi=300)
plt.show()

# --- LINE CHART ---
plt.figure(figsize=(8, 5))
line_plot = sns.lineplot(x="Library", y="Time_seconds", data=results_df, marker="o", linewidth=2, markersize=8)
plt.title("CSV Ingestion Benchmark (Line Chart)")
plt.ylabel("Time (seconds)")
plt.xlabel("Python Library")
plt.tight_layout()
plt.savefig(LINE_CHART_FILE, dpi=300)
plt.show()

print(f"\nCharts saved as '{BAR_CHART_FILE}' and '{LINE_CHART_FILE}'")
