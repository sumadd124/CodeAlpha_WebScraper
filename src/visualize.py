import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/books_clean.csv")

# --- 1. Price Distribution ---
plt.figure()
plt.hist(df["price"], bins=10)
plt.title("Price Distribution of Books")
plt.xlabel("Price")
plt.ylabel("Number of Books")
plt.show()

# --- 2. Rating Count ---
plt.figure()
df["rating"].value_counts().plot(kind="bar")
plt.title("Book Ratings Distribution")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.show()