"""One-shot reachability check for every data domain the project depends on.

Usage: python -m src.collect.domaincheck [--only DOMAIN] [--out data/derived/domaincheck-<date>.json]

One GET per domain, no retries, generic User-Agent. Distinguishes
 - an HTTP status from the origin (reachable),
 - a block by the egress proxy / network policy (ProxyError, no origin status),
 - other transport errors (timeout, TLS, DNS).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import time

import requests

UA = "polymarket-agenten-research/0.1 (read-only)"
TIMEOUT = 20

# (domain, path+query used for the single probe, purpose)
PROBES: list[tuple[str, str, str]] = [
    ("data-api.polymarket.com", "/v1/leaderboard?category=CRYPTO&timePeriod=MONTH&orderBy=PNL&limit=1", "Leaderboard"),
    ("gamma-api.polymarket.com", "/markets?limit=1", "Märkte"),
    ("clob.polymarket.com", "/time", "Orderbuch-Host (Zeit-Endpunkt)"),
    ("data-api.binance.vision", "/api/v3/ticker/price?symbol=BTCUSDT", "Binance-Spiegel Spot"),
    ("api.binance.com", "/api/v3/ticker/price?symbol=BTCUSDT", "Binance Spot (sperrt US-IPs)"),
    ("api.exchange.coinbase.com", "/products/BTC-USD/ticker", "Coinbase Spot"),
    ("api.kraken.com", "/0/public/Ticker?pair=XBTUSD", "Kraken Spot"),
    ("www.deribit.com", "/api/v2/public/get_index_price?index_name=btc_usd", "Deribit Index"),
    ("api.elections.kalshi.com", "/trade-api/v2/markets?limit=1", "Kalshi Märkte"),
    ("cdn.cboe.com", "/api/global/delayed_quotes/options/IBIT.json", "CBOE Optionen (15 min verzögert)"),
    ("api.nasdaq.com", "/api/quote/IBIT/info?assetclass=etf", "Nasdaq Kurs"),
]


def probe(domain: str, path: str) -> dict:
    url = f"https://{domain}{path}"
    t0 = time.time()
    row: dict = {"domain": domain, "url": url}
    try:
        r = requests.get(url, headers={"User-Agent": UA, "Accept": "application/json"}, timeout=TIMEOUT)
        row.update(
            status=r.status_code,
            content_type=r.headers.get("content-type", ""),
            bytes=len(r.content),
            body_head=r.text[:160].replace("\n", " "),
        )
    except requests.exceptions.ProxyError as e:
        row.update(status=None, error=f"ProxyError (Egress-Block?): {e}"[:300])
    except requests.exceptions.RequestException as e:
        row.update(status=None, error=f"{type(e).__name__}: {e}"[:300])
    row["seconds"] = round(time.time() - t0, 2)
    return row


def main() -> None:
    today = dt.date.today().isoformat()
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=f"data/derived/domaincheck-{today}.json")
    ap.add_argument("--only", help="probe just this domain (re-test after a network change)")
    args = ap.parse_args()

    rows = []
    for domain, path, purpose in PROBES:
        if args.only and domain != args.only:
            continue
        row = probe(domain, path)
        row["purpose"] = purpose
        rows.append(row)
        status = row["status"] if row["status"] is not None else "FEHLER"
        print(f"{domain:28} {str(status):7} {row['seconds']:6.2f}s  {purpose}")

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({"date": today, "probes": rows}, f, ensure_ascii=False, indent=2)
    print(f"-> {args.out}")


if __name__ == "__main__":
    main()
