#!/usr/bin/env python3
"""状況ごとの勝率の判断に、株価以外の情報（信用・VIX・失業保険・サームルール・市場の広がり）を足す（2026-12-04 ユーザーの指示「全て検証して」の検証2）

tools/situation_winrate.py（株価だけの状況）に、次の情報を足して、同じ順送り（後知恵なし）で確かめる。
発表の遅れを入れて、その日に分かっていた値だけを使う:
- 信用の広がり: 社債（Baa）と10年国債の利回りの差（FRED BAA10Y、日ごと）。前の日の値を使う。水準と20日の変化
  （ハイイールド債の差 BAMLH0A0HYM2 は FRED が直近3年しか出さないので、長い順送りに使えない）
- VIX: その日の終値
- 失業保険の新規申請（FRED ICSA、週ごと）: 4週平均が、前の半年の4週平均の最低から何%増えたか。週の終わりの5日後に分かる扱い
- サームルール（FRED SAHMREALTIME、月ごと）: 月の初めの日付から36日後に分かる扱い
- 市場の広がり: 50日線より上の銘柄の割合（バックテストの株価。2013年より前は long/era1999 の株価）

成績は 2015-01-02 から（ユーザーの指示 2026-12-04「検証は2015年以降で良いと思う。古すぎても当てにならない」）。
勝率を数える過去は「全部の過去」と「2008年〜」の2通り。

使い方: python3 tools/situation_macro.py [--out FILE] [--syms ^SOX,^NDX,^GSPC]
  先に python3 tools/backtest_cache.py restore
数値はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。採用はユーザーが決める。
"""
import argparse
import bisect
import csv
import datetime as dt
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import situation_winrate as sw   # noqa: E402

LDIR = sw.LDIR
ROOT = os.path.expanduser("~/.cache/stock_backtest")
EVAL = "2015-01-02"
SPANS = [("2015〜2021年", "2015-01-02", "2021-12-31"), ("2022年〜", "2022-01-01", "2099-12-31")]
DOWN = [("2015〜16年", "2015-07-20", "2016-02-11"), ("2018年末", "2018-10-01", "2018-12-24"), ("コロナ", "2020-02-19", "2020-03-23"),
        ("2022年", "2022-01-03", "2022-10-13"), ("2024年夏", "2024-07-10", "2024-08-07"), ("2025年春", "2025-02-19", "2025-04-08"),
        ("今回", "2026-10-01", "2026-11-20")]


def fred(name):
    out = []
    for r in csv.reader(open(os.path.join(LDIR, name + ".csv"))):
        if len(r) < 2 or r[0].startswith("observation"):
            continue
        try:
            out.append((r[0], float(r[1])))
        except ValueError:
            continue
    return out


def asof(series, D, lag_days=0, lag_rows=0):
    """series [(日, 値)] を、D の各日に「分かっていた最新の値」にそろえる。lag_days: 日付から何日後に分かるか、lag_rows: 何行前の値を使うか"""
    ds = [(dt.date.fromisoformat(d) + dt.timedelta(days=lag_days)).isoformat() for d, _ in series]
    vs = [v for _, v in series]
    out = np.full(len(D), np.nan)
    for i, d in enumerate(D):
        k = bisect.bisect_right(ds, d) - 1 - lag_rows
        if k >= 0:
            out[i] = vs[k]
    return out


def breadth(D):
    """50日線より上の銘柄の割合（2013年〜はバックテストの株価、それより前は era1999 の株価）"""
    cache = os.path.join(ROOT, "results", "breadth50.json")
    if os.path.exists(cache):
        m = json.load(open(cache))
        if m.get("_last", "") >= D[-1]:
            return np.array([m.get(d, np.nan) if m.get(d) is not None else np.nan for d in D], float)
    up, tot = {}, {}
    for pdir, lo, hi in ((os.path.join(ROOT, "long", "era1999", "prices"), "0000", "2012-12-31"), (os.path.join(ROOT, "prices"), "2013-01-01", "9999")):
        for f in os.listdir(pdir):
            if not f.endswith(".json"):
                continue
            try:
                rows = json.load(open(os.path.join(pdir, f)))
            except Exception:
                continue
            if not rows or not isinstance(rows[0], list):
                continue
            c = np.array([(r[6] if len(r) > 6 and r[6] else r[4]) or np.nan for r in rows], float)
            if len(c) < 60:
                continue
            m50 = sw_sma(c, 50)
            for r, cc, mm in zip(rows, c, m50):
                d = r[0]
                if d < lo or d > hi or np.isnan(mm) or np.isnan(cc):
                    continue
                tot[d] = tot.get(d, 0) + 1
                up[d] = up.get(d, 0) + (cc > mm)
    m = {d: up[d] / tot[d] for d in tot if tot[d] >= 100}
    m["_last"] = max(k for k in m if not k.startswith("_"))
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    json.dump(m, open(cache, "w"))
    return np.array([m.get(d, np.nan) for d in D], float)


