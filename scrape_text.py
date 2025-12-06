# scrape_text.py

import pandas as pd
import trafilatura
import time

from trafilatura import fetch_url, extract, html2txt


def scrape_with_retry(url, retries=1):
    """
    Scrape text from a URL with retry.
    Returns article text or None.
    """
    for attempt in range(retries + 1):
        try:
            downloaded = fetch_url(url)
            if not downloaded:
                # nothing fetched, try again
                time.sleep(1)
                continue

            # try main extractor first (higher precision)
            text = extract(
                downloaded,
                include_comments=False,
                include_tables=False,
                favor_recall=True,
            )

            # fallback: grab everything like html2txt
            if not text:
                text = html2txt(downloaded)

            if text:
                return text.strip()

        except Exception:
            # ignore and retry
            time.sleep(1)

    return None


if __name__ == "__main__":
    df = pd.read_csv("articles_raw.csv")

    texts = []
    failures = []

    total = len(df)
    for idx, row in df.iterrows():
        url = row["url"]
        uid = row["unique_id"]

        print(f"[{idx+1}/{total}] Scraping: {url}")
        text = scrape_with_retry(url, retries=1)

        if text is None or text.strip() == "":
            failures.append({"unique_id": uid, "url": url})

        texts.append(text)

    df["article_text"] = texts
    df.to_csv("articles_with_text.csv", index=False)

    if failures:
        pd.DataFrame(failures).to_csv("scrape_failures.csv", index=False)
        print(f"{len(failures)} failures logged in scrape_failures.csv")

    print("Scraping complete. Saved articles_with_text.csv")
