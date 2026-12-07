#!/usr/bin/env python3
"""恩株ツール × S&P500のブレッドス（50日線・200日線より上の銘柄の割合）の続きの検証（2026-12-07 ユーザーの指示「検証して」）

前の検証（tools/onkabu_ledger_test.py、恩株ツール/バックテスト結果/シグナル台帳_50日線からの乖離率とブレッドス.md）では、
台帳でブレッドスが高い日の合図の方が良い向きがそろったが、「買わない」形では当たりも失って年率が下がった。

size   … 検証1: ブレッドスが低い日の合図は、いつもの金額の一部だけ買う（残りは待っている現金＝QQQのまま）。
         しきい値は、2015〜2020年の毎日のブレッドスの20〜80パーセンタイル（合図の成績を見ずに決める）。
         減らす割合は 0.5・0.75 と、連続した値で減らす形（20パーセンタイルで0.5、80パーセンタイルで1.0、その間はまっすぐ）。
         今の採用ルールと4つの期間の年率・最大下落率を比べる（QQQの税・手数料込み）。
ledger … 検証2: 台帳の件数を増やして、ブレッドスの向きが変わらないかを見る。
         B: 2015年〜 S&P500（その日の構成銘柄）、売上の条件なし
         C: 2015年〜 S&P500の外も（キャッシュの業種付きの銘柄。株価5ドル以上・50日の平均売買代金500万ドル以上）、売上の条件なし
         D: 2000〜2014年 当時のS&P500の構成銘柄（long/era1999）、売上の条件なし（参考）
         E: 2010〜2014年 S&P500、売上の条件あり（売上の記録がある銘柄＝2015年以降の構成銘柄だけ。生き残りの偏りあり。参考）
         どれも合図＝6か月で+100%以上・52週高値の更新。売り方は今のルール（2倍・−30%・189取引日）。ブレッドスはS&P500の構成銘柄で数える。

使い方: python3 tools/onkabu_breadth_test.py size [--out ファイル]
        python3 tools/onkabu_breadth_test.py ledger [--out ファイル]
"""
import argparse
import bisect
import csv
import datetime as dt
import os
import random
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import backtest_onkabu_fast as bfast
import onkabu_lib as ol
import onkabu_sim as sim
import onkabu_ledger_test as lt
from backtest_lib import DEFAULT_CACHE, load_prices, load_members, is_member

ERA = os.path.join(DEFAULT_CACHE, "long", "era1999")
SIG_NOREV = {"mom": ("r126", 1.0), "hi": "nh", "rev": None, "extra": None}
BR = [("br50", "S&P500で50日線より上の銘柄の割合"), ("br200", "S&P500で200日線より上の銘柄の割合")]


