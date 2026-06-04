import pandas as pd

df = pd.read_csv("data/processed/books_clean.csv")

report = f"""
DATA ANALYSIS REPORT
---------------------

Total Books: {len(df)}
Average Price: {df['price'].mean():.2f}
Minimum Price: {df['price'].min():.2f}
Maximum Price: {df['price'].max():.2f}

Most Common Rating:
{df['rating'].value_counts().idxmax()}
"""

with open("reports/report.txt", "w") as f:
    f.write(report)

print("Report generated in reports/report.txt")