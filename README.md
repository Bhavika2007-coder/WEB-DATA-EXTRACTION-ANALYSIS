# Task 5: Web Data Extraction and Analysis

Scrapes book titles, prices, ratings and availability from https://books.toscrape.com, a practice site. Its prices and ratings are not real market data.

## Steps
1. Download each page with requests
2. Extract details with BeautifulSoup
3. Clean prices and ratings with Pandas
4. Analyse price and rating patterns
5. Export to CSV and Excel

## Output
books.csv, books.xlsx, analysis.png

## How to run
    pip install requests beautifulsoup4 pandas matplotlib openpyxl
    python scraper.py
