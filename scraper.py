"""
CodeAlpha Data Analytics Internship - Task 1: Web Scraping
Scrapes book data from books.toscrape.com (a site made for scraping practice)
and saves it to a CSV for later EDA and visualization tasks.

Fields: title, price_gbp, rating, in_stock, category, product_url
"""

import time
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
HEADERS = {"User-Agent": "Mozilla/5.0 (CodeAlpha internship learning project)"}
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
DELAY = 0.5  # seconds between requests, be polite to the server


def get_soup(url):
    """Fetch a URL and return a BeautifulSoup object (None if the request fails)."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        response.encoding = "utf-8"
        return BeautifulSoup(response.text, "html.parser")
    except requests.RequestException as e:
        print(f"  ! Failed to fetch {url}: {e}")
        return None


def get_category(product_url):
    """Open a book's detail page and read its category from the breadcrumb."""
    soup = get_soup(product_url)
    if soup is None:
        return None
    crumbs = soup.select("ul.breadcrumb li a")
    return crumbs[2].text.strip() if len(crumbs) >= 3 else None


def parse_book(article, page_url):
    """Extract one book's data from a listing card."""
    title = article.h3.a["title"]
    price = float(article.select_one("p.price_color").text.replace("£", "").replace("Â", ""))
    rating = RATING_MAP[article.select_one("p.star-rating")["class"][1]]
    in_stock = "In stock" in article.select_one("p.availability").text
    product_url = urljoin(page_url, article.h3.a["href"])
    return {
        "title": title,
        "price_gbp": price,
        "rating": rating,
        "in_stock": in_stock,
        "product_url": product_url,
    }


def scrape_all(max_pages=50, with_category=True):
    books = []
    for page in range(1, max_pages + 1):
        url = BASE_URL.format(page)
        print(f"Scraping page {page}/{max_pages}")
        soup = get_soup(url)
        if soup is None:
            continue
        for article in soup.select("article.product_pod"):
            book = parse_book(article, url)
            if with_category:
                book["category"] = get_category(book["product_url"])
                time.sleep(DELAY / 5)
            books.append(book)
        time.sleep(DELAY)
    return books


def clean(df):
    """Basic cleaning: drop duplicates and missing titles."""
    df = df.drop_duplicates(subset="product_url").dropna(subset=["title"])
    return df.reset_index(drop=True)


if __name__ == "__main__":
    # Tip: set max_pages=2 first to test quickly, then switch to 50
    data = scrape_all(max_pages=50, with_category=True)
    df = clean(pd.DataFrame(data))
    df.to_csv("books_dataset.csv", index=False, encoding="utf-8")
    print(f"\nDone! Saved {len(df)} books to books_dataset.csv")
    print(df.head())
