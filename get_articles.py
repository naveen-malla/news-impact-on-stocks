# get_articles.py

import requests
import pandas as pd
import hashlib
import sys
from datetime import datetime

def fetch_gdelt_articles(company, start_date, end_date):
    """
    Fetch articles from GDELT for a given company between start_date and end_date.
    Dates must be YYYY-MM-DD strings.
    """

    # Convert input dates
    start = start_date.replace("-", "") + "000000"
    end = end_date.replace("-", "") + "235959"

    base_url = "https://api.gdeltproject.org/api/v2/doc/doc"
    params = {
        "query": f'"{company}" sourcelang:english',
        "mode": "artlist",
        "format": "json",
        "maxrecords": 250,
        "startdatetime": start,
        "enddatetime": end,
    }

    response = requests.get(base_url, params=params)
    response.raise_for_status()

    data = response.json()
    articles = data.get("articles", [])

    df = pd.DataFrame(articles)

    if df.empty:
        print("No articles found.")
        return df

    # Add a unique ID for reference
    df["unique_id"] = df["url"].apply(lambda x: hashlib.md5(x.encode()).hexdigest())

    return df


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python get_articles.py \"Apple Inc\" 2025-01-10 2025-01-11")
        sys.exit(1)

    company = sys.argv[1]
    start_date = sys.argv[2]
    end_date = sys.argv[3]

    df = fetch_gdelt_articles(company, start_date, end_date)
    df.to_csv("articles_raw.csv", index=False)

    print(f"Saved {len(df)} articles to articles_raw.csv")
