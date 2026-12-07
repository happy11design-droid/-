#!/usr/bin/env python3
"""恩株ツールの合図の台帳（シグナル台帳）に「50日線からの乖離率」「S&P500のブレッドス」の列を足して、
今のルールより年率と最大下落率の両方が良くなる条件の範囲があるかを確かめる（2026-12-07）。

きっかけ: YouTubeの発信者の方法の調査（Dave Mabe のシグナル台帳方式: 最初は絞らずに合図を全部集め、ルールは変えずに
エントリー前に分かる条件を連続した数値の列として足し、範囲全体で安定して良くなるかを見る。キリのいい区切りは避ける）。

1) 台帳: 2015年以降、今の合図（6か月で+100%以上・52週高値の更新・売上の前年同期比≧10%、S&P500の構成銘柄）を、
   資金の制約なしに全部記録する。合図の翌日の寄り付きで買い、今の売り方（終値で2倍／−30%の損切り／189取引日）で
   手じまうまでを1件とする。手じまうまでの間に同じ銘柄に出た合図は同じ1件にまとめる。
2) 列: 合図の日の終値までに分かる値だけ
     dev50  = 終値÷50日線−1（50日線からの乖離率）
     br50   = その日のS&P500の構成銘柄のうち、終値が50日線より上の割合
     br200  = 同じく200日線より上の割合（上昇トレンドの銘柄の割合）
3) 範囲で見る: 2015〜2020年の合図の値で5つに分け（区切りは五分位。キリのいい数にしない）、2015〜2020年と2021年〜で別々に成績を出す。
4) 資金で回す: 今の採用ルール（4,500ドル・1銘柄・2倍で55.7%を売って恩株・−30%・189取引日・6か月の上昇が大きい順・
   待っている現金はQQQ）に「合図の日の値がしきい値以下／以上の合図だけ買う」を足し、しきい値を2015〜2020年の合図の
   10〜90パーセンタイルで動かして、4つの期間の年率・最大下落率を今のルールと比べる。

使い方: python3 tools/onkabu_ledger_test.py [--seeds 3] [--out ファイル] [--ledger-csv ファイル]
"""
import argparse
import csv
import os
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import backtest_onkabu_search as bs
import onkabu_lib as ol
import onkabu_sim as sim
from backtest_lib import DEFAULT_CACHE, load_prices

SIG = {"mom": ("r126", 1.0), "hi": "nh", "rev": 0.1, "extra": None}
CFG = {"slots": 1, "stop": 0.3, "T": 189, "rot": None, "entry": "open", "order": "mom_desc", "capital": 4500.0}
DESIGN_END = "2020-12-31"
FEATS = [("dev50", "50日線からの乖離率"), ("br50", "S&P500で50日線より上の銘柄の割合"), ("br200", "S&P500で200日線より上の銘柄の割合")]
PCTS = [10, 20, 30, 40, 50, 60, 70, 80, 90]


def add_breadth(feats, spy):
    """S&P500のその日の構成銘柄のうち、終値が50日線・200日線より上の割合を、各銘柄の特徴に br50・br200 として入れる"""
    D = spy["date"]
    idx = {d: k for k, d in enumerate(D)}
    up50, up200, n50, n200 = (np.zeros(len(D)) for _ in range(4))
    for s, f in feats.items():
        c = f["c"]
        m50, m200 = ol.sma(c, 50), ol.sma(c, 200)
        k = np.array([idx.get(d, -1) for d in f["date"]])
        ok = (k >= 0) & f["member"]
        a = ok & ~np.isnan(m50)
        np.add.at(n50, k[a], 1)
        np.add.at(up50, k[a], (c[a] > m50[a]).astype(float))
        b = ok & ~np.isnan(m200)
        np.add.at(n200, k[b], 1)
        np.add.at(up200, k[b], (c[b] > m200[b]).astype(float))
    with np.errstate(invalid="ignore", divide="ignore"):
        br50 = np.where(n50 >= 300, up50 / n50, np.nan)
        br200 = np.where(n200 >= 300, up200 / n200, np.nan)
    for s, f in feats.items():
        k = np.array([idx.get(d, -1) for d in f["date"]])
        f["br50"] = np.where(k >= 0, br50[np.maximum(k, 0)], np.nan)
        f["br200"] = np.where(k >= 0, br200[np.maximum(k, 0)], np.nan)
        f["dev50"] = f["ma50"] - 1
    return dict(zip(D, br50)), dict(zip(D, br200))


