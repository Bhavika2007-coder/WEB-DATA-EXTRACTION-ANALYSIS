import time
from pathlib import Path
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).parent
START = "https://books.toscrape.com/"   # a site made for scraping practice

def parse(html):
    soup = BeautifulSoup(html, "html.parser")
    books = []
    for card in soup.select("article.product_pod"):
        books.append({
            "title": card.h3.a["title"],
            "price": card.select_one("p.price_color").get_text(),
            "rating": card.select_one("p.star-rating")["class"][1],
            "availability": card.select_one("p.availability").get_text(),
        })
    next_link = soup.select_one("li.next a")
    return books, next_link["href"] if next_link else None

def scrape():
    url, books = START, []
    while url:                            # automatically visit every page
        response = requests.get(url, timeout=20)
        response.raise_for_status()
        found, nxt = parse(response.content)
        books += found
        print(f"{len(books)} books collected")
        url = urljoin(url, nxt) if nxt else None
        time.sleep(0.5)                   # be polite to the website
    return books

def clean(books):
    df = pd.DataFrame(books).drop_duplicates()
    df["price"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)
    df["rating"] = df["rating"].map({"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5})
    df["availability"] = df["availability"].str.strip()
    return df

def analyse(df):
    print(df.describe().round(2))
    print("\nBooks per rating:\n", df["rating"].value_counts().sort_index())
    print("\nAverage price by rating:\n", df.groupby("rating")["price"].mean().round(2))
    print("\nMost expensive:\n", df.nlargest(5, "price")[["title", "price"]])
    fig, ax = plt.subplots(1, 3, figsize=(15, 4))
    df["price"].plot(kind="hist", bins=20, ax=ax[0], title="Price distribution")
    ax[0].set_xlabel("Price (£)")
    df["rating"].value_counts().sort_index().plot(
        kind="bar", ax=ax[1], rot=0, title="Books per rating")
    df.groupby("rating")["price"].mean().plot(
        kind="bar", ax=ax[2], rot=0, title="Average price (£) by rating")
    plt.tight_layout()
    plt.savefig(folder / "analysis.png")

if __name__ == "__main__":
    df = clean(scrape())
    df.to_csv(folder / "books.csv", index=False)
    df.to_excel(folder / "books.xlsx", index=False)
    analyse(df)
    print("\nSaved books.csv, books.xlsx and analysis.png")