#!/usr/bin/env python3
"""状況ごとの勝率で、買い・空売り・様子見を決める（2026-12-03 ユーザーの指示）

ユーザーの指示: 「もっと柔軟に臨機応変に、この時はこの方が勝率が高いから買いまたは空売りを判断して」
「全く検証内容が少なく、年率や下落率が改善されてないのに何故ルールに採用しようとするのですか？」

しくみ（後知恵なし。その日までに結果が分かっている過去の日だけを使う順送りの計算）:
1. 毎日の引けで「状況」を数える: 50日線・200日線の位置と向き、60日の高値からの下げ、RSI(14)、5日の値動き、値動きの大きさ（20日）
2. 状況の分け方（13通り）ごとに、今日と同じ状況だった過去の日を集め、その後 H 日（1・5・10・20）の値動きで
   「買いの勝率」（往復0.2%を超えて上がった割合）と「空売りの勝率」（0.2%を超えて下がった割合）を出す
   （「似た日」は、6つの数値が今日に一番近い過去の100日。数値の大きさは、その日までの過去の散らばりでそろえる）
3. 決め方（3通り）:
   「高い方」＝買いと空売りの勝率の高い方に必ず入る
   「55%」「60%」＝勝率がその値以上で、平均の値動きも同じ向きのときだけ入る。どちらもなければ様子見（現金）
   過去の同じ状況が30日未満なら様子見
4. 次の日の寄り付きで入り、H 日後の寄り付きで決め直す。片道0.1%、空売りの貸株料 年1%、現金は短期国債の利息

使い方: python3 tools/situation_winrate.py [--out FILE] [--now-only] [--extra SYM=CSV ...]
  株価は ~/.cache/stock_backtest/long/index/<指数>_full.json（先に python3 tools/backtest_cache.py restore）
  --extra ^SOX=/path.csv で、データより新しい日の行（date,open,high,low,close）を足して今の状況を出す
数値はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。採用はユーザーが決める。
"""
import argparse
import json
import os
import statistics as st

import numpy as np

LDIR = os.path.expanduser("~/.cache/stock_backtest/long/index")
COST, BORROW = 0.001, 0.01 / 252
START, END = "2000-01-03", "2099-12-31"
HALVES = [("2000〜2014年", "2000-01-03", "2014-12-31"), ("2015〜2026年", "2015-01-02", "2099-12-31")]
DOWN = [("ITバブルの崩壊", "2000-03-10", "2002-10-09"), ("金融危機", "2007-10-09", "2009-03-09"), ("2011年夏", "2011-07-07", "2011-10-03"),
        ("2015〜16年", "2015-07-20", "2016-02-11"), ("2018年末", "2018-10-01", "2018-12-24"), ("コロナ", "2020-02-19", "2020-03-23"),
        ("2022年", "2022-01-03", "2022-10-13"), ("2024年夏", "2024-07-10", "2024-08-07"), ("2025年春", "2025-02-19", "2025-04-08"),
        ("今回", "2026-10-01", "2026-11-20")]
UP = [("2003〜07年", "2003-03-12", "2007-10-09"), ("2009〜11年", "2009-03-09", "2011-07-07"), ("2016〜18年", "2016-02-11", "2018-10-01"),
      ("2020〜21年", "2020-03-23", "2021-12-31"), ("2023〜24年", "2023-01-03", "2024-07-09")]


def load(sym, extra=None):
    rows = [r for r in json.load(open(os.path.join(LDIR, sym + "_full.json"))) if r[4]]
    D = [r[0] for r in rows]
    O = [r[1] or r[4] for r in rows]
    C = [r[4] for r in rows]
    if extra:
        for line in open(extra):
            f = line.strip().split(",")
            if len(f) >= 5 and f[0] > D[-1]:
                D.append(f[0])
                O.append(float(f[1]))
                C.append(float(f[4]))
    return D, np.array(O, float), np.array(C, float)