def ledger(feats, start="2015-01-02", end="9999", sig=None, mask_key=None):
    """資金の制約なしの合図の台帳。1件 = 合図の翌日の寄り付きで買い、2倍・−30%・189取引日で手じまうまで。
    sig: 合図（None なら今の採用ルールの合図）。mask_key: 合図に重ねる特徴の名前（真偽の配列。売買代金の条件など）"""
    rows = []
    for s, f in feats.items():
        m = ol.signal(f, sig or SIG) & f["member"]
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
                if k - j >= CFG["T"]:
                    how, k_end = "期限", k
                    break
            rows.append({"sym": s, "date": D[i], "buy": D[j], "end": D[k_end], "how": how, "ret": c[k_end] * (1 - sim.COST) / px - 1,
                         "days": k_end - j, "dev50": float(f["dev50"][i]), "br50": float(f["br50"][i]), "br200": float(f["br200"][i]),
                         "r126": float(f["r126"][i])})
            free_from = k_end + 1
    rows.sort(key=lambda r: r["date"])
    return rows


def summ(rs):
    if not rs:
        return "0 | — | — | — | —"
    n = len(rs)
    r2 = sum(1 for r in rs if r["how"] == "2倍") / n
    rs_ = sum(1 for r in rs if r["how"] == "損切り") / n
    return f"{n} | {r2 * 100:.0f}% | {rs_ * 100:.0f}% | {st.mean(r['ret'] for r in rs) * 100:+.1f}% | {st.median(r['ret'] for r in rs) * 100:+.1f}%"


