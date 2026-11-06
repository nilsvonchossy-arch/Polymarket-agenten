"""Offline unit tests for src.forensik.pnl_check on a small synthetic cumulative series (no network)."""
from src.forensik.pnl_check import analyse, to_daily

T0 = 1767225600  # 2026-01-01 00:00 UTC
DAY = 86400


def series(day_pnls, vol=1000.0, trades=10):
    """Cumulative points as /v2/user-pnl delivers them."""
    pts, cum_p, cum_v, cum_t = [], 0.0, 0.0, 0
    for i, p in enumerate(day_pnls):
        cum_p += p
        cum_v += vol
        cum_t += trades
        pts.append({"timestamp": T0 + i * DAY, "economic_pnl": cum_p, "volume_usdc": cum_v, "trade_count": cum_t})
    return pts


def test_to_daily_takes_differences():
    d = to_daily(series([10, -5, 7]))
    assert [round(r["pnl"], 6) for r in d] == [10, -5, 7]
    assert [r["volume"] for r in d] == [1000.0] * 3
    assert d[0]["day"] == "2026-01-01"


def test_to_daily_merges_two_points_on_one_day():
    pts = series([10, 5])
    pts.append({"timestamp": pts[-1]["timestamp"] + 3600, "economic_pnl": 20.0, "volume_usdc": 2500.0, "trade_count": 25})
    d = to_daily(pts)
    assert len(d) == 2 and d[-1]["pnl"] == 5 + 5  # 5 from the day point plus 5 from the later point
    assert d[-1]["volume"] == 1000.0 + 500.0


def test_green_streak_and_full_days():
    # 10 trading days; day index 5 is red. Full days drop the first and last day -> 8 days.
    res = analyse(series([10, 10, 10, 10, 10, -5, 10, 10, 10, 10]))
    assert res["full_days"] == 8
    assert res["green_days"] == 7
    assert res["longest_green_streak"]["len"] == 4  # indices 1..4 (index 0 is a part day, 5 is red)
    assert res["longest_green_streak"]["from"] == "2026-01-02"
    assert res["lifetime_economic_pnl"] == 85.0  # 9 * 10 - 5


def test_streak_can_be_cut_at_a_date():
    res = analyse(series([10] * 10), streak_until="2026-01-05")
    assert res["longest_green_streak"]["to"] == "2026-01-05"
    assert res["longest_green_streak"]["len"] == 4  # 2026-01-02..05, first day is a part day


def test_gap_of_14_days_starts_a_new_run():
    pts = series([10] * 5)
    later = series([10] * 5)
    for p in later:
        p["timestamp"] += 30 * DAY
        p["economic_pnl"] += pts[-1]["economic_pnl"]
        p["volume_usdc"] += pts[-1]["volume_usdc"]
        p["trade_count"] += pts[-1]["trade_count"]
    res = analyse(pts + later)
    assert res["n_runs"] == 2
