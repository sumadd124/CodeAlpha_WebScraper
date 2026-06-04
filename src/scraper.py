import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

books = []

for item in soup.select("article.product_pod"):
    books.append({
        "title": item.h3.a["title"],
        "price": item.select_one(".price_color").text,
        "rating": item.p["class"][1]
    })

df = pd.DataFrame(books)

# save RAW data
df.to_csv("data/raw/books_raw.csv", index=False)

print("Scraping done. Raw data saved.")
