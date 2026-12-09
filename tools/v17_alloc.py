#!/usr/bin/env python3
"""V17: 2つのツール（新分析ツール・恩株ツール）の資金の割合を、日々の値動きの逆数で毎月決める形を、今の分け方と比べる
（2026-12-09 ユーザーの指示「検証できてない案件は全て検証して」。案は reports/株ブログと投資記事からの改善策.md の V17、出典 Quantpedia）

近似のしかた（実際の売買とは違う点）:
- 新分析ツールは opt2 の今のルール（REF）の、1組目の乱数30通りの日々の資金の平均の上昇率（OPT_EQLITE の json）を使う。
- 恩株ツールは今の採用ルール（4,500ドル・1銘柄・QQQの税・手数料込み）の日々の資金を、4つの期間ごとに使う（onkabu_ideas_test.run4）。
- 2つの資金をそれぞれの上昇率で増減させる「袋」として扱う。実際には1銘柄の金額は株数の単位でしか変えられず、資金を移すときの税もかかるが入れていない。
- 新分析ツールの成績は「NVDAを除く」期間でもNVDAを含む（opt2 の数え方のまま）。

比べる形:
  今の分け方: 新分析12,000ドル・恩株4,500ドルを別々の口座で持ち、戻さない（ユーザー決定 2026-10-12）
  同じ割合で毎月戻す: 毎月の最初の取引日に 12,000:4,500 に戻す
  値動きの逆数で毎月決める（63日・126日）: 毎月の最初の取引日に、直近 N 日の日々の上昇率の標準偏差の逆数の比で分ける
    （2つの資金では、同じリスク寄与の配分は値動きの逆数の配分と同じになる）

使い方:
  python3 tools/v17_alloc.py <eq_A.json> [--out ファイル]
"""
import argparse
import datetime as dt
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np


def metrics(eq, days):
    y = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    cagr = (eq[-1] / eq[0]) ** (1 / y) - 1
    pk, mdd = eq[0], 0.0
    for v in eq:
        pk = max(pk, v)
        mdd = max(mdd, 1 - v / pk)
    return cagr, mdd


def combine(rn, ro, days, how, w0=12000 / 16500, look=63):
    """rn・ro: その日の上昇率（days[k] の終値／前の日の終値−1）。how: fixed_hold / fixed_mon / invvol"""
    a, b = w0, 1 - w0          # 新分析・恩株の資金（最初は合計1）
    eq = [1.0]
    ws = []
    for k in range(1, len(days)):
        if how != "fixed_hold" and days[k][:7] != days[k - 1][:7]:
            tot = a + b
            if how == "fixed_mon":
                wn = w0
            else:
                lo = max(1, k - look)
                sn = float(np.std(rn[lo:k])) if k - lo >= 20 else 0.0
                so = float(np.std(ro[lo:k])) if k - lo >= 20 else 0.0
                wn = (1 / sn) / (1 / sn + 1 / so) if sn > 0 and so > 0 else w0
            a, b = tot * wn, tot * (1 - wn)
            ws.append(wn)
        a *= 1 + rn[k]
        b *= 1 + ro[k]
        eq.append(a + b)
    return eq, ws


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("eq")
    ap.add_argument("--out")
    a = ap.parse_args()
    E = json.load(open(a.eq))
    ref = E["ref"]
    nd = dict(zip(E["days"], E["forms"][ref]))
    import onkabu_ideas_test as oi
    import backtest_onkabu_search as bs
    oi.setup()
    base = oi.run4(want_curve=True)
    L = []
    w = L.append
    w(f"# V17: 2つのツールの資金を値動きの逆数で配分する形（{dt.date.today()}）\n")
    w("新分析ツールは opt2 の今のルール（乱数30通りの平均）、恩株ツールは今の採用ルール（QQQの税・手数料込み）の日々の資金。"
      "2つを「袋」として合わせる近似（1銘柄の金額の単位・資金を移すときの税は入れていない）。新分析ツールはNVDAを除く期間でもNVDAを含む。\n")
    forms = [("今の分け方（新分析12,000ドル・恩株4,500ドルを別々に持ち、戻さない）", "fixed_hold", 63),
             ("同じ割合（12,000:4,500）に毎月戻す", "fixed_mon", 63),
             ("値動きの逆数で毎月決める（直近63日）", "invvol", 63),
             ("値動きの逆数で毎月決める（直近126日）", "invvol", 126)]
    w("| 形 | " + " | ".join(f"{c[0]} 年率（最大下落率）" for c in bs.CONDS) + " | 年率が良い期間 | 最大下落率が良い期間 | 新分析ツールの割合（毎月の平均・最小〜最大） |")
    w("|---|" + "---|" * (len(bs.CONDS) + 3))
    res = {}
    for nm, how, look in forms:
        cells, wsall = [], []
        for cond, r in zip(bs.CONDS, base):
            days = [d for d in r["days"] if d in nd]
            pos = {d: k for k, d in enumerate(r["days"])}
            cv = r["curve"]
            ro = [0.0] + [cv[pos[days[k]]] / cv[pos[days[k - 1]]] - 1 for k in range(1, len(days))]
            rn = [0.0] + [nd[d] for d in days[1:]]
            eq, ws = combine(rn, ro, days, how, look=look)
            res.setdefault(nm, []).append(metrics(eq, days))
            wsall += ws
        cells = [f"{c * 100:.1f}%（{m * 100:.0f}%）" for c, m in res[nm]]
        b_ = res[forms[0][0]]
        nc = sum(1 for (c, m), (c0, m0) in zip(res[nm], b_) if c > c0 + 1e-9)
        nm_ = sum(1 for (c, m), (c0, m0) in zip(res[nm], b_) if m < m0 - 1e-9)
        wcell = f"{np.mean(wsall) * 100:.0f}%（{min(wsall) * 100:.0f}〜{max(wsall) * 100:.0f}%）" if wsall else "73%（戻さない）"
        w(f"| {nm} | " + " | ".join(cells) + (f" | — | — | {wcell} |" if how == "fixed_hold" else f" | {nc}/4 | {nm_}/4 | {wcell} |"))
    # 参考: それぞれだけ
    for lab, pick in (("（参考）新分析ツールだけ", 0), ("（参考）恩株ツールだけ", 1)):
        cs = []
        for cond, r in zip(bs.CONDS, base):
            days = [d for d in r["days"] if d in nd]
            pos = {d: k for k, d in enumerate(r["days"])}
            if pick == 0:
                eq = [1.0]
                for d in days[1:]:
                    eq.append(eq[-1] * (1 + nd[d]))
            else:
                eq = [r["curve"][pos[d]] for d in days]
            c, m = metrics(eq, days)
            cs.append(f"{c * 100:.1f}%（{m * 100:.0f}%）")
        w(f"| {lab} | " + " | ".join(cs) + " | — | — | — |")
    txt = "\n".join(L)
    if a.out:
        open(a.out, "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