# ---------- 検証1: 金額を変える ----------
def cmd_size(a):
    import backtest_onkabu_search as bs
    members, spy, feats = bs.load_all()
    qd = load_prices(DEFAULT_CACHE, "QQQ")
    qqq = dict(zip(qd["date"], qd["c"]))
    bs._init(feats, spy, qqq)
    b50, b200 = lt.add_breadth(feats, spy)
    series = {"br50": b50, "br200": b200}
    L = []
    w = L.append
    w(f"株価の最終日: {spy['date'][-1]}。今の採用ルール（4,500ドル・1銘柄・2倍で55.7%を売って恩株・−30%・189取引日・6か月の上昇が大きい順・待っている現金はQQQ）、QQQの税・手数料込み。\n")
    base = run(feats, spy, qqq, None)
    head = "| 形 | " + " | ".join(f"{c[0]} 年率（最大下落率）" for c in bs.CONDS) + " | 減らして買った回数（2015年〜NVDAを除く） | 4期間とも両方良い | 年率が良い期間の数 | 最大下落率が良い期間の数 |"
    sep = "|---|" + "---|" * (len(bs.CONDS) + 4)
    cell = lambda res: " | ".join(f"{c * 100:.1f}%（{m * 100:.0f}%）" for c, m, n in res)
    good = []
    # 比べる相手: ブレッドスを見ずに、いつも同じ割合で買う（金額を減らしたこと自体の効きと分けるため）
    w("\n## 比べる相手: ブレッドスを見ずに、いつも同じ割合で買う\n")
    w(head)
    w(sep)
    w(f"| 今のルール | {cell(base)} | 0 | — | — | — |")
    for fr in (0.5, 0.6, 0.75, 0.9):
        res = run(feats, spy, qqq, (lambda s, d, _fr=fr: _fr))
        nc = sum(1 for (c, m, _), (bc, bm, _) in zip(res, base) if c > bc + 1e-9)
        nm_ = sum(1 for (c, m, _), (bc, bm, _) in zip(res, base) if m < bm - 1e-9)
        w(f"| いつも{fr:g}倍 | {cell(res)} | {res[2][2]} | {'**はい**' if nc == 4 and nm_ == 4 else ''} | {nc}/4 | {nm_}/4 |")
        print(L[-1], flush=True)
    if a.const_only:
        out(L, a.out)
        return
    for k, lab in BR:
        dvals = [v for d, v in series[k].items() if "2015-01-02" <= d <= lt.DESIGN_END and v == v]
        p = {q: float(np.percentile(dvals, q)) for q in (20, 30, 40, 50, 60, 70, 80)}
        w(f"\n## {lab}（2015〜2020年の毎日の値: 20パーセンタイル {p[20] * 100:.1f}%・50パーセンタイル {p[50] * 100:.1f}%・80パーセンタイル {p[80] * 100:.1f}%）\n")
        w(head)
        w(sep)
        w(f"| 今のルール | {cell(base)} | 0 | — | — | — |")
        forms = []
        for fr in (0.5, 0.75):
            for q in (20, 30, 40, 50, 60, 70, 80):
                forms.append((f"{p[q] * 100:.1f}%未満（{q}パーセンタイル）なら{fr:g}倍", step_fn(feats, k, p[q], fr)))
        forms.append((f"連続（{p[20] * 100:.1f}%以下で0.5倍〜{p[80] * 100:.1f}%以上で1倍）", lin_fn(feats, k, p[20], p[80])))
        for nm, fn in forms:
            res = run(feats, spy, qqq, fn)
            nc = sum(1 for (c, m, _), (bc, bm, _) in zip(res, base) if c > bc + 1e-9)
            nm_ = sum(1 for (c, m, _), (bc, bm, _) in zip(res, base) if m < bm - 1e-9)
            both = nc == 4 and nm_ == 4
            if both:
                good.append(f"{lab}: {nm}")
            w(f"| {nm} | {cell(res)} | {res[2][2]} | {'**はい**' if both else ''} | {nc}/4 | {nm_}/4 |")
            print(L[-1], flush=True)
    w("\n## 4つの期間とも年率も最大下落率も今のルールより良かった形\n")
    w("\n".join(f"- {x}" for x in good) if good else "- なし")
    out(L, a.out)


def step_fn(feats, k, th, fr):
    def f(s, d):
        ff = feats[s]
        v = ff[k][ff["_pos"][d]]
        return fr if (v == v and v < th) else 1.0
    return f


def lin_fn(feats, k, lo, hi):
    def f(s, d):
        ff = feats[s]
        v = ff[k][ff["_pos"][d]]
        if v != v:
            return 1.0
        return float(min(1.0, max(0.5, 0.5 + 0.5 * (v - lo) / (hi - lo))))
    return f


def run(feats, spy, qqq, fn):
    import backtest_onkabu_search as bs
    for f in feats.values():
        if "_pos" not in f:
            f["_pos"] = {d: k for k, d in enumerate(f["date"])}
    res = []
    for name, s0, s1, ex in bs.CONDS:
        days = [d for d in spy["date"] if s0 <= d <= s1]
        sbd = bs.sig_by_day(lt.SIG, ex)
        nred = [0]
        fn2 = None
        if fn is not None:
            def fn2(s, d, _fn=fn):
                v = _fn(s, d)
                if v < 1.0:
                    nred[0] += 1
                return v
        r = sim.simulate(feats, days, sbd, cash_px=qqq, seed=0, collect=True, qtax=True, size_fn=fn2, **lt.CFG)
        c, m = sim.metrics(r["curve"], days)
        res.append((c, m, nred[0]))
    return res