def run_cfg(feats, spy, qqq, keep=None, seeds=3, qtax=True):
    """keep: (特徴の名前, しきい値, "le"|"ge")。None なら今のルール。4つの期間の (年率, 最大下落率, 売買の数) を返す"""
    out = []
    for name, s0, s1, ex in bs.CONDS:
        days = [d for d in spy["date"] if s0 <= d <= s1]
        sbd = bs.sig_by_day(SIG, ex)
        if keep:
            k, th, dirn = keep
            sbd2 = {}
            for d, syms in sbd.items():
                kept = []
                for s in syms:
                    f = feats[s]
                    v = f[k][f["_pos"][d]]
                    if v == v and ((v <= th) if dirn == "le" else (v >= th)):
                        kept.append(s)
                if kept:
                    sbd2[d] = kept
            sbd = sbd2
        cs, ms, ns = [], [], []
        for seed in range(seeds):
            r = sim.simulate(feats, days, sbd, cash_px=qqq, seed=seed, collect=True, qtax=qtax, **CFG)
            c, m = sim.metrics(r["curve"], days)
            cs.append(c)
            ms.append(m)
            ns.append(len([x for x in r["log"] if x[0] != "QQQ"]))
        out.append((st.median(cs), st.median(ms), int(st.median(ns))))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=3)
    ap.add_argument("--out")
    ap.add_argument("--ledger-csv")
    a = ap.parse_args()
    members, spy, feats = bs.load_all()
    qd = load_prices(DEFAULT_CACHE, "QQQ")
    qqq = dict(zip(qd["date"], qd["c"]))
    bs._init(feats, spy, qqq)
    add_breadth(feats, spy)
    for f in feats.values():
        f["_pos"] = {d: k for k, d in enumerate(f["date"])}
    L = []
    w = L.append
    rows = ledger(feats)
    last = spy["date"][-1]
    w(f"株価の最終日: {last}。台帳の件数: {len(rows)}（2015年〜、資金の制約なし。保有中 {sum(1 for r in rows if r['how'] == '保有中')} 件は最終日の終値で数える）\n")
    if a.ledger_csv:
        with open(a.ledger_csv, "w", newline="", encoding="utf-8") as fh:
            cw = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            cw.writeheader()
            cw.writerows(rows)
    des = [r for r in rows if r["date"] <= DESIGN_END]
    chk = [r for r in rows if r["date"] > DESIGN_END]
    w("## 1. 台帳全体\n")
    w("| 期間 | 件数 | 2倍 | 損切り | 1件平均 | 1件の中央値 |")
    w("|---|---|---|---|---|---|")
    for nm, rs in (("2015年〜", rows), ("2015〜2020年（形を決める期間）", des), ("2021年〜（確かめる期間）", chk)):
        w(f"| {nm} | {summ(rs)} |")
    # 2. 五分位
    w("\n## 2. 列ごとに5つに分けた成績（区切りは2015〜2020年の合図の五分位）\n")
    for k, lab in FEATS:
        qs = np.nanpercentile([r[k] for r in des], [20, 40, 60, 80])
        edges = [-np.inf, *qs, np.inf]
        w(f"\n### {lab}（{k}）\n")
        w("| 範囲 | 2015〜2020年 件数 | 2倍 | 損切り | 1件平均 | 中央値 | 2021年〜 件数 | 2倍 | 損切り | 1件平均 | 中央値 |")
        w("|---|---|---|---|---|---|---|---|---|---|---|")
        for b in range(5):
            lo, hi = edges[b], edges[b + 1]
            fmt = (lambda x: f"{x * 100:+.0f}%") if k == "dev50" else (lambda x: f"{x * 100:.0f}%")
            rng = f"〜{fmt(hi)}" if b == 0 else f"{fmt(lo)}〜" if b == 4 else f"{fmt(lo)}〜{fmt(hi)}"
            sel = lambda rs: [r for r in rs if lo < r[k] <= hi] if b else [r for r in rs if r[k] <= hi]
            w(f"| {rng} | {summ(sel(des))} | {summ(sel(chk))} |")
        print("\n".join(L[-8:]), flush=True)
    # 2b. 年のまとまりごとに、台帳全体の中央値より低い側・高い側（2015〜2020年は14件しかなく、五分位の区切りが粗いため）
    w("\n## 2b. 年のまとまりごとに、台帳全体（2015年〜）の中央値で2つに分けた成績\n")
    groups = [("2015〜2020年", 2015, 2020), ("2021年", 2021, 2021), ("2022〜2024年", 2022, 2024), ("2025年", 2025, 2025), ("2026年", 2026, 2026)]
    for k, lab in FEATS:
        med = st.median(r[k] for r in rows)
        fm = f"{med * 100:+.1f}%" if k == "dev50" else f"{med * 100:.1f}%"
        w(f"\n### {lab}（中央値 {fm}）\n")
        w("| 年 | 低い側 件数 | 2倍 | 損切り | 1件平均 | 中央値 | 高い側 件数 | 2倍 | 損切り | 1件平均 | 中央値 |")
        w("|---|---|---|---|---|---|---|---|---|---|---|")
        for g, y0, y1 in groups:
            rs = [r for r in rows if y0 <= int(r["date"][:4]) <= y1]
            w(f"| {g} | {summ([r for r in rs if r[k] <= med])} | {summ([r for r in rs if r[k] > med])} |")
    # 3. 資金で回す
    w("\n## 3. 今の採用ルールに足して資金で回した結果（QQQの税・手数料込み、乱数{}通りの中央値）\n".format(a.seeds))
    base = run_cfg(feats, spy, qqq, None, a.seeds)
    head = "| 形 | " + " | ".join(f"{c[0]} 年率（最大下落率）" for c in bs.CONDS) + " | 売買の数（2015年〜NVDAを除く） | 4期間とも年率も最大下落率も良い |"
    sep = "|---|" + "---|" * (len(bs.CONDS) + 2)
    cell = lambda res: " | ".join(f"{c * 100:.1f}%（{m * 100:.0f}%）" for c, m, n in res)
    better_any = []
    for k, lab in FEATS:
        vals = [r[k] for r in des]
        w(f"\n### {lab}（{k}）\n")
        w(head)
        w(sep)
        w(f"| 今のルール | {cell(base)} | {base[2][2]} | — |")
        for dirn in ("le", "ge"):
            for p in PCTS:
                th = float(np.nanpercentile(vals, p))
                res = run_cfg(feats, spy, qqq, (k, th, dirn), a.seeds)
                both = all(c > bc and m < bm for (c, m, _), (bc, bm, _) in zip(res, base))
                ths = f"{th * 100:+.1f}%" if k == "dev50" else f"{th * 100:.1f}%"
                nm = f"{'≦' if dirn == 'le' else '≧'}{ths}（{p}パーセンタイル）"
                if both:
                    better_any.append((lab, nm))
                w(f"| {nm} | {cell(res)} | {res[2][2]} | {'**はい**' if both else ''} |")
                print(L[-1], flush=True)
    w("\n## 4. 4つの期間とも年率も最大下落率も今のルールより良かった形\n")
    w("\n".join(f"- {lab}: {nm}" for lab, nm in better_any) if better_any else "- なし")
    txt = "\n".join(L) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