def sw_sma(a, n):
    out = np.full(len(a), np.nan)
    if len(a) < n:
        return out
    cs = np.concatenate([[0.0], np.cumsum(np.nan_to_num(a))])
    out[n - 1:] = (cs[n:] - cs[:-n]) / n
    return out


def macro(D):
    baa = fred("BAA10Y")
    cr = asof(baa, D, lag_rows=1)
    cr20 = np.full(len(D), np.nan)
    cr20[20:] = cr[20:] - cr[:-20]
    vx = {r[0]: r[4] for r in json.load(open(os.path.join(LDIR, "^VIX_full.json"))) if r[4]}
    vix = np.array([vx.get(d, np.nan) for d in D], float)
    for i in range(1, len(vix)):
        if np.isnan(vix[i]):
            vix[i] = vix[i - 1]
    ic = fred("ICSA")
    v = np.array([x for _, x in ic], float)
    a4 = np.full(len(v), np.nan)
    a4[3:] = (v[3:] + v[2:-1] + v[1:-2] + v[:-3]) / 4
    rise = np.full(len(v), np.nan)
    for k in range(29, len(v)):
        rise[k] = a4[k] / np.nanmin(a4[k - 26:k]) - 1
    cl = asof([(d, x) for (d, _), x in zip(ic, rise)], D, lag_days=5)
    sahm = asof(fred("SAHMREALTIME"), D, lag_days=36)
    br = breadth(D)
    F = {"CR": np.digitize(cr, [2.0, 2.5, 3.0]), "CRC": np.digitize(cr20, [-0.15, 0.15]), "VIX": np.digitize(vix, [15, 20, 30]),
         "CL": np.digitize(cl, [0.05, 0.15]), "SAHM": np.digitize(sahm, [0.3, 0.5]), "BR": np.digitize(br, [0.3, 0.5, 0.7])}
    bad = {k: np.isnan(x) for k, x in (("CR", cr), ("CRC", cr20), ("VIX", vix), ("CL", cl), ("SAHM", sahm), ("BR", br))}
    X = np.vstack([cr, cr20, vix / 100, cl, sahm, br]).T
    raw = {"cr": cr, "cr20": cr20, "vix": vix, "cl": cl, "sahm": sahm, "br": br}
    return F, bad, X, raw


DEFS = [("（株価だけ）50日線", ["T50"]), ("（株価だけ）50日線×高値からの下げ", ["T50", "DD"]), ("（株価だけ）似た日100日", "knn_p"),
        ("信用の広がりの水準", ["CR"]), ("信用の広がりの20日の変化", ["CRC"]), ("VIX", ["VIX"]), ("失業保険の申請の増え方", ["CL"]),
        ("サームルール", ["SAHM"]), ("50日線より上の銘柄の割合", ["BR"]), ("50日線×信用の変化", ["T50", "CRC"]), ("50日線×VIX", ["T50", "VIX"]),
        ("50日線×銘柄の割合", ["T50", "BR"]), ("高値からの下げ×信用の水準", ["DD", "CR"]), ("50日線×信用の変化×VIX", ["T50", "CRC", "VIX"]),
        ("50日線×銘柄の割合×信用の変化", ["T50", "BR", "CRC"]), ("50日線×失業保険×サームルール", ["T50", "CL", "SAHM"]),
        ("似た日100日（株価6つ＋株価以外6つ）", "knn_m")]
MODES = ["高い方", "55%", "60%"]


