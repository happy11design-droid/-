#!/usr/bin/env python3
"""恩株ツール: 上がり方で合図を分ける（前回の優先7。2026-12-09 ユーザーの指示「検証できてない案件は全て検証して」）

合図（6か月で+100%以上・52週高値の更新、売上の条件なし）を、合図の日までの上がり方で分け、2倍に届いた割合・−30%の損切りの割合・1件の平均を比べる。
資金の制約なしの台帳（onkabu_wide_check.py と同じ B・C・D）。ルールは変えない（向きがそろった場合だけ、資金の計算に進む）。
  1. 6か月の上げのうち、上がった日の上位3日の上げ（対数）が占める割合（Frog in the Pan、急に上がった株）: 50%以上 と 未満
  2. 直近90取引日に1日+15%以上の日があるか（Clenow 氏の除外）
  3. 直近1か月（21取引日）で+100%以上（カブチャレ v075: 1か月+100%の後は1年後に下が78%）、+50%以上
  4. 直近21取引日の最大の1日の上げ（MAX、Bali ほか）が+10%以上
  5. 静かな月: 直近21取引日の日々の値動き÷126取引日の日々の値動き が0.8未満（合図の前の1か月が落ち着いていた）
  6. 速く2倍（Foerster 2011）: 2倍に届いた合図を、買ってから2倍までの日数で分け、2倍の後の1年（252取引日）の上昇（恩株の残りの値動き）を比べる
使い方: python3 tools/onkabu_rise_check.py [--out ファイル]
"""
import argparse
import datetime as dt
import json
import math
import os
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import onkabu_breadth_test as obt
import onkabu_lib as ol
import onkabu_sim as sim
from backtest_lib import DEFAULT_CACHE, load_members, load_prices

SIG = obt.SIG_NOREV


def ledger(feats, start, end, mask_key=None):
    rows = []
    for s, f in feats.items():
        m = ol.signal(f, SIG) & f["member"]
        if mask_key:
            m &= f[mask_key]
        m[:260] = False
        D, o, c = f["date"], f["o"], f["c"]
        free_from = 0
        for i in np.nonzero(m)[0]:
            if i < free_from or D[i] < start or D[i] > end or i + 1 >= len(D):
                continue
            j = i + 1
            px = o[j] * (1 + sim.COST)
            how, k_end = "保有中", len(D) - 1
            for k in range(j, len(D)):
                if c[k] >= 2 * px:
                    how, k_end = "2倍", k
                    break
                if c[k] <= px * 0.7:
                    how, k_end = "損切り", k
                    break
                if k - j >= 189:
                    how, k_end = "期限", k
                    break
            r = {"sym": s, "date": D[i], "how": how, "ret": c[k_end] * (1 - sim.COST) / px - 1, "end": D[k_end]}
            # 上がり方（合図の日 i までの値だけ）
            lr = np.log(c[i - 125:i + 1] / c[i - 126:i])
            tot = math.log(c[i] / c[i - 126])
            r["top3"] = float(np.sort(lr)[-3:].sum() / tot) if tot > 0 else None
            dr = c[i - 89:i + 1] / c[i - 90:i] - 1
            r["big15"] = bool((dr >= 0.15).any())
            r["r21"] = float(c[i] / c[i - 21] - 1)
            r["max21"] = float((c[i - 20:i + 1] / c[i - 21:i] - 1).max())
            v21 = np.std(np.log(c[i - 20:i + 1] / c[i - 21:i]))
            v126 = np.std(lr)
            r["quiet"] = float(v21 / v126) if v126 > 0 else None
            if how == "2倍":
                r["d2x"] = int(k_end - j)
                k2 = min(k_end + 252, len(D) - 1)
                r["post"] = float(c[k2] / c[k_end] - 1)
                r["post_full"] = k_end + 252 < len(D)
                r["post_mdd"] = float(1 - (c[k_end:k2 + 1] / np.maximum.accumulate(c[k_end:k2 + 1])).min())
            rows.append(r)
            free_from = k_end + 1
    rows.sort(key=lambda r: r["date"])
    return rows


def summ(rs):
    if not rs:
        return "0 | — | — | — | —"
    n = len(rs)
    return (f"{n} | {sum(1 for r in rs if r['how'] == '2倍') / n * 100:.0f}% | {sum(1 for r in rs if r['how'] == '損切り') / n * 100:.0f}% | "
            f"{st.mean(r['ret'] for r in rs) * 100:+.1f}% | {st.median(r['ret'] for r in rs) * 100:+.1f}%")