# ---------- 検証2: 台帳を増やす ----------
def light_feats(d, spans, rev_rows=None):
    """台帳に要る特徴だけ（速い版）。spans: 構成銘柄だった期間（None ならいつも対象）"""
    c = np.array(d["c"], float)
    if len(c) < 300:
        return None
    v = np.array(d["v"], float)
    f = {"date": d["date"], "o": np.array(d["o"], float), "c": c, "r126": ol.ret(c, 126)}
    hi = ol.roll_max(c, 252)
    f["nh"] = c >= hi * 0.999
    f["ma50"] = c / ol.sma(c, 50)
    f["dev50"] = f["ma50"] - 1
    with np.errstate(invalid="ignore"):
        f["liq"] = (c >= 5) & (ol.sma(c * v, 50) >= 5e6)
    f["member"] = np.ones(len(c), bool) if spans is None else np.array([is_member(spans, x) for x in d["date"]])
    if rev_rows is not None:
        f["rev"], f["racc"] = ol.rev_by_day(d["date"], rev_rows)
    return f


def load_joined(sym):
    """2012年までは long/era1999 の株価、2013年からはバックテストの株価をつなぐ（2013年の重なりは同じ値であることを確かめた）"""
    e = load_prices(ERA, sym)
    c = load_prices(DEFAULT_CACHE, sym)
    if not e:
        return c
    if not c:
        return e
    out = {k: [] for k in e}
    for i, d in enumerate(e["date"]):
        if d < c["date"][0]:
            for k in e:
                out[k].append(e[k][i])
    for i in range(len(c["date"])):
        for k in c:
            out[k].append(c[k][i])
    return out


def era_members():
    m = {}
    for r in csv.DictReader(open(os.path.join(ERA, "members.csv"))):
        m.setdefault(r["ticker"], []).append((r["start_date"], r["end_date"] or "9999-12-31"))
    return m


def breadth_from(feats_all, dates, minn=300):
    """feats_all: {sym: 特徴（c・member）}。日ごとのS&P500の50日線・200日線より上の割合（数える銘柄が minn 未満の日は NaN）"""
    idx = {d: k for k, d in enumerate(dates)}
    up50, up200, n50, n200 = (np.zeros(len(dates)) for _ in range(4))
    for f in feats_all.values():
        c = f["c"]
        m50, m200 = ol.sma(c, 50), ol.sma(c, 200)
        k = np.array([idx.get(d, -1) for d in f["date"]])
        ok = (k >= 0) & f["member"]
        for m_, up, n in ((m50, up50, n50), (m200, up200, n200)):
            a = ok & ~np.isnan(m_)
            np.add.at(n, k[a], 1)
            np.add.at(up, k[a], (c[a] > m_[a]).astype(float))
    with np.errstate(invalid="ignore", divide="ignore"):
        b50 = np.where(n50 >= minn, up50 / n50, np.nan)
        b200 = np.where(n200 >= minn, up200 / n200, np.nan)
    return dict(zip(dates, b50)), dict(zip(dates, b200))


def put_breadth(feats, b50, b200):
    for f in feats.values():
        f["br50"] = np.array([b50.get(d, np.nan) for d in f["date"]])
        f["br200"] = np.array([b200.get(d, np.nan) for d in f["date"]])


def month_boot(rows, k, med, n=2000, seed=1):
    """月ごとにまとめて選び直すブートストラップ。高い側の1件平均−低い側の1件平均の95%の範囲"""
    by = {}
    for r in rows:
        by.setdefault(r["date"][:7], []).append(r)
    months = list(by)
    rnd = random.Random(seed)
    diffs = []
    for _ in range(n):
        smp = [r for mth in (rnd.choice(months) for _ in months) for r in by[mth]]
        hi = [r["ret"] for r in smp if r[k] > med]
        lo = [r["ret"] for r in smp if r[k] <= med]
        if hi and lo:
            diffs.append(st.mean(hi) - st.mean(lo))
    diffs.sort()
    return diffs[int(0.025 * len(diffs))], diffs[int(0.975 * len(diffs)) - 1], sum(1 for x in diffs if x > 0) / len(diffs)