def simulate(D, O, F, bad, X, irx, dfn, H, mode, r, learn_from):
    n = len(O)
    i0 = next(i for i, d in enumerate(D) if d >= EVAL)
    knn = isinstance(dfn, str)
    keys = None if knn else [None if any(bad.get(k, np.zeros(n, bool))[i] for k in dfn) else tuple(int(F[k][i]) for k in dfn) for i in range(n)]
    lf = next(i for i, d in enumerate(D) if d >= learn_from)
    acc = {}
    added = max(sw.WARM, lf) - 1
    eq, pos, curve, dec = 1.0, 0, [], []
    i = i0
    while i + 1 < n:
        while added + 1 + 1 + H <= i:
            added += 1
            if not np.isnan(r[added]) and keys is not None and keys[added] is not None:
                acc.setdefault(keys[added], []).append(r[added])
        if knn:
            lo_, hi_ = max(sw.WARM, lf), i - 1 - H
            want = 0
            if hi_ - lo_ >= 100 and not np.isnan(X[i]).any():
                Xp = X[lo_:hi_ + 1]
                ok = ~np.isnan(Xp).any(axis=1) & ~np.isnan(r[lo_:hi_ + 1])
                Xp, rp = Xp[ok], r[lo_:hi_ + 1][ok]
                if len(rp) > 100:
                    sd = Xp.std(axis=0)
                    sd[sd == 0] = 1
                    dist = (((Xp - X[i]) / sd) ** 2).sum(axis=1)
                    want = sw.decide(*sw.stats_of(rp[np.argpartition(dist, 100)[:100]]), mode)
        else:
            want = sw.decide(*sw.stats_of(np.array(acc.get(keys[i], []) if keys[i] is not None else [])), mode)
        if want != pos:
            eq *= 1 - sw.COST * abs(want - pos)
            pos = want
        dec.append((D[i], pos, r[i] if not np.isnan(r[i]) else None))
        for t in range(i + 1, min(i + 1 + H, n - 1)):
            rr = O[t + 1] / O[t] - 1
            eq *= 1 + pos * rr + (irx.get(D[t], 0.0) if pos <= 0 else 0.0) - (sw.BORROW if pos < 0 else 0.0)
            curve.append((D[t + 1], eq))
        i += H
    return curve, dec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--syms", default="^SOX,^NDX,^GSPC")
    a = ap.parse_args()
    irx = {r[0]: r[4] / 100 / 252 for r in json.load(open(os.path.join(LDIR, "^IRX_full.json"))) if r[4]}
    sw.START = EVAL
    out = []
    w = out.append
    w(f"成績は {EVAL}〜。片道0.1%・空売りの貸株料 年1%・現金と空売りの間は短期国債の利息。期間の列は年率（その期間の最大下落率）、下げの列は損益。\n")
    for sym in a.syms.split(","):
        D, O, C = sw.load(sym)
        Fp, Xp, rawp = sw.features(C)
        Fm, bad, Xm, rawm = macro(D)
        F = {**Fp, **Fm}
        for k in Fp:
            bad[k] = np.zeros(len(D), bool)
        Xall = np.hstack([Xp, Xm])
        name = {"^SOX": "SOX（半導体指数）", "^NDX": "NASDAQ100", "^GSPC": "S&P500"}.get(sym, sym)
        bh = sw.bh_curve(D, O, irx, 1)
        rows = []

        def summ(label, cv, dec=None):
            full = sw.pstats(cv, EVAL, "2099-12-31")
            sp = [sw.pstats(cv, lo, hi) for _, lo, hi in SPANS]
            dn = [sw.pstats(cv, lo, hi) for _, lo, hi in DOWN]
            mix = ""
            if dec:
                nl = sum(1 for _, p, _ in dec if p > 0)
                ns = sum(1 for _, p, _ in dec if p < 0)
                mix = f"買い{nl * 100 // len(dec)}%・空売り{ns * 100 // len(dec)}%"
            rows.append((label, full, sp, dn, mix))
        summ("参考: 持ちっぱなし（買い）", bh)
        for lf, lfl in (("1990-01-01", "全部の過去"), ("2008-01-01", "2008年〜")):
            for H in (5, 10, 20):
                r = sw.outcomes(O, H)
                for mode in MODES:
                    for dname, dfn in DEFS:
                        X = Xp if dfn == "knn_p" else Xall
                        cv, dec = simulate(D, O, F, bad, X, irx, dfn if not isinstance(dfn, str) else "knn", H, mode, r, lf)
                        summ(f"{H}日・{mode}・{dname}・数える過去: {lfl}", cv, dec)
                print(sym, lfl, "完了", file=sys.stderr)
        b = rows[0]

        def f_(x):
            return "-" if not x or x[2] is None else f"{x[2] * 100:+.1f}%（{x[1] * 100:.0f}%）"

        def t_(x):
            return "-" if not x else f"{x[0] * 100:+.0f}%"
        good = [x for x in rows[1:] if x[1] and x[1][2] is not None and x[1][2] > b[1][2] and x[1][1] < b[1][1]
                and all(s and s[2] is not None and bs[2] is not None and s[2] > bs[2] for s, bs in zip(x[2], b[2]))]
        good_m = [x for x in good if "株価だけ" not in x[0]]
        w(f"## {name}\n")
        w(f"- 持ちっぱなし: 年率 {b[1][2] * 100:+.1f}%・最大下落率 {b[1][1] * 100:.0f}%")
        w(f"- **2015〜2021年・2022年〜の両方で年率が持ちっぱなしより高く、通しの最大下落率も小さい形: {len(good)}通り / {len(rows) - 1}通り"
          f"（そのうち株価以外の情報を使う形 {len(good_m)}通り）**")
        for x in sorted(good, key=lambda x: -x[1][2])[:15]:
            w(f"  - {x[0]}: 年率 {x[1][2] * 100:+.1f}%・最大下落率 {x[1][1] * 100:.0f}%・今回 {t_(x[3][-1])}")
        pos_now = [x for x in rows[1:] if x[3][-1] and x[3][-1][0] > 0]
        w(f"- 今回（2026-10-01〜11-20）にプラスだった形: {len(pos_now)}通り\n")
        w("| 形 | 通しの年率（最大下落率） | " + " | ".join(p[0] for p in SPANS) + " | " + " | ".join(p[0] for p in DOWN) + " | 買い・空売りの割合 |")
        w("|---|" + "---|" * (1 + len(SPANS) + len(DOWN) + 1))
        for lab, full, sp, dn, mix in rows:
            w(f"| {lab} | {f_(full)} | " + " | ".join(f_(x) for x in sp) + " | " + " | ".join(t_(x) for x in dn) + f" | {mix} |")
        w("")
    text = "\n".join(out) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    print(text[:3000])


if __name__ == "__main__":
    main()