def features(C):
    n = len(C)
    cs = np.concatenate([[0], np.cumsum(C)])

    def ma(k):
        out = np.full(n, np.nan)
        out[k - 1:] = (cs[k:] - cs[:-k]) / k
        return out
    m50, m200 = ma(50), ma(200)
    sl50 = np.full(n, np.nan)
    sl50[10:] = m50[10:] / m50[:-10] - 1
    sl200 = np.full(n, np.nan)
    sl200[20:] = m200[20:] / m200[:-20] - 1
    hi60 = np.array([C[max(0, i - 59):i + 1].max() for i in range(n)])
    dd60 = C / hi60 - 1
    r1 = np.zeros(n)
    r1[1:] = C[1:] / C[:-1] - 1
    g = np.where(r1 > 0, r1, 0.0)
    l_ = np.where(r1 < 0, -r1, 0.0)
    rsi = np.full(n, np.nan)
    ag, al = g[1:15].mean(), l_[1:15].mean()
    for i in range(15, n):
        ag = (ag * 13 + g[i]) / 14
        al = (al * 13 + l_[i]) / 14
        rsi[i] = 100 - 100 / (1 + ag / al) if al > 0 else 100.0
    ret5 = np.full(n, np.nan)
    ret5[5:] = C[5:] / C[:-5] - 1
    vol20 = np.full(n, np.nan)
    for i in range(20, n):
        vol20[i] = r1[i - 19:i + 1].std()
    volr = np.full(n, np.nan)
    for i in range(270, n):
        volr[i] = vol20[i] / np.nanmedian(vol20[i - 249:i + 1])
    F = {"T50": (C > m50) * 2 + (sl50 > 0), "T200": (C > m200) * 2 + (sl200 > 0),
         "DD": np.digitize(dd60, [-0.30, -0.20, -0.10, -0.05]), "RSI": np.digitize(rsi, [30, 45, 55, 70]),
         "R5": np.digitize(ret5, [-0.08, -0.03, 0.03, 0.08]), "VOL": np.digitize(volr, [0.8, 1.25])}
    X = np.vstack([C / m50 - 1, C / m200 - 1, dd60, rsi / 100, ret5, volr]).T   # 似た日に使う6つの数値
    raw = {"dist50": C / m50 - 1, "sl50": sl50, "dist200": C / m200 - 1, "sl200": sl200, "dd60": dd60, "rsi": rsi, "ret5": ret5, "volr": volr}
    return F, X, raw


DEFS = [("50日線の位置と向き", ["T50"]), ("200日線の位置と向き", ["T200"]), ("60日の高値からの下げ", ["DD"]), ("RSI(14)", ["RSI"]),
        ("5日の値動き", ["R5"]), ("50日線×高値からの下げ", ["T50", "DD"]), ("50日線×RSI", ["T50", "RSI"]), ("50日線×5日の値動き", ["T50", "R5"]),
        ("200日線×高値からの下げ", ["T200", "DD"]), ("50日線×200日線", ["T50", "T200"]), ("高値からの下げ×RSI", ["DD", "RSI"]),
        ("50日線×高値からの下げ×値動きの大きさ", ["T50", "DD", "VOL"]), ("似た日100日（6つの数値が近い日）", "knn")]
MODES = ["高い方", "55%", "60%"]
WARM = 270


def state_keys(F, keys, n):
    return [tuple(int(F[k][i]) for k in keys) for i in range(n)]


def outcomes(O, H):
    n = len(O)
    r = np.full(n, np.nan)
    for j in range(n - 1 - H):
        r[j] = O[j + 1 + H] / O[j + 1] - 1
    return r


def stats_of(rs):
    n = len(rs)
    if n == 0:
        return 0, 0.0, 0.0, 0.0
    return n, float((rs > 2 * COST).mean()), float((rs < -2 * COST).mean()), float(rs.mean())


def decide(n, wl, ws, m, mode):
    if n < 30:
        return 0
    if mode == "高い方":
        return 1 if wl >= ws else -1
    th = 0.55 if mode == "55%" else 0.60
    if wl >= th and m > 0:
        return 1
    if ws >= th and m < 0:
        return -1
    return 0


def simulate(D, O, F, X, irx, dfn, H, mode, r):
    """順送り: 決める日 i は、j+1+H <= i の過去の日だけを使う。戻り値: 資金の列 [(日, 資金)]、決めた記録 [(日, 向き, その後の値動き)]"""
    n = len(O)
    i0 = next(i for i, d in enumerate(D) if d >= START)
    keys = None if dfn == "knn" else state_keys(F, dfn, n)
    acc = {}
    added = WARM - 1
    eq, pos, curve, dec = 1.0, 0, [], []
    i = i0
    while i + 1 < n:
        while added + 1 + 1 + H <= i:   # 結果が分かった日を足す
            added += 1
            if added >= WARM and not np.isnan(r[added]) and keys is not None:
                acc.setdefault(keys[added], []).append(r[added])
        if dfn == "knn":
            lo_ = WARM
            hi_ = i - 1 - H
            if hi_ - lo_ >= 100:
                Xp = X[lo_:hi_ + 1]
                ok = ~np.isnan(Xp).any(axis=1) & ~np.isnan(r[lo_:hi_ + 1])
                Xp, rp = Xp[ok], r[lo_:hi_ + 1][ok]
                sd = Xp.std(axis=0)
                sd[sd == 0] = 1
                x = X[i]
                if np.isnan(x).any():
                    want = 0
                else:
                    dist = (((Xp - x) / sd) ** 2).sum(axis=1)
                    near = np.argpartition(dist, 100)[:100]
                    want = decide(*stats_of(rp[near]), mode)
            else:
                want = 0
        else:
            rs = np.array(acc.get(keys[i], []))
            want = decide(*stats_of(rs), mode)
        if want != pos:
            eq *= 1 - COST * abs(want - pos)
            pos = want
        dec.append((D[i], pos, r[i] if not np.isnan(r[i]) else None))
        for t in range(i + 1, min(i + 1 + H, n - 1)):
            rr = O[t + 1] / O[t] - 1
            eq *= 1 + pos * rr + (irx.get(D[t], 0.0) if pos <= 0 else 0.0) - (BORROW if pos < 0 else 0.0)
            curve.append((D[t + 1], eq))
        i += H
    return curve, dec


