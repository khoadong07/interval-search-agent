import requests
import time
import random
from config import SEARCH_API_URL, MAX_PAGES, RANDOM_WAIT_MIN, RANDOM_WAIT_MAX
from db import get_keywords, save_result


def call_api(keyword: str, pageno: int):
    params = {
        "q": keyword,
        "language": "vi-VN",
        "time_range": "day",
        "safesearch": "0",
        "pageno": pageno,
        "categories": "news",
        "format": "json"
    }

    headers = {
        "Accept": "application/json",
        "Accept-Language": "en,vi;q=0.9",
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/139.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(
            SEARCH_API_URL, params=params, headers=headers,
            verify=False, timeout=30
        )
        response.raise_for_status()
        print(f"Keyword: {keyword}, Page: {pageno}, Status: {response.status_code}")
        return response.json()
    except Exception as e:
        print(f"Error calling API for keyword {keyword}, page {pageno}: {e}")
        return None


def process_keyword(keyword: str, max_pages: int = 3):
    results = []
    for page in range(1, max_pages + 1):
        data = call_api(keyword, page)
        if not data:
            print(f"No data returned for keyword {keyword} on page {page}. Skipping.")
            break

        search_results = [
            {
                "title": item.get("title"),
                "url": item.get("url"),
                "publishedDate": item.get("publishedDate"),
                "positions": item.get("positions"),
                "score": item.get("score"),
                "category": item.get("category"),
                "pubdate": item.get("pubdate")
            }
            for item in data.get("results", [])
        ]

        results.append({"pageno": page, "data": search_results})

        wait = random.randint(RANDOM_WAIT_MIN, RANDOM_WAIT_MAX)
        print(f"Waiting {wait}s before next request...")
        time.sleep(wait)

    if results:
        save_result(keyword, results)


def run_job():
    keywords = get_keywords()
    for kw in keywords:
        process_keyword(kw["keyword"], max_pages=MAX_PAGES)
