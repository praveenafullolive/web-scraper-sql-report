import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

os.makedirs("data", exist_ok=True)

url = "http://quotes.toscrape.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

quotes = []

for item in soup.find_all("div", class_="quote"):
    text = item.find("span", class_="text").text
    author = item.find("small", class_="author").text

    quotes.append({
        "quote": text,
        "author": author
    })

df = pd.DataFrame(quotes)
df.to_csv("data/raw_data.csv", index=False)

print("Scraping updated with author!")