def report(w, title, rows, groups):
    rows = [r for r in rows if r["br50"] == r["br50"] and r["br200"] == r["br200"]]
    nm = len({r["date"][:7] for r in rows})
    w(f"\n## {title}\n")
    w(f"件数 {len(rows)}（合図が出た月 {nm}）: {lt.summ(rows)}（件数 | 2倍 | 損切り | 1件平均 | 中央値）\n")
    for k, lab in BR:
        med = st.median(r[k] for r in rows)
        lo = [r for r in rows if r[k] <= med]
        hi = [r for r in rows if r[k] > med]
        b = month_boot(rows, k, med)
        w(f"\n### {lab}（この台帳の中央値 {med * 100:.1f}%）\n")
        w("| 区分 | 件数 | 2倍 | 損切り | 1件平均 | 中央値 |")
        w("|---|---|---|---|---|---|")
        w(f"| 低い側 | {lt.summ(lo)} |")
        w(f"| 高い側 | {lt.summ(hi)} |")
        qs = np.percentile([r[k] for r in rows], [20, 40, 60, 80])
        edges = [-np.inf, *qs, np.inf]
        for j in range(5):
            sel = [r for r in rows if edges[j] < r[k] <= edges[j + 1]]
            w(f"| 5つに分けた{j + 1}番目（{'〜' if j == 0 else f'{edges[j] * 100:.0f}%〜'}{'' if j == 4 else f'{edges[j + 1] * 100:.0f}%'}） | {lt.summ(sel)} |")
        w(f"\n高い側−低い側の1件平均の差: {(st.mean(r['ret'] for r in hi) - st.mean(r['ret'] for r in lo)) * 100:+.1f}ポイント"
          f"（月ごとにまとめたブートストラップの95%の範囲 {b[0] * 100:+.1f}〜{b[1] * 100:+.1f}ポイント、差がプラスになった割合 {b[2] * 100:.0f}%）\n")
        w("| 年 | 低い側 件数 | 1件平均 | 高い側 件数 | 1件平均 | 高い側の方が良い |")
        w("|---|---|---|---|---|---|")
        nb = ng = 0
        for g, y0, y1 in groups:
            rs = [r for r in rows if y0 <= int(r["date"][:4]) <= y1]
            l_ = [r["ret"] for r in rs if r[k] <= med]
            h_ = [r["ret"] for r in rs if r[k] > med]
            ok = ""
            if l_ and h_:
                ng += 1
                if st.mean(h_) > st.mean(l_):
                    nb += 1
                    ok = "はい"
                else:
                    ok = "いいえ"
            w(f"| {g} | {len(l_)} | {f'{st.mean(l_) * 100:+.1f}%' if l_ else '—'} | {len(h_)} | {f'{st.mean(h_) * 100:+.1f}%' if h_ else '—'} | {ok} |")
        w(f"\n両方の側に合図がある年のまとまり {ng} のうち、高い側の方が良かったのは {nb}。")
        print("\n".join(w.__self__[-12:]), flush=True)


def cmd_ledger(a):
    parts = a.parts
    L = []
    w = L.append
    G15 = [("2015〜2020年", 2015, 2020), ("2021年", 2021, 2021), ("2022〜2024年", 2022, 2024), ("2025年", 2025, 2025), ("2026年", 2026, 2026)]
    G00 = [("2000〜2002年", 2000, 2002), ("2003〜2007年", 2003, 2007), ("2008〜2009年", 2008, 2009), ("2010〜2014年", 2010, 2014)]
    # 2015年〜のS&P500
    mem = load_members(DEFAULT_CACHE)
    spf = {}
    for s, sp in mem.items():
        d = load_prices(DEFAULT_CACHE, s)
        if d:
            f = light_feats(d, sp)
            if f:
                spf[s] = f
    spy = load_prices(DEFAULT_CACHE, "SPY")
    b50, b200 = breadth_from(spf, spy["date"])
    put_breadth(spf, b50, b200)
    w(f"株価の最終日: {spy['date'][-1]}。合図＝6か月で+100%以上・52週高値の更新（売上の条件はEだけ）。売り方は今のルール（2倍・−30%・189取引日、合図の翌日の寄り付きで買う）。資金の制約なし。")
    w("「1件平均」は1件ごとの値上がり率の平均。年のまとまりの分け方の中央値は、その台帳全体の中央値。")
    if "B" in parts:
        rows_b = lt.ledger(spf, "2015-01-02", "9999", SIG_NOREV)
        report(w, "B: 2015年〜 S&P500（その日の構成銘柄）、売上の条件なし", rows_b, G15)
    # S&P500の外も
    if "C" in parts:
        cmd_wide(w, mem, spf, b50, b200, G15)
    if "D" in parts or "E" in parts:
        cmd_era(w, G00, parts)
    out(L, a.out)


