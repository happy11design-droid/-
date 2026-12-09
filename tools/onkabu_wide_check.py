#!/usr/bin/env python3
"""恩株ツール: 惜しかった2つの形を、台帳の件数を増やして確かめる（2026-12-09 ユーザーの指示「検証できてない案件は全て検証して」）

1. O25（業種のバブル）: 合図の日に、その銘柄の業種（インダストリー）の等金額平均の2年の上昇が、S&P500の2年の上昇より+100ポイント以上なら見送る
   （Greenwood ほか 2019。業種が2年で市場比+100%以上上げた後は大きく下げる割合が高い）。
   2015年以降の4期間の資金の計算では、2021年〜・NVDAを除く2期間で年率と最大下落率が良く、2015〜2020年は一度も働かなかった（同じ成績）。
2. 損切りを+40%の後に買値へ引き上げる形（2026-12-07 の B。onkabu_next_test.py be）: 前の台帳では働いた10件のうち8件が2026年7月に集中していた。

どちらも、別の銘柄・別の時期でも同じ向きかを、資金の制約なしの台帳で数える:
  B: 2015年〜 S&P500（その日の構成銘柄）、売上の条件なし
  C: 2015年〜 S&P500の外も（業種付きの銘柄・株価5ドル以上・50日の平均売買代金500万ドル以上）、売上の条件なし
  D: 2000〜2014年 当時のS&P500の構成銘柄（long/era1999）、売上の条件なし（参考。CLAUDE.md: 2014年以前は参考）
合図はどれも 6か月で+100%以上・52週高値の更新。売り方は今のルール（2倍・−30%・189取引日、合図の翌日の寄り付きで買う）。
業種の指数は、その台帳の構成銘柄（B・C は2015年以降のS&P500の構成銘柄、D は当時の構成銘柄）の等金額平均で、3銘柄以上の日だけ。

使い方: python3 tools/onkabu_wide_check.py [--out ファイル]
"""
import argparse
import datetime as dt
import json
import os
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import onkabu_breadth_test as obt
import onkabu_sim as sim
import onkabu_lib as ol
from backtest_lib import DEFAULT_CACHE, load_prices, load_members

SIG = obt.SIG_NOREV


def industry_map(base):
    u = json.load(open(os.path.join(base, "universe.json")))
    p = os.path.join(base, "industry_extra.json")
    if os.path.exists(p):
        for k, v in json.load(open(p)).items():
            u.setdefault(k, v)
    return {k: v.get("industry") for k, v in u.items()}


def industry_index(feats, dates, ind):
    """{業種: 日ごとの等金額平均の指数}（その日の構成銘柄で、3銘柄以上の日だけ。少ない日は前の日のまま）"""
    idx = {d: k for k, d in enumerate(dates)}
    groups = {}
    for s, f in feats.items():
        g = ind.get(s)
        if g:
            groups.setdefault(g, []).append(s)
    out = {}
    for g, syms in groups.items():
        tot = np.zeros(len(dates))
        cnt = np.zeros(len(dates))
        for s in syms:
            f = feats[s]
            c = f["c"]
            k = np.array([idx.get(d, -1) for d in f["date"]])
            r = np.insert(c[1:] / c[:-1] - 1, 0, 0.0)
            ok = (k >= 0) & f["member"] & (np.arange(len(c)) >= 1)
            np.add.at(tot, k[ok], r[ok])
            np.add.at(cnt, k[ok], 1)
        avg = np.where(cnt >= 3, tot / np.maximum(cnt, 1), 0.0)
        out[g] = (np.cumprod(1 + avg), cnt)
    return out


def excess2y(ind_idx, mkt, dates, sym, ind, d, n=504):
    """業種の2年の上昇 − 市場の2年の上昇（その日の業種の銘柄が3未満なら None）"""
    g = ind.get(sym)
    if not g or g not in ind_idx:
        return None
    k = dates.index(d) if d in dates else None
    if k is None or k < n:
        return None
    lv, cnt = ind_idx[g]
    if cnt[k] < 3:
        return None
    return (lv[k] / lv[k - n] - 1) - (mkt[k] / mkt[k - n] - 1)


