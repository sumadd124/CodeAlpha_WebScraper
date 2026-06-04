import pandas as pd

# load cleaned data
df = pd.read_csv("data/processed/books_clean.csv")

print("\n📊 BASIC ANALYSIS\n")

# 1. total books
print("Total books:", len(df))

# 2. average price
print("Average price:", df["price"].mean())

# 3. cheapest book
print("Minimum price:", df["price"].min())

# 4. most expensive book
print("Maximum price:", df["price"].max())

# 5. rating distribution
print("\nRating counts:")
print(df["rating"].value_counts())