SPLITS = [
    ("1. 6か月の上げのうち上位3日の割合が50%以上（急に上がった）", lambda r: r["top3"] is not None and r["top3"] >= 0.5),
    ("2. 直近90日に1日+15%以上の日がある", lambda r: r["big15"]),
    ("3. 直近1か月で+100%以上", lambda r: r["r21"] >= 1.0),
    ("3'. 直近1か月で+50%以上", lambda r: r["r21"] >= 0.5),
    ("4. 直近21日の最大の1日の上げが+10%以上（MAX）", lambda r: r["max21"] >= 0.10),
    ("5. 静かな月（21日の値動き÷126日の値動きが0.8未満）", lambda r: r["quiet"] is not None and r["quiet"] < 0.8),
]


def report(w, title, rows, groups):
    w(f"\n## {title}\n")
    w("| 分け方 | 期間 | 当てはまる: 件数 | 2倍 | 損切り | 平均 | 中央値 | 当てはまらない: 件数 | 2倍 | 損切り | 平均 | 中央値 |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for lab, fn in SPLITS:
        for g, y0, y1 in [("全部", 0, 9999)] + groups:
            rs = [r for r in rows if y0 <= int(r["date"][:4]) <= y1]
            if not rs:
                continue
            w(f"| {lab} | {g} | {summ([r for r in rs if fn(r)])} | {summ([r for r in rs if not fn(r)])} |")
    x2 = [r for r in rows if r["how"] == "2倍"]
    w(f"\n**6. 速く2倍になった合図の、2倍の後の1年**（2倍に届いた {len(x2)} 件。2倍の日の終値から252取引日後まで。1年たっていない合図は最終日まで）\n")
    w("| 2倍までの日数 | 件数 | 2倍の後1年の上昇: 平均 | 中央値 | 下げた割合 | 2倍の後1年の最大下落率の中央値 |")
    w("|---|---|---|---|---|---|")
    for lab, lo, hi in (("42取引日以内（2か月）", 0, 42), ("43〜126取引日", 43, 126), ("127取引日以上", 127, 10 ** 6)):
        rs = [r for r in x2 if lo <= r["d2x"] <= hi]
        if rs:
            w(f"| {lab} | {len(rs)} | {st.mean(r['post'] for r in rs) * 100:+.1f}% | {st.median(r['post'] for r in rs) * 100:+.1f}% | "
              f"{sum(1 for r in rs if r['post'] < 0) / len(rs) * 100:.0f}% | {st.median(r['post_mdd'] for r in rs) * 100:.0f}% |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    a = ap.parse_args()
    L = []
    w = L.append
    G15 = [("2015〜2020年", 2015, 2020), ("2021〜2022年", 2021, 2022), ("2023〜2024年", 2023, 2024), ("2025〜2026年", 2025, 2026)]
    G00 = [("2000〜2007年", 2000, 2007), ("2008〜2014年", 2008, 2014)]
    mem = load_members(DEFAULT_CACHE)
    spf = {}
    for s, sp in mem.items():
        d = load_prices(DEFAULT_CACHE, s)
        if d:
            f = obt.light_feats(d, sp)
            if f:
                spf[s] = f
    spy = load_prices(DEFAULT_CACHE, "SPY")
    w(f"# 恩株ツール: 上がり方で合図を分ける（前回の優先7）（{dt.date.today()}、株価の最終日 {spy['date'][-1]}）")
    w("\n合図＝6か月で+100%以上・52週高値の更新（売上の条件なし）。売り方は今のルール（2倍・−30%・189取引日、翌朝の寄りで買う）。資金の制約なし。"
      "向きが B・C・D でそろった分け方だけを、資金の計算に進める。")
    rows_b = ledger(spf, "2015-01-02", "9999")
    report(w, f"B: 2015年〜 S&P500（その日の構成銘柄）（{len(rows_b)}件）", rows_b, G15)
    print("\n".join(L), flush=True)
    uni = json.load(open(os.path.join(DEFAULT_CACHE, "universe.json")))
    wide = {}
    for s in uni:
        if s in mem:
            continue
        d = load_prices(DEFAULT_CACHE, s)
        if d:
            f = obt.light_feats(d, None)
            if f:
                wide[s] = f
    rows_c = ledger(wide, "2015-01-02", "9999", mask_key="liq")
    report(w, f"C: 2015年〜 S&P500に入ったことがない銘柄（株価5ドル以上・50日の平均売買代金500万ドル以上）（{len(rows_c)}件）", rows_c, G15)
    print("\n".join(L[-30:]), flush=True)
    em = obt.era_members()
    eraf = {}
    for s, sp in em.items():
        if max(e for _, e in sp) < "1999-01-01":
            continue
        d = obt.load_joined(s)
        if d:
            f = obt.light_feats(d, sp)
            if f:
                eraf[s] = f
    rows_d = ledger(eraf, "2000-01-03", "2014-12-31")
    report(w, f"D: 2000〜2014年 当時のS&P500の構成銘柄（{len(rows_d)}件。参考）", rows_d, G00)
    txt = "\n".join(L)
    if a.out:
        open(a.out, "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
