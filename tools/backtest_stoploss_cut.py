"""10/16 の tools/backtest_stoploss.py を、株価を BT_CUT の日までに切って動かす（2026-12-19、ユーザーの指示「検証して」）。
使い方: BT_FIXED=1 BT_CUT=2026-10-15 python3 tools/backtest_stoploss_cut.py run --out FILE
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backtest_lib as _bl  # noqa: E402

CUT = os.environ["BT_CUT"]
_orig = _bl.load_prices


def load_cut(cache, sym):
    d = _orig(cache, sym)
    if d is None:
        return None
    n = sum(1 for x in d["date"] if x <= CUT)
    return {k: v[:n] for k, v in d.items()}


_bl.load_prices = load_cut
import backtest_stoploss  # noqa: E402

backtest_stoploss.main()
