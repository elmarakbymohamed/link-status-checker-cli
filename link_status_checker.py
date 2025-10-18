# Link Status Checker CLI
# Author: Mohamed Elmarakby
# Fetches all <a href> links from a single page
# Checks if each link is working or broken
# Displays a numbered report and summary in the CLI


import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}


def normalize_url(base_url, href):
    """Return absolute URL or None if invalid."""
    if not href:
        return None
    href = href.split("#")[0].strip()
    if href.lower().startswith(("mailto:", "javascript:")):
        return None
    absolute = urljoin(base_url, href)
    parsed = urlparse(absolute)
    if parsed.scheme not in ("http", "https"):
        return None
    return absolute.rstrip("/")


def fetch_links(page_url):
    """Fetch all <a href> links from the page."""
    try:
        response = requests.get(page_url, headers=HEADERS, timeout=8)
        response.raise_for_status()
    except requests.RequestException:
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    links = []
    seen = set()
    for a in soup.find_all("a", href=True):
        url = normalize_url(page_url, a["href"])
        if url and url not in seen:
            seen.add(url)
            links.append(url)
    return links


def check_link(link):
    """Return True if link is reachable (status code < 400)."""
    try:
        r = requests.head(link, headers=HEADERS, allow_redirects=True, timeout=5)
        if r.status_code < 400:
            return True
        # fallback to GET if HEAD fails
        r = requests.get(link, headers=HEADERS, allow_redirects=True, timeout=8)
        return r.status_code < 400
    except requests.RequestException:
        return False


def main():
    print("🔗 Link Status Checker CLI")
    print("-" * 40)
    url = input("Enter website URL (e.g., https://example.com): ").strip()
    if not urlparse(url).scheme:
        url = "https://" + url

    print("\n[🔍] Fetching links...")
    links = fetch_links(url)
    if not links:
        print("[⚠️] No links found or page unreachable.")
        return

    print(f"[✅] Found {len(links)} links. Checking status...\n")

    working = 0
    broken = 0
    for idx, link in enumerate(links, start=1):
        is_ok = check_link(link)
        status = "🟢 WORKING" if is_ok else "🔴 BROKEN"
        print(f"[{idx}/{len(links)}] {status} | {link}")
        if is_ok:
            working += 1
        else:
            broken += 1

    print("\n📊 Summary")
    print("-" * 40)
    print(f"Total links checked : {len(links)}")
    print(f"✅ Working          : {working}")
    print(f"❌ Broken           : {broken}")
    print("-" * 40)
    print("✨ Scan complete! ✨")


if __name__ == "__main__":
    main()