def ledger2(feats, start, end, mask_key=None, be=0.40):
    """台帳（lt.ledger と同じ決まり）に、+be の後に損切りを買値へ引き上げた場合の結果（be_how・be_ret）も付ける"""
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
            res = {}
            for mode in ("base", "be"):
                how, k_end, armed = "保有中", len(D) - 1, False
                for k in range(j, len(D)):
                    if c[k] >= 2 * px:
                        how, k_end = "2倍", k
                        break
                    if c[k] <= px * 0.7:
                        how, k_end = "損切り", k
                        break
                    if mode == "be" and armed and c[k] <= px:
                        how, k_end = "引き上げた損切り", k
                        break
                    if k - j >= 189:
                        how, k_end = "期限", k
                        break
                    if mode == "be" and c[k] >= px * (1 + be):
                        armed = True
                res[mode] = (how, k_end, c[k_end] * (1 - sim.COST) / px - 1)
            how, k_end, ret = res["base"]
            rows.append({"sym": s, "date": D[i], "how": how, "ret": ret, "end": D[k_end],
                         "be_how": res["be"][0], "be_ret": res["be"][2]})
            free_from = k_end + 1
    rows.sort(key=lambda r: r["date"])
    return rows


def summ(rs, key="ret", howk="how"):
    if not rs:
        return "0 | — | — | — | —"
    n = len(rs)
    return (f"{n} | {sum(1 for r in rs if r[howk] == '2倍') / n * 100:.0f}% | {sum(1 for r in rs if r[howk] == '損切り') / n * 100:.0f}% | "
            f"{st.mean(r[key] for r in rs) * 100:+.1f}% | {st.median(r[key] for r in rs) * 100:+.1f}%")