def cmd_wide(w, mem, spf, b50, b200, G15):
    import json
    uni = json.load(open(os.path.join(DEFAULT_CACHE, "universe.json")))
    wide = {}
    for s in uni:
        if s in spf:
            f = dict(spf[s])
            f["member"] = np.ones(len(f["c"]), bool)
            wide[s] = f
            continue
        d = load_prices(DEFAULT_CACHE, s)
        if d:
            f = light_feats(d, None)
            if f:
                wide[s] = f
    put_breadth({k: v for k, v in wide.items() if k not in spf}, b50, b200)
    rows_c = lt.ledger(wide, "2015-01-02", "9999", SIG_NOREV, mask_key="liq")
    nsp = sum(1 for r in rows_c if r["sym"] in mem)
    report(w, f"C: 2015年〜 S&P500の外も（業種付きの{len(wide)}銘柄・株価5ドル以上・50日の平均売買代金500万ドル以上）、売上の条件なし（{len(rows_c)}件のうちS&P500に入ったことがある銘柄 {nsp}件）", rows_c, G15)


def cmd_era(w, G00, parts):
    # 2000〜2014年（当時の構成銘柄）
    em = era_members()
    eraf = {}
    for s, sp in em.items():
        if max(e for _, e in sp) < "1999-01-01":
            continue
        d = load_joined(s)
        if d:
            f = light_feats(d, sp)
            if f:
                eraf[s] = f
    edates = sorted({d for f in eraf.values() for d in f["date"] if d <= "2015-12-31"})
    e50, e200 = breadth_from(eraf, edates, minn=200)   # 2000〜2007年は株価のある当時の構成銘柄が230〜290しかないため（2026-12-07）
    put_breadth(eraf, e50, e200)
    rows_d = lt.ledger(eraf, "2000-01-03", "2014-12-31", SIG_NOREV)
    if "D" in parts:
        report(w, f"D: 2000〜2014年 当時のS&P500の構成銘柄（{len(eraf)}銘柄、株価のない上場廃止の銘柄は入らない）、売上の条件なし（参考）", rows_d, G00)
    # 2010〜2014年、売上の条件あり
    revf = {}
    for s, f in eraf.items():
        rr = ol.load_rev_rows(s)
        if rr:
            g = dict(f)
            g["rev"], g["racc"] = ol.rev_by_day(f["date"], rr)
            revf[s] = g
    rows_e = lt.ledger(revf, "2010-01-04", "2014-12-31", lt.SIG)
    if "E" in parts:
        report(w, f"E: 2010〜2014年 S&P500、売上の条件あり（売上の記録がある{len(revf)}銘柄だけ。2015年以降も構成銘柄だった会社に偏る。参考）", rows_e,
               [("2010〜2011年", 2010, 2011), ("2012〜2014年", 2012, 2014)])


def out(L, path):
    txt = "\n".join(L) + "\n"
    if path:
        open(path, "w", encoding="utf-8").write(txt)
    print(txt)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["size", "ledger"])
    ap.add_argument("--out")
    ap.add_argument("--parts", default="BCDE", help="ledger で出す台帳（B・C・D・E の組み合わせ）")
    ap.add_argument("--const-only", action="store_true", help="size で、いつも同じ割合で買う比べる相手だけを出す")
    a = ap.parse_args()
    {"size": cmd_size, "ledger": cmd_ledger}[a.cmd](a)


if __name__ == "__main__":
    main()
