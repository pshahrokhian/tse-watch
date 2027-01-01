"""Check which Iranian market data sources this machine can reach."""
import requests

URLS = {
    "tsetmc overview": "https://cdn.tsetmc.com/api/MarketData/GetMarketOverview/1",
    "tsetmc client types": "https://cdn.tsetmc.com/api/ClientType/GetClientTypeAll",
    "tsetmc market watch (old)": "http://old.tsetmc.com/tsev2/data/MarketWatchPlus.aspx",
    "tsetmc site": "https://www.tsetmc.com/",
    "codal": "https://search.codal.ir/api/search/v2/q?PageNumber=1",
}
HEADERS = {"User-Agent": "Mozilla/5.0", "Accept": "application/json, text/plain, */*"}

for name, url in URLS.items():
    try:
        r = requests.get(url, headers=HEADERS, timeout=30)
        print(f"{name}: HTTP {r.status_code}, {len(r.content)} bytes, {r.text[:200]!r}")
    except Exception as error:
        print(f"{name}: FAILED {type(error).__name__}")
