import sys
sys.path.insert(0, r"C:\dev\github\Calibre-Web-Automated")

from lxml.html import fromstring
import requests

from cps.metadata_provider.lubimyczytac import LubimyCzytac, LubimyCzytacParser

# Simulate what search() does internally
url = "https://lubimyczytac.pl/szukaj/ksiazki?phrase=Wied%C5%BAmin"
print(f"Fetching: {url}")
resp = requests.get(url, timeout=15)
resp.raise_for_status()
print(f"Response: {resp.status_code}, {len(resp.text)} bytes")

root = fromstring(resp.text)
parser = LubimyCzytacParser(root=root, metadata=LubimyCzytac)
matches = parser.parse_search_results()
print(f"\nFound {len(matches)} matches:")
for i, m in enumerate(matches[:5]):
    print(f"  [{i+1}] {m.title} by {', '.join(m.authors)}")
    print(f"       ID: {m.id}, URL: {m.url}")
print("\nTest PASSED" if matches else "\nTest FAILED - no matches found")