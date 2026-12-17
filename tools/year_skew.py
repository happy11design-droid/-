#!/usr/bin/env python3
"""これまでの検証の年ごとの偏りを数える（2026-12-16 ユーザーの質問「2018年と2024年が何か特殊な傾向ではないですか？」、12-17「記録は残して」）。

新しいバックテストは回さない。使うもの:
  1. 通しの年ごとの表（新分析ツール/バックテスト結果/ の「…_通し_87銘柄.md」「…_通し_全業種.md」。乱数30通りの中央値）
  2. キャッシュの日足（~/.cache/stock_backtest/prices/ の ^SOX・QQQ・SPY・NVDA・^VIX、long/index/BAA10Y.csv）

使い方:
  python3 tools/year_skew.py            # 次A〜次D の通し（104形）で数える
  python3 tools/year_skew.py <報告書の名前（_通し_87銘柄.md の前まで）> ...   # ほかの通しで数える

出すもの:
  (1) 年ごとに、今のルールを上回った形の数・差の中央値・差の大きさの平均・一番負けた年／一番勝った年になった形の数
  (2) 年を除いたとき（今のルールからも同じ年を除く）、期間を分けた目安（2015〜2021年・2022年〜の両方で上回る）を
      両方の監視銘柄で満たす形が増えるか（年ごとの表の中央値からの概算。正式な目安の乱数2組の数字とは違う）
  (3) 指数の年ごとの騰落率・その年の中の最大下落率、VIXの最高値
  (4) 守り（V60d10e20 の VIX の部分: VIXが5日で+60%以上）の合図が始まった日と、その後のSOX、社債の利回りの差（BAA10Y）
"""
import bisect
import csv
import json
import os
import statistics as st
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(REPO, "新分析ツール", "バックテスト結果")
CACHE = os.path.expanduser("~/.cache/stock_backtest")
RA = "買う順番: RSの高い順＋遅らせて買う 急落の底 合図の日の終値の2%下の指値（3日間）"
R8 = RA + "＋テーマの外の強い銘柄で空き枠を埋める（OPT_OUTSIDE=1、毎朝のツールと同じ）"
FILES = ["点検_2026-12-14_直した数え方で全部の形のやり直し", "点検_2026-12-14_ぎりぎりの形を乱数10通りで拾い直し（次B）",
         "点検_2026-12-14_急落の底の指値を残して押し目も指値で買う（次C）", "点検_2026-12-15_押し目の指値に待っている現金をQQQを足す（次D）"]


def pf(x):
    try:
        return float(x.strip().replace("%", "")) / 100
    except ValueError:
        return None


def load_years(path):
    yr, yrs, inyr = {}, None, False
    for l in open(path, encoding="utf-8"):
        if l.startswith("## 年ごと"):
            inyr = True
            continue
        if inyr and l.startswith("## "):
            break
        if not inyr or not l.startswith("| ") or l.startswith("|---"):
            continue
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if c[0] == "形":
            yrs = c[1:]
            continue
        yr[c[0]] = [pf(x) for x in c[1:]]
    return yr, yrs


def ann(rs):
    g = 1.0
    for r in rs:
        g *= 1 + r
    return g ** (1 / len(rs)) - 1


def skew(files):
    res = {}
    for u, R in (("87銘柄", R8), ("全業種", RA)):
        forms, yrs, ref = {}, None, None
        for f in files:
            yr, yrs = load_years(os.path.join(D, f + f"_通し_{u}.md"))
            ref = yr[R]
            for n, v in yr.items():
                if n == R or n.startswith("今のルール（傾き"):
                    continue
                forms[n.replace(R + "＋", "")] = v
        res[u] = (forms, yrs, ref)
        print(f"\n## (1) {u}: 形 {len(forms)}")
        print("今のルールの年ごと: " + "、".join(f"{y} {r * 100:.0f}%" for y, r in zip(yrs, ref)))
        print("\n| 年 | 今のルールを上回った形 | 差の中央値 | 差の大きさの平均 | 一番負けた年になった形 | 一番勝った年になった形 |")
        print("|---|---|---|---|---|---|")
        dif = {n: [a - b for a, b in zip(v, ref)] for n, v in forms.items()}
        worst = [min(range(len(yrs)), key=lambda k: d[k]) for d in dif.values()]
        best = [max(range(len(yrs)), key=lambda k: d[k]) for d in dif.values()]
        for k, y in enumerate(yrs):
            ds = [d[k] for d in dif.values()]
            print(f"| {y} | {sum(x > 1e-9 for x in ds)}/{len(ds)} | {st.median(ds) * 100:+.1f}pt | {st.mean(abs(x) for x in ds) * 100:.1f}pt | {worst.count(k)} | {best.count(k)} |")
    return res


