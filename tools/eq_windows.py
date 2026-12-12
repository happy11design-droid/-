#!/usr/bin/env python3
"""backtest_retest.py --stage opt2 の OPT_EQDUMP（OPT_EQDUMP_ALL=1）の毎日の資金から、形ごとに過去の似た下げ・今回の期間の成績を並べる
（2026-12-12 ユーザーの指示「全て検証してみて」の「過去の似た下げ」）。

  - 下げの期間ごとの損益: 2015年〜続けて運用した資金（eq）の、期間の前の日の引け→期間の最後の日の引けの増減（乱数30通りの中央値）
  - 期間の中の最大下落率（含み損込み、乱数30通りの中央値）
  - 今回: OPT_EQDUMP_START に空の枠から始めた資金（live）の最後の日の損益と最大下落率
  - 2015年〜の年率と最大下落率（eq。乱数30通りの中央値）
数値の事実だけで、Claudeの売買判断は含まない。

使い方: python3 tools/eq_windows.py EQDUMP.json --ref 比べる形の名前 [--out FILE] [--label 87銘柄]
"""
import argparse
import json
import statistics as st

WIN = [("2015〜16年", "2015-07-20", "2016-02-11"), ("2018年末", "2018-10-01", "2018-12-24"), ("コロナ", "2020-02-19", "2020-03-23"),
       ("2022年", "2022-01-03", "2022-10-13"), ("2024年夏", "2024-07-10", "2024-08-07"), ("2025年春", "2025-02-19", "2025-04-08"),
       ("今回（10/01〜）", "2026-10-01", "2099-12-31")]


def stats(days, path, lo, hi):
    idx = [k for k, d in enumerate(days) if lo <= d <= hi and path[k] is not None]
    if not idx:
        return None, None
    k0 = idx[0] - 1
    while k0 >= 0 and path[k0] is None:
        k0 -= 1
    base = path[k0] if k0 >= 0 else path[idx[0]]
    peak, mdd = base, 0.0
    for k in idx:
        peak = max(peak, path[k])
        mdd = max(mdd, 1 - path[k] / peak)
    return path[idx[-1]] / base - 1, mdd


def whole(days, path, lo="2015-01-02"):
    idx = [k for k, d in enumerate(days) if d >= lo and path[k] is not None]
    k0 = idx[0] - 1
    base = path[k0] if k0 >= 0 and path[k0] is not None else path[idx[0]]
    yrs = (len(idx)) / 252
    peak, mdd = base, 0.0
    for k in idx:
        peak = max(peak, path[k])
        mdd = max(mdd, 1 - path[k] / peak)
    return (path[idx[-1]] / base) ** (1 / yrs) - 1, mdd


def live_stats(days, path):
    v = [x for x in path if x is not None]
    if not v:
        return None, None
    peak, mdd = v[0], 0.0
    for x in v:
        peak = max(peak, x)
        mdd = max(mdd, 1 - x / peak)
    return v[-1] / v[0] - 1, mdd


def pct(x, sign=True):
    return "—" if x is None else (f"{x * 100:+.1f}%" if sign else f"{x * 100:.1f}%")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("eq")
    ap.add_argument("--ref", required=True)
    ap.add_argument("--out")
    ap.add_argument("--label", default="")
    ap.add_argument("--strip", default="", help="形の名前の先頭から省く文字（表を短くする）")
    a = ap.parse_args()
    D = json.load(open(a.eq))
    forms = [k for k in D if not k.startswith("_")]
    res = {}
    for nm in forms:
        o = D[nm]
        days = o["days"]
        r = {}
        for lab, lo, hi in WIN:
            xs = [stats(days, p, lo, hi) for p in o["eq"]]
            xs = [x for x in xs if x[0] is not None]
            r[lab] = (st.median(x[0] for x in xs), st.median(x[1] for x in xs)) if xs else (None, None)
        ws = [whole(days, p) for p in o["eq"]]
        r["2015年〜"] = (st.median(x[0] for x in ws), st.median(x[1] for x in ws))
        ls = [live_stats(days, p) for p in o["live"]]
        ls = [x for x in ls if x[0] is not None]
        r["live"] = (st.median(x[0] for x in ls), st.median(x[1] for x in ls)) if ls else (None, None)
        r["last"] = days[-1]
        res[nm] = r
    L = []
    w = L.append
    ref = res[a.ref]
    w(f"## 過去の似た下げと今回（{a.label}。2015年〜続けて運用した資金の、期間の前の日の引け→最後の日の引け。乱数30通りの中央値。株価は {ref['last']} まで）\n")
    w(f"比べる相手: {a.ref}\n")
    short = lambda nm: (nm[len(a.strip):] if a.strip and nm.startswith(a.strip) else nm) or "（今のルール）"
    labs = [x[0] for x in WIN]
    w("### 期間の損益（括弧は期間の中の最大下落率）\n")
    w("| 形 | " + " | ".join(labs) + " | 今回の期間で空の枠から（10/02の引け〜） | 2015年〜の年率 | 2015年〜の最大下落率 | 似た下げ6つで今のルールより損が小さい数 |")
    w("|---|" + "---|" * (len(labs) + 4))
    for nm in forms:
        r = res[nm]
        cells = [f"{pct(r[l][0])}（{pct(r[l][1], False)}）" for l in labs]
        better = sum(1 for l in labs[:6] if r[l][0] is not None and ref[l][0] is not None and r[l][0] > ref[l][0] + 1e-9)
        w(f"| {short(nm)} | " + " | ".join(cells) + f" | {pct(r['live'][0])}（{pct(r['live'][1], False)}） | {pct(r['2015年〜'][0], False)} | "
          f"{pct(r['2015年〜'][1], False)} | {better}/6 |")
    w("")
    w("- 今のルールの行と比べる。数値の事実だけで、Claudeによる個別銘柄の売買判断ではない。")
    text = "\n".join(L) + "\n"
    if a.out:
        open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
