#!/usr/bin/env python3
"""V11 の点検: 実際の個別株2倍ETFの、上げの日・下げの日の倍率を測る（2026-12-09 ユーザーの指示「検証できてない案件は全て検証して」）

V11 の案（Barron's の TSLL の記事）は「上げの日は×1.91、下げの日は×2.12」。新分析ツールのバックテストは、2倍ETFを
「元の株の毎日の値動きの2倍 − 実際のETFで測った年の目減り（新分析ツール/2倍ETFの対応表.json の drag）」で計算している。
実際のETFで上げの日・下げの日の倍率を測り、目減りの中にその差がもう入っているか（V11 の非対称を重ねると二重に数えるか）を確かめる。

データ: Yahoo の日足（調整後の終値）。ETF は上場の日から。キャッシュ（~/.cache/stock_backtest/long/etf2x/）になければ取って置き、あれば使う。
使い方: python3 tools/etf2x_updown.py [--out ファイル]
"""
import argparse
import datetime as dt
import json
import os
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backtest_lib as bl
from backtest_lib import DEFAULT_CACHE, load_prices

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(DEFAULT_CACHE, "long", "etf2x")


def series(path):
    rows = json.load(open(path))
    return {r[0]: r[6] for r in rows}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    a = ap.parse_args()
    os.makedirs(DIR, exist_ok=True)
    tab = json.load(open(os.path.join(HERE, "新分析ツール", "2倍ETFの対応表.json"), encoding="utf-8"))
    L = []
    w = L.append
    w(f"# V11 の点検: 実際の個別株2倍ETFの、上げの日・下げの日の倍率（{dt.date.today()}）\n")
    w("倍率＝その種類の日のETFの上昇率の合計÷元の株の上昇率の合計（調整後の終値、終値から終値）。"
      "「2倍との年の差」＝ETFの実際の増え方÷「元の株の毎日の値動きの2倍」を毎日つないだ増え方（年率）。"
      "「仮に非対称を入れた年の差」＝元の株の上げの日×1.91・下げの日×2.12 を毎日つないだ増え方÷2倍の増え方（同じ期間、費用なし）。\n")
    w("| 元の株 | 2倍ETF | 日数 | 上げの日の倍率 | 下げの日の倍率 | 回帰の傾き | 2倍との年の差（実際） | 対応表の目減り | 仮に×1.91・×2.12を入れた年の差 |")
    w("|---|---|---|---|---|---|---|---|---|")
    res = []
    miss = []
    for u, x in tab.items():
        if not isinstance(x, dict) or "etf" not in x or "drag" not in x:
            continue
        e = x["etf"]
        p = os.path.join(DIR, f"{e}.json")
        if not os.path.exists(p) and not bl.fetch_one(e, p):
            miss.append(e)
            continue
        try:
            s = load_prices(DEFAULT_CACHE, u)
        except Exception:
            miss.append(u)
            continue
        if not s:
            miss.append(u)
            continue
        da = dict(zip(s["date"], s["c"]))
        db = series(p)
        ds = sorted(d for d in db if d in da)
        us, ue, dn_s, dn_e = [], [], [], []
        te = t2 = ta = 1.0
        xs, ys = [], []
        for i in range(1, len(ds)):
            rs = da[ds[i]] / da[ds[i - 1]] - 1
            re_ = db[ds[i]] / db[ds[i - 1]] - 1
            if abs(rs) > 0.6 or abs(re_) > 0.95:   # 分割の調整漏れ
                continue
            if rs > 0:
                us.append(rs)
                ue.append(re_)
            elif rs < 0:
                dn_s.append(rs)
                dn_e.append(re_)
            te *= 1 + re_
            t2 *= 1 + 2 * rs
            ta *= 1 + (1.91 if rs > 0 else 2.12) * rs
            xs.append(rs)
            ys.append(re_)
        n = len(xs)
        if n < 60:
            miss.append(e)
            continue
        mx, my = st.mean(xs), st.mean(ys)
        beta = sum((a_ - mx) * (b_ - my) for a_, b_ in zip(xs, ys)) / sum((a_ - mx) ** 2 for a_ in xs)
        yrs = n / 252
        r = dict(u=u, e=e, n=n, up=sum(ue) / sum(us), dn=sum(dn_e) / sum(dn_s), beta=beta,
                 gap=(te / t2) ** (1 / yrs) - 1, drag=x["drag"], asym=(ta / t2) ** (1 / yrs) - 1)
        res.append(r)
        w(f"| {u} | {e} | {n} | {r['up']:.2f} | {r['dn']:.2f} | {beta:.2f} | {r['gap'] * 100:+.1f}% | {r['drag'] * 100:+.1f}% | {r['asym'] * 100:+.1f}% |")
    if res:
        w(f"| **中央値**（{len(res)}本） | | {st.median(r['n'] for r in res):.0f} | {st.median(r['up'] for r in res):.2f} | {st.median(r['dn'] for r in res):.2f} | "
          f"{st.median(r['beta'] for r in res):.2f} | {st.median(r['gap'] for r in res) * 100:+.1f}% | {st.median(r['drag'] for r in res) * 100:+.1f}% | "
          f"{st.median(r['asym'] for r in res) * 100:+.1f}% |")
    if miss:
        w(f"\n- 株価が取れなかった: {'、'.join(miss)}")
    os.makedirs(os.path.join(DEFAULT_CACHE, "results"), exist_ok=True)
    json.dump({r["u"]: r for r in res}, open(os.path.join(DEFAULT_CACHE, "results", "etf2x_updown.json"), "w"))   # V11 の厳しめの点検（opt2_nideas の v11f）で使う
    txt = "\n".join(L)
    if a.out:
        open(a.out, "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