def exclude(res):
    def judge(excl):
        ok = {}
        for u, (forms, yrs, ref) in res.items():
            for n, v in forms.items():
                p1 = [k for k, y in enumerate(yrs) if int(y) <= 2021 and y not in excl]
                p2 = [k for k, y in enumerate(yrs) if int(y) >= 2022 and y not in excl]
                a1 = ann([v[k] for k in p1]) - ann([ref[k] for k in p1])
                a2 = ann([v[k] for k in p2]) - ann([ref[k] for k in p2])
                ky = [k for k, y in enumerate(yrs) if y not in excl]
                win = sum(1 for k in ky if v[k] >= ref[k] - 1e-9)
                ok.setdefault(n, {})[u] = (a1 > 0 and a2 > 0, a1, a2, win, len(ky))
        return {n: j for n, j in ok.items() if len(j) == 2}
    base = judge(set())
    passed0 = {n for n, j in base.items() if all(x[0] for x in j.values())}
    print("\n## (2) 年を除いたとき、期間を分けた目安を両方の監視銘柄で満たす形（年ごとの表の中央値からの概算）")
    print(f"- 除かない: {len(passed0)}形（" + "、".join(sorted(passed0)) + "）")
    for ex in ({"2018"}, {"2024"}, {"2018", "2024"}):
        j = judge(ex)
        passed = {n for n, x in j.items() if all(y[0] for y in x.values())}
        print(f"- {'・'.join(sorted(ex))}年を除く: {len(passed)}形。新しく満たす形 {len(passed - passed0)}、満たさなくなる形 {len(passed0 - passed)}")
        for n in sorted(passed - passed0):
            print("  - " + n + ": " + "、".join(f"{u} {x[1] * 100:+.1f}／{x[2] * 100:+.1f}pt（{x[3]}/{x[4]}年）" for u, x in j[n].items()))


def prices(sym):
    rows = json.load(open(os.path.join(CACHE, "prices", f"{sym}.json")))
    return [r[0] for r in rows], [r[2] for r in rows], [r[4] for r in rows], [r[6] for r in rows]


def market():
    print("\n## (3) 指数の年ごとの騰落率／その年の中の最大下落率（調整後の終値）、VIXの最高値（日中）")
    for s in ("^SOX", "QQQ", "SPY", "NVDA", "^VIX"):
        ds, hs, cs, adj = prices(s)
        out = []
        for y in [str(x) for x in range(2015, 2027)]:
            idx = [i for i, d in enumerate(ds) if d[:4] == y]
            if not idx:
                continue
            if s == "^VIX":
                out.append(f"{y} {max(hs[i] for i in idx):.0f}")
                continue
            c0, pk, mdd = adj[idx[0] - 1], adj[idx[0] - 1], 0.0
            for i in idx:
                pk = max(pk, adj[i])
                mdd = min(mdd, adj[i] / pk - 1)
            out.append(f"{y} {(adj[idx[-1]] / c0 - 1) * 100:+.0f}%／{mdd * 100:.0f}%")
        print(f"- {s}: " + "、".join(out))


def defense():
    ds, _, vv, _ = prices("^VIX")
    sd, _, _, sc = prices("^SOX")
    sm = dict(zip(sd, sc))
    baa = []
    for r in csv.reader(open(os.path.join(CACHE, "long", "index", "BAA10Y.csv"))):
        try:
            baa.append((r[0], float(r[1])))
        except (ValueError, IndexError):
            pass
    bd, bv = [d for d, _ in baa], [v for _, v in baa]
    ix = {d: i for i, d in enumerate(ds)}
    on = [ds[k] for k in range(5, len(ds)) if ds[k] >= "2015" and vv[k - 5] and vv[k] / vv[k - 5] - 1 >= 0.6]
    starts = []
    for d in on:
        if not starts or ix[d] - ix[starts[-1][-1]] > 10:
            starts.append([d])
        else:
            starts[-1].append(d)
    print("\n## (4) 守り（VIXが5日で+60%以上）の合図が始まった日と、その後のSOX・社債の利回りの差（BAA10Y）")
    print("\n| 合図の日 | VIX（5日前→当日の終値） | SOX 10日後 | 20日後 | 60日後 | BAA10Y 10日前→当日 | 当日→10日後（10日前から） |")
    print("|---|---|---|---|---|---|---|")
    for g in starts:
        d = g[0]
        i = ix[d]
        j = sd.index(d) if d in sm else None
        f = lambda n: f"{(sc[j + n] / sc[j] - 1) * 100:+.1f}%" if j is not None and j + n < len(sd) else "—"
        b = bisect.bisect_left(bd, d)
        bs = "—" if b >= len(bd) else f"{bv[max(0, b - 10)]:.2f}→{bv[b]:.2f}（{(bv[b] - bv[max(0, b - 10)]) * 100:+.0f}bp）"
        b10 = "—" if b + 10 >= len(bd) else f"{bv[b + 10]:.2f}（{(bv[b + 10] - bv[max(0, b - 10)]) * 100:+.0f}bp）"
        print(f"| {d} | {vv[i - 5]:.1f}→{vv[i]:.1f} | {f(10)} | {f(20)} | {f(60)} | {bs} | {b10} |")


if __name__ == "__main__":
    res = skew(sys.argv[1:] or FILES)
    exclude(res)
    market()
    defense()
