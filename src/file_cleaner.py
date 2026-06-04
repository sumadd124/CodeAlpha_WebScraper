import pandas as pd
import os

df = pd.read_csv("data/raw/books_raw.csv")

# FIX encoding issue + remove currency symbols
df["price"] = (
    df["price"]
    .str.replace("Â", "", regex=False)
    .str.replace("£", "", regex=False)
    .astype(float)
)

os.makedirs("data/processed", exist_ok=True)

df.to_csv("data/processed/books_clean.csv", index=False)

print("Cleaned successfully!")