def report(w, title, rows, groups, ind_idx, mkt, dates, ind):
    w(f"\n## {title}\n")
    for r in rows:
        r["ex2"] = excess2y(ind_idx, mkt, dates, r["sym"], ind, r["date"])
    w("### O25 業種のバブル（業種の2年の上昇−市場の2年の上昇）\n")
    w("| 期間 | しきい値 | 残す: 件数 | 2倍 | 損切り | 平均 | 中央値 | 見送る: 件数 | 2倍 | 損切り | 平均 | 中央値 |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for th in (0.5, 1.0):
        for lab, y0, y1 in [("全部", 0, 9999)] + groups:
            rs = [r for r in rows if y0 <= int(r["date"][:4]) <= y1]
            keep = [r for r in rs if not (r["ex2"] is not None and r["ex2"] >= th)]
            drop = [r for r in rs if r["ex2"] is not None and r["ex2"] >= th]
            w(f"| {lab} | +{th * 100:.0f}pt | {summ(keep)} | {summ(drop)} |")
    drop = [r for r in rows if r["ex2"] is not None and r["ex2"] >= 1.0]
    w("\n見送る合図（+100pt）: " + ("、".join(f"{r['sym']} {r['date'][:7]}（{r['how']} {r['ret'] * 100:+.0f}%）" for r in drop) or "なし"))
    nn = sum(1 for r in rows if r["ex2"] is None)
    w(f"\n業種の指数がない合図（業種が分からない・業種の銘柄が3未満・2年分の株価がない）: {nn}件（残す側に入れた）")
    # 損切りの引き上げ
    w("\n### 損切りを+40%の後に買値へ引き上げる形\n")
    ch = [r for r in rows if r["be_how"] != r["how"] or abs(r["be_ret"] - r["ret"]) > 1e-9]
    w("| 期間 | 件数 | 働いた件数 | 今のルールで損切り→引き上げで救った | 今のルールで2倍→引き上げで切った | 期限→引き上げ | 1件平均（今のルール） | 1件平均（引き上げ） |")
    w("|---|---|---|---|---|---|---|---|")
    for lab, y0, y1 in [("全部", 0, 9999)] + groups:
        rs = [r for r in rows if y0 <= int(r["date"][:4]) <= y1]
        c_ = [r for r in ch if y0 <= int(r["date"][:4]) <= y1]
        if not rs:
            continue
        w(f"| {lab} | {len(rs)} | {len(c_)} | {sum(1 for r in c_ if r['how'] == '損切り')} | {sum(1 for r in c_ if r['how'] == '2倍')} | "
          f"{sum(1 for r in c_ if r['how'] == '期限')} | {st.mean(r['ret'] for r in rs) * 100:+.1f}% | {st.mean(r['be_ret'] for r in rs) * 100:+.1f}% |")
    months = {}
    for r in ch:
        months.setdefault(r["end"][:7] if r["how"] != "保有中" else r["date"][:7], []).append(r)
    w("\n働いた売買（引き上げの売りの月ごと）: " + ("、".join(
        f"{m}: " + "・".join(f"{r['sym']}（{r['how']} {r['ret'] * 100:+.0f}%→{r['be_ret'] * 100:+.0f}%）" for r in v) for m, v in sorted(months.items())) or "なし"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    a = ap.parse_args()
    L = []
    w = L.append
    G15 = [("2015〜2020年", 2015, 2020), ("2021〜2022年", 2021, 2022), ("2023〜2024年", 2023, 2024), ("2025年", 2025, 2025), ("2026年", 2026, 2026)]
    G00 = [("2000〜2002年", 2000, 2002), ("2003〜2007年", 2003, 2007), ("2008〜2009年", 2008, 2009), ("2010〜2014年", 2010, 2014)]
    mem = load_members(DEFAULT_CACHE)
    spf = {}
    for s, sp in mem.items():
        d = load_prices(DEFAULT_CACHE, s)
        if d:
            f = obt.light_feats(d, sp)
            if f:
                spf[s] = f
    spy = load_prices(DEFAULT_CACHE, "SPY")
    dates = spy["date"]
    ind = industry_map(DEFAULT_CACHE)
    ind_idx = industry_index(spf, dates, ind)
    mkt = np.array(spy["c"], float)
    w(f"# 恩株ツール: 業種のバブル（O25）と損切りの引き上げ（+40%）を、台帳を広げて確かめる（{dt.date.today()}、株価の最終日 {dates[-1]}）")
    w("\n合図＝6か月で+100%以上・52週高値の更新（売上の条件なし）。売り方は今のルール（2倍・−30%・189取引日、翌朝の寄りで買う）。資金の制約なし。")
    rows_b = ledger2(spf, "2015-01-02", "9999")
    report(w, f"B: 2015年〜 S&P500（その日の構成銘柄）、売上の条件なし（{len(rows_b)}件）", rows_b, G15, ind_idx, mkt, dates, ind)
    print("\n".join(L), flush=True)
    # C: S&P500の外も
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
            f = obt.light_feats(d, None)
            if f:
                wide[s] = f
    rows_c = ledger2(wide, "2015-01-02", "9999", mask_key="liq")
    rows_c = [r for r in rows_c if r["sym"] not in mem]
    report(w, f"C: 2015年〜 S&P500に入ったことがない銘柄だけ（業種付き・株価5ドル以上・50日の平均売買代金500万ドル以上）、売上の条件なし（{len(rows_c)}件。業種の指数はS&P500の構成銘柄で作る）",
           rows_c, G15, ind_idx, mkt, dates, ind)
    print("\n".join(L[-40:]), flush=True)
    # D: 2000〜2014年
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
    gs = json.load(open(os.path.join(DEFAULT_CACHE, "long", "index", "^GSPC_full.json")))
    gsd = [r[0] for r in gs if r[0] >= "1997-01-01"]
    gsc = np.array([r[4] for r in gs if r[0] >= "1997-01-01"], float)
    ind_e = industry_map(obt.ERA)
    for k_, v_ in ind.items():
        ind_e.setdefault(k_, v_)
    idx_e = industry_index(eraf, gsd, ind_e)
    rows_d = ledger2(eraf, "2000-01-03", "2014-12-31")
    report(w, f"D: 2000〜2014年 当時のS&P500の構成銘柄（{len(eraf)}銘柄、株価のない上場廃止の銘柄は入らない）、売上の条件なし（{len(rows_d)}件。参考）",
           rows_d, G00, idx_e, gsc, gsd, ind_e)
    txt = "\n".join(L)
    if a.out:
        open(a.out, "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
