import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()
user_agent = os.getenv("SEC_USER_AGENT")
if not user_agent:
    sys.exit("SEC_USER_AGENT not set. Copy .env.example to .env and fill it in")
HEADERS = {"User-Agent": user_agent}


def get_cik(ticker):
    """Return the company's CIK number for a ticker, or None if not found."""
    url = "https://www.sec.gov/files/company_tickers.json"
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    data = response.json()
    for company in data.values():
        if company["ticker"] == ticker.upper():
            return company["cik_str"]
    return None


def get_latest_10k(cik):
    """Return (filing_date, accession_number, primary_document) for the newest 10-K."""
    url = f"https://data.sec.gov/submissions/CIK{cik:010d}.json"
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    data = response.json()
    recent = data["filings"]["recent"]

    for i, form in enumerate(recent["form"]):
        if form == "10-K":
            return recent["filingDate"][i], recent["accessionNumber"][i], recent["primaryDocument"][i]
    return None


def download_10k(ticker):
    """Download the latest 10-K for a ticker; return the saved path, or None."""
    cik = get_cik(ticker)
    if cik is None:
        print(f"Unknown ticker: {ticker}")
        return None

    result = get_latest_10k(cik)
    if result is None:
        print(f"No 10-K found for ticker: {ticker}")
        return None

    filing_date, accession, document = result

    url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{accession.replace('-', '')}/{document}"
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()

    os.makedirs("data/raw", exist_ok=True)
    path = f"data/raw/{ticker.upper()}_10-K_{filing_date}.html"
    with open(path, "wb") as f:
        f.write(response.content)

    print(f"Saved {path} ({len(response.content):,} bytes)")
    return path


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python src/fetch_filings.py TICKER")
        sys.exit(1)
    if download_10k(sys.argv[1]) is None:
        sys.exit(1)