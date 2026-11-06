"""P&L-only cross-check of a wallet against the numbers in docs/video-analyse.md.

Usage: python -m src.forensik.pnl_check <wallet 0x...> [--streak-until YYYY-MM-DD] [--out PATH]

Source: data-api.polymarket.com/v2/user-pnl (cumulative daily points). Definitions mirror
vendor/bot-x-ray/lib/xray/series.js and luck.js (trading day = >=1 trade and >=100 USDC volume;
run = trading days with gaps < 14 days; main run = run with most volume; full days = main run
without its first and last day; green day = day P&L > 0). Own code, vendor is not imported.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
from collections import OrderedDict

import requests

UA = "polymarket-agenten-research/0.1 (read-only)"
URL = "https://data-api.polymarket.com/v2/user-pnl"
MIN_DAY_VOLUME = 100.0


def fetch_points(wallet: str) -> list[dict]:
    r = requests.get(
        URL,
        params={"user_address": wallet, "interval": "all", "fidelity": "1d"},
        headers={"User-Agent": UA},
        timeout=40,
    )
    r.raise_for_status()
    pts = r.json()["data"]["points"]
    return sorted(pts, key=lambda p: p["timestamp"])


def day_of(ts: int) -> str:
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%d")


def to_daily(points: list[dict]) -> list[dict]:
    """Differences of the cumulative series; two points on one date are merged."""
    daily: list[dict] = []
    prev = {"pnl": 0.0, "vol": 0.0, "trades": 0.0}
    for p in points:
        cur = {
            "pnl": float(p.get("economic_pnl") or 0),
            "vol": float(p.get("volume_usdc") or 0),
            "trades": float(p.get("trade_count") or 0),
        }
        row = {
            "day": day_of(p["timestamp"]),
            "cum": cur["pnl"],
            "pnl": cur["pnl"] - prev["pnl"],
            "volume": cur["vol"] - prev["vol"],
            "trades": cur["trades"] - prev["trades"],
        }
        if daily and daily[-1]["day"] == row["day"]:
            a = daily.pop()
            row["pnl"] += a["pnl"]
            row["volume"] += a["volume"]
            row["trades"] += a["trades"]
        daily.append(row)
        prev = cur
    return daily


def days_between(a: str, b: str) -> int:
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


def analyse(points: list[dict], streak_until: str | None = None) -> dict:
    daily = to_daily(points)
    trading = [d for d in daily if d["trades"] > 0 and d["volume"] >= MIN_DAY_VOLUME]

    # runs of trading days without a gap of 14+ days
    runs: list[dict] = []
    for d in trading:
        if runs and days_between(runs[-1]["end"], d["day"]) < 14:
            runs[-1]["end"] = d["day"]
            runs[-1]["days"].append(d)
        else:
            runs.append({"start": d["day"], "end": d["day"], "days": [d]})
    for r in runs:
        r["volume"] = sum(x["volume"] for x in r["days"])
    main = max(runs, key=lambda r: r["volume"])
    full = main["days"][1:-1] if len(main["days"]) >= 7 else main["days"]

    # longest streak of consecutive calendar days with P&L > 0 (optionally cut at a date, e.g. a rule change)
    best = {"len": 0}
    cur = None
    for d in (x for x in full if streak_until is None or x["day"] <= streak_until):
        contiguous = cur is not None and days_between(cur["to"], d["day"]) == 1
        if d["pnl"] > 0:
            if contiguous and cur["green"]:
                cur = {**cur, "to": d["day"], "len": cur["len"] + 1, "worst": min(cur["worst"], d["pnl"])}
            else:
                cur = {"from": d["day"], "to": d["day"], "len": 1, "worst": d["pnl"], "green": True}
            if cur["len"] > best["len"]:
                best = cur
        else:
            cur = {"to": d["day"], "green": False}

    # months: profit per traded dollar (only months with enough volume, as in the vendor code)
    months: "OrderedDict[str, dict]" = OrderedDict()
    for d in daily:
        m = months.setdefault(d["day"][:7], {"month": d["day"][:7], "pnl": 0.0, "volume": 0.0})
        m["pnl"] += d["pnl"]
        m["volume"] += d["volume"]
    max_vol = max(m["volume"] for m in months.values())
    for m in months.values():
        m["per_dollar_pct"] = (
            round(100 * m["pnl"] / m["volume"], 2) if m["volume"] >= max(0.005 * max_vol, 10000) else None
        )

    last = points[-1]
    tail = [{"day": d["day"], "pnl": round(d["pnl"], 2)} for d in trading[-6:]]
    pnl_full = [d["pnl"] for d in full]
    n = len(pnl_full)
    mean = sum(pnl_full) / n
    sd = math.sqrt(sum((v - mean) ** 2 for v in pnl_full) / max(n - 1, 1))
    return {
        "first_point": daily[0]["day"],
        "last_point": daily[-1]["day"],
        "lifetime_economic_pnl": round(float(last["economic_pnl"]), 2),
        "lifetime_volume_usdc": round(float(last["volume_usdc"]), 2),
        "lifetime_trade_count": int(last["trade_count"]),
        "main_run": {"start": main["start"], "end": main["end"], "trading_days": len(main["days"])},
        "n_runs": len(runs),
        "full_days": n,
        "green_days": sum(1 for v in pnl_full if v > 0),
        "longest_green_streak": {k: best.get(k) for k in ("len", "from", "to", "worst")},
        "streak_cut_at": streak_until,
        "sharpe_annualised": round(mean / sd * math.sqrt(365), 1) if sd > 0 else None,
        "per_dollar_by_month_pct": {m["month"]: m["per_dollar_pct"] for m in months.values()},
        "last_trading_days": tail,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("wallet")
    ap.add_argument("--out")
    ap.add_argument("--streak-until", help="YYYY-MM-DD: only count the green streak up to this day")
    args = ap.parse_args()
    today = dt.date.today().isoformat()
    res = analyse(fetch_points(args.wallet), args.streak_until)
    res.update(wallet=args.wallet, fetched=today, source=URL)
    suffix = f"-until-{args.streak_until}" if args.streak_until else ""
    out = args.out or f"data/derived/pnl-check-{args.wallet[:8]}-{today}{suffix}.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    print(f"-> {out}")


if __name__ == "__main__":
    main()
