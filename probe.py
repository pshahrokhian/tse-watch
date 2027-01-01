"""Check which Iranian market data sources this machine can reach."""
import subprocess

URLS = {
    "tsetmc overview": "https://cdn.tsetmc.com/api/MarketData/GetMarketOverview/1",
    "tsetmc client types": "https://cdn.tsetmc.com/api/ClientType/GetClientTypeAll",
    "tsetmc market watch (old)": "http://old.tsetmc.com/tsev2/data/MarketWatchPlus.aspx",
    "tsetmc site": "https://www.tsetmc.com/",
    "codal": "https://search.codal.ir/api/search/v2/q?PageNumber=1",
}

for name, url in URLS.items():
    # --max-time bounds the whole request, including slow trickled responses.
    result = subprocess.run(
        ["curl", "-sS", "-A", "Mozilla/5.0", "--connect-timeout", "10", "--max-time", "25",
         "-o", "body", "-w", "HTTP %{http_code}, %{size_download} bytes, %{time_total}s", url],
        capture_output=True, text=True,
    )
    print(f"RESULT {name}: {result.stdout} {result.stderr.strip()}", flush=True)