def pstats(curve, lo, hi):
    c = [(d, e) for d, e in curve if lo <= d <= hi]
    if len(c) < 2:
        return None
    b = c[0][1]
    pk, mdd = b, 0.0
    for _, e in c:
        pk = max(pk, e)
        mdd = max(mdd, 1 - e / pk)
    import datetime as dt
    yrs = (dt.date.fromisoformat(c[-1][0]) - dt.date.fromisoformat(c[0][0])).days / 365.25
    cagr = (c[-1][1] / b) ** (1 / yrs) - 1 if yrs >= 1 and c[-1][1] > 0 else None
    return c[-1][1] / b - 1, mdd, cagr


def bh_curve(D, O, irx, sign=1):
    i0 = next(i for i, d in enumerate(D) if d >= START)
    eq, cv = 1.0 - COST, []
    for t in range(i0 + 1, len(O) - 1):
        rr = O[t + 1] / O[t] - 1
        eq *= 1 + sign * rr + (irx.get(D[t], 0.0) if sign < 0 else 0.0) - (BORROW if sign < 0 else 0.0)
        cv.append((D[t + 1], eq))
    return cv


def now_table(D, O, F, X, raw, H_list):
    """最新日の状況と、状況の分け方ごとの過去の勝率（結果が分かっている過去の日すべて）"""
    n = len(O)
    i = n - 1
    L = [f"### 最新日 {D[i]} の状況（{D[i]} の引けまで）\n"]
    v = raw
    L.append(f"- 終値と50日線の差 {v['dist50'][i] * 100:+.1f}%（50日線の向き: 10日前比 {v['sl50'][i] * 100:+.1f}%）、200日線との差 {v['dist200'][i] * 100:+.1f}%"
             f"（20日前比 {v['sl200'][i] * 100:+.1f}%）、60日の高値から {v['dd60'][i] * 100:+.1f}%、RSI(14) {v['rsi'][i]:.0f}、5日の値動き {v['ret5'][i] * 100:+.1f}%、"
             f"値動きの大きさ（1年の中央値との比）{v['volr'][i]:.2f}\n")
    L.append("| 状況の分け方 | " + " | ".join(f"{H}日後: 件数・買いの勝率・空売りの勝率・平均" for H in H_list) + " |")
    L.append("|---|" + "---|" * len(H_list))
    for name, dfn in DEFS:
        cells = []
        for H in H_list:
            r = outcomes(O, H)
            if dfn == "knn":
                lo_, hi_ = WARM, i - 1 - H
                Xp = X[lo_:hi_ + 1]
                ok = ~np.isnan(Xp).any(axis=1) & ~np.isnan(r[lo_:hi_ + 1])
                Xp, rp = Xp[ok], r[lo_:hi_ + 1][ok]
                sd = Xp.std(axis=0)
                sd[sd == 0] = 1
                dist = (((Xp - X[i]) / sd) ** 2).sum(axis=1)
                rs = rp[np.argpartition(dist, 100)[:100]]
            else:
                keys = state_keys(F, dfn, n)
                rs = np.array([r[j] for j in range(WARM, i - H) if keys[j] == keys[i] and not np.isnan(r[j])])
            nn, wl, ws, m = stats_of(rs)
            cells.append(f"{nn}件・{wl * 100:.0f}%・{ws * 100:.0f}%・{m * 100:+.1f}%" if nn else "なし")
        L.append(f"| {name} | " + " | ".join(cells) + " |")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--now-only", action="store_true")
    ap.add_argument("--extra", action="append", default=[])
    ap.add_argument("--syms", default="^SOX,^NDX,^GSPC")
    a = ap.parse_args()
    extra = dict(x.split("=", 1) for x in a.extra)
    irx = {r[0]: r[4] / 100 / 252 for r in json.load(open(os.path.join(LDIR, "^IRX_full.json"))) if r[4]}
    out = []
    w = out.append
    HS = [1, 5, 10, 20]
    for sym in a.syms.split(","):
        D, O, C = load(sym, extra.get(sym))
        F, X, raw = features(C)
        name = {"^SOX": "SOX（半導体指数）", "^NDX": "NASDAQ100", "^GSPC": "S&P500"}.get(sym, sym)
        w(f"## {name}\n")
        w(now_table(D, O, F, X, raw, [5, 10, 20]))
        if a.now_only:
            continue
        bh, sh = bh_curve(D, O, irx, 1), bh_curve(D, O, irx, -1)
        rows = []

        def summarize(label, cv, dec=None):
            full = pstats(cv, START, END)
            hv = [pstats(cv, lo, hi) for _, lo, hi in HALVES]
            dn = [pstats(cv, lo, hi) for _, lo, hi in DOWN]
            up = [pstats(cv, lo, hi) for _, lo, hi in UP]
            mix = ""
            wr = ""
            if dec:
                nl = sum(1 for _, p, _ in dec if p > 0)
                ns = sum(1 for _, p, _ in dec if p < 0)
                mix = f"買い{nl * 100 // len(dec)}%・空売り{ns * 100 // len(dec)}%"
                hit = [(p > 0 and x > 0) or (p < 0 and x < 0) for _, p, x in dec if p != 0 and x is not None]
                wr = f"{sum(hit) * 100 // len(hit)}%" if hit else "-"
            rows.append((label, full, hv, dn, up, mix, wr))
        summarize("参考: 持ちっぱなし（買い）", bh)
        summarize("参考: いつも空売り", sh)
        for H in HS:
            r = outcomes(O, H)
            for mode in MODES:
                for dname, dfn in DEFS:
                    cv, dec = simulate(D, O, F, X, irx, dfn, H, mode, r)
                    summarize(f"{H}日・{mode}・{dname}", cv, dec)
        bfull, bh1, bh2 = rows[0][1], rows[0][2][0], rows[0][2][1]

        def f_(x, k=2):
            return "-" if not x or x[k] is None else f"{x[k] * 100:+.1f}%"

        def t_(x):
            return "-" if not x else f"{x[0] * 100:+.0f}%"
        good = [x for x in rows[2:] if x[2][0] and x[2][1] and x[2][0][2] is not None and x[2][1][2] is not None and bh1[2] is not None
                and x[2][0][2] > bh1[2] and x[2][1][2] > bh2[2] and x[1][1] < bfull[1]]
        w(f"### 順送りの検証（{START}〜。{len(rows) - 2}通り）\n")
        w(f"- 持ちっぱなし: 年率 {f_(bfull)}・最大下落率 {bfull[1] * 100:.0f}%（2000〜2014年 {f_(bh1)}、2015〜2026年 {f_(bh2)}）")
        w(f"- **前半・後半の両方で持ちっぱなしより年率が高く、最大下落率も小さい形: {len(good)}通り / {len(rows) - 2}通り**"
          + ("（" + "、".join(x[0] for x in good[:12]) + (" ほか" if len(good) > 12 else "") + "）" if good else ""))
        pos_now = [x for x in rows[2:] if x[3][-1] and x[3][-1][0] > 0]
        w(f"- 今回（2026-10-01〜11-20）にプラスだった形: {len(pos_now)}通り。そのうち前半・後半の両方で持ちっぱなしより年率が高い形: "
          f"{sum(1 for x in pos_now if x in good)}通り\n")
        w("| 形 | 年率 | 最大下落率 | 2000〜14年 | 2015〜26年 | " + " | ".join(p[0] for p in DOWN) + " | " + " | ".join(p[0] for p in UP)
          + " | 買い・空売りの割合 | 入った時の勝率 |")
        w("|---|" + "---|" * (4 + len(DOWN) + len(UP) + 2))
        for lab, full, hv, dn, up, mix, wr in rows:
            w(f"| {lab} | {f_(full)} | {full[1] * 100:.0f}% | {f_(hv[0])} | {f_(hv[1])} | " + " | ".join(t_(x) for x in dn) + " | "
              + " | ".join(t_(x) for x in up) + f" | {mix} | {wr} |")
        w("")
    text = "\n".join(out) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    print(text if a.now_only else f"書き出し: {a.out}")


if __name__ == "__main__":
    main()
