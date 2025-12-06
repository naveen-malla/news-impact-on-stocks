# Company News Scraper

A Python-based tool for fetching and scraping news articles about companies from GDELT (Global Database of Events, Language, and Tone).

## Features

- Fetch articles from GDELT API for specific companies and date ranges
- Scrape full article text from URLs using trafilatura
- Generate unique IDs for articles
- Track scraping failures
- Export results to CSV

## Scripts

### `get_articles.py`
Fetches article metadata from GDELT for a given company and date range.

**Usage:**
```bash
python get_articles.py "Company Name" 2025-01-10 2025-01-11
```

**Output:** `articles_raw.csv` - Contains article URLs, titles, and metadata

### `scrape_text.py`
Scrapes the full text content from articles in `articles_raw.csv`.

**Usage:**
```bash
python scrape_text.py
```

**Output:**
- `articles_with_text.csv` - Articles with successfully scraped text
- `scrape_failures.csv` - URLs that failed to scrape

## Requirements

- pandas
- requests
- trafilatura

## Installation

```bash
pip install pandas requests trafilatura
```

## Workflow

1. Fetch articles: `python get_articles.py "Apple Inc" 2025-01-10 2025-01-11`
2. Scrape text: `python scrape_text.py`
3. Analyze results in `articles_with_text.csv`

## License

MIT
