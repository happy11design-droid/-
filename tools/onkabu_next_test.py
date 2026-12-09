#!/usr/bin/env python3
"""恩株ツールの次の検証（2026-12-07 ユーザーの指示「検証して」。reports/AI米国株 発信者の手法と改善策.md の優先2・4・5）

比べる相手はいつも今の採用ルール（4,500ドル・1銘柄・2倍で55.7%を売って恩株・−30%・189取引日・6か月の上昇が大きい順・
待っている現金はQQQ、QQQの税・手数料込み）。4つの期間（2015〜2020年／2021年〜／2015年〜NVDAを除く／2019年〜NVDAを除く）。

robust  … 少ない売買で判断する手順（下の4つ）を、候補に当てる。候補は金額や恩株の売り方だけを変える形なので、
          どの合図を買うか（売買の並び）は今のルールと同じになる。
   (a) 上位の当たりを除く: 今のルールで一番もうかった売買を1・2・3件、その期間の合図から除いて（合図の日から手じまいの日まで）、
       今のルールと候補の両方を計算し直し、候補の優位（年率の差・最大下落率の差）が残るか
   (b) ランダムに同じ回数: 候補が売買ごとに付けた金額の割合を、その期間の売買の間でランダムに入れ替える形を N 回作り
       （減らす回数と減らし方は同じで、どの売買を減らすかだけがランダム）、候補の年率・最大下落率がその分布のどこにいるか（上位5%に入るか）
   (c) 近い値: しきい値を前後に動かした形（候補を含む5つ）の、今のルールとの差の中央値と下から25%
   (d) 月ごとの引き直し: 今のルールと候補の日々の資産の動きを、月を単位に同じ月の組で10,000回引き直し、
       年率の差と最大下落率の差が両方とも候補の方が良くなる割合
onk     … 恩株（2倍で55.7%を売った残り）に売る条件を付ける（52週高値から−X%、200日線割れ）。まず台帳で、次に資金で回す。
vol     … 合図の銘柄の値動きの大きさ（直近60日・126日の日々の値動きの年率）で買う金額を減らす（基準÷その銘柄の値、1倍まで）。
          基準は2015〜2020年の合図の日の値の25・50・75パーセンタイル（成績を見ずに決める）。

back    … A: 恩株を売った後に買い戻す形（売った代金はその銘柄の分として別にQQQで持ち、52週高値の更新か200日線の上への戻りで全額を買い戻す）
be      … B: 終値で+X%以上になった後は、損切りを買値（または50日線割れ）に引き上げる形
more    … A・Bの補足（Aの売りと買い戻しの値段、Bを資金の制約なしの台帳で）

使い方: python3 tools/onkabu_next_test.py robust|onk|vol|back|be [--draws 1000] [--out ファイル]
"""
import argparse
import datetime as dt
import os
import random
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import backtest_onkabu_search as bs
import onkabu_lib as ol
import onkabu_sim as sim
import onkabu_ledger_test as lt
from backtest_lib import DEFAULT_CACHE, load_prices

G = {}


def setup():
    members, spy, feats = bs.load_all()
    qd = load_prices(DEFAULT_CACHE, "QQQ")
    qqq = dict(zip(qd["date"], qd["c"]))
    bs._init(feats, spy, qqq)
    b50, b200 = lt.add_breadth(feats, spy)
    for f in feats.values():
        f["_pos"] = {d: k for k, d in enumerate(f["date"])}
        f["ma200r"] = f["c"] / ol.sma(f["c"], 200)
        lr = np.insert(np.diff(np.log(f["c"])), 0, np.nan)
        for n in (60, 126):
            v = np.full(len(lr), np.nan)
            if len(lr) > n:
                cs = np.cumsum(np.nan_to_num(lr))
                cs2 = np.cumsum(np.nan_to_num(lr) ** 2)
                s1 = cs[n:] - cs[:-n]
                s2 = cs2[n:] - cs2[:-n]
                v[n:] = np.sqrt(np.maximum(s2 / n - (s1 / n) ** 2, 0) * 252)
            f[f"vol{n}"] = v
    G.update(spy=spy, feats=feats, qqq=qqq, b200=b200)
    return spy, feats, qqq


def period_inputs(cond, drop=()):
    """その期間の日・合図・使う銘柄だけの特徴（速くするため）。drop: [(銘柄, 開始の日, 終わりの日)] の合図を除く"""
    name, s0, s1, ex = cond
    spy, feats = G["spy"], G["feats"]
    days = [d for d in spy["date"] if s0 <= d <= s1]
    sbd = bs.sig_by_day(lt.SIG, ex)
    if drop:
        sbd2 = {}
        for d, syms in sbd.items():
            kept = [s for s in syms if not any(s == ds and a <= d <= b for ds, a, b in drop)]
            if kept:
                sbd2[d] = kept
        sbd = sbd2
    syms = {s for v in sbd.values() for s in v}
    return days, sbd, {s: feats[s] for s in syms}


def run1(cond, size_fn=None, onk_exit=None, drop=(), want_curve=False, onk_side=False, kw=None):
    days, sbd, fs = period_inputs(cond, drop)
    calls = []
    fn2 = None
    if size_fn is not None:
        def fn2(s, d):
            v = size_fn(s, d)
            calls.append((s, d, v))
            return v
    else:
        def fn2(s, d):
            calls.append((s, d, 1.0))
            return 1.0
    kw2 = dict(kw or {})   # 2026-12-09: 案が今のルールの設定（stop・T など）を変えるときは、案の値を使う
    cfg = {**lt.CFG, **{k: kw2.pop(k) for k in list(kw2) if k in lt.CFG}}
    r = sim.simulate(fs, days, sbd, cash_px=G["qqq"], seed=0, collect=True, qtax=True, size_fn=fn2, onk_exit=onk_exit, onk_side=onk_side, **kw2, **cfg)
    c, m = sim.metrics(r["curve"], days)
    out = {"cagr": c, "mdd": m, "log": r["log"], "calls": calls, "n_red": sum(1 for x in calls if x[2] < 1.0)}
    if want_curve:
        out["curve"] = r["curve"]
        out["days"] = days
    return out


def run4(size_fn=None, onk_exit=None, drops=None, want_curve=False, onk_side=False, kw=None):
    return [run1(c, size_fn, onk_exit, (drops or {}).get(c[0], ()), want_curve, onk_side, kw) for c in bs.CONDS]


def cells(res):
    return " | ".join(f"{r['cagr'] * 100:.1f}%（{r['mdd'] * 100:.0f}%）" for r in res)


def better(res, base):
    nc = sum(1 for r, b in zip(res, base) if r["cagr"] > b["cagr"] + 1e-9)
    nm = sum(1 for r, b in zip(res, base) if r["mdd"] < b["mdd"] - 1e-9)
    return nc, nm


def head(extra=""):
    return ("| 形 | " + " | ".join(f"{c[0]} 年率（最大下落率）" for c in bs.CONDS) + f" | 年率が良い期間 | 最大下落率が良い期間{extra} |",
            "|---|" + "---|" * (len(bs.CONDS) + 2 + (1 if extra else 0)))


# ---------- 少ない売買で判断する手順 ----------
def top_trades(base_res, k):
    """各期間の今のルールの売買のうち、倍率の大きい順に k 件（銘柄, 合図の日の目安, 手じまいの日）"""
    drops = {}
    for cond, r in zip(bs.CONDS, base_res):
        tr = [x for x in r["log"] if x[4] in ("2倍", "損切り", "時間", "上場廃止")]
        tr.sort(key=lambda x: -x[3])
        sigd = {s: d for s, d, v in r["calls"]}
        out = []
        for s, d0, d1, mult, why in tr[:k]:
            start = max((d for ss, d, v in r["calls"] if ss == s and d < d0), default=d0)
            out.append((s, start, d1))
        drops[cond[0]] = out
    return drops


def boot_month(cb, cc, days, n=10000, seed=7):
    """月を単位に同じ月の組を引き直し、候補の年率が高く、かつ最大下落率が小さい割合"""
    cb, cc = np.array(cb), np.array(cc)
    rb = cb[1:] / cb[:-1]
    rc = cc[1:] / cc[:-1]
    mon = np.array([d[:7] for d in days[1:]])
    ms = sorted(set(mon))
    idx = [np.nonzero(mon == m)[0] for m in ms]
    rng = np.random.default_rng(seed)
    yrs = len(rb) / 252
    win_c = win_m = win_both = 0
    for _ in range(n):
        pick = rng.integers(0, len(ms), len(ms))
        ii = np.concatenate([idx[j] for j in pick])
        eb = np.cumprod(rb[ii])
        ec = np.cumprod(rc[ii])
        gb = eb[-1] ** (1 / yrs) - 1
        gc = ec[-1] ** (1 / yrs) - 1
        mb = np.max(1 - eb / np.maximum.accumulate(np.maximum(eb, 1.0)))
        mc = np.max(1 - ec / np.maximum.accumulate(np.maximum(ec, 1.0)))
        a, b = gc > gb, mc < mb
        win_c += a
        win_m += b
        win_both += a and b
    return win_c / n, win_m / n, win_both / n


def robust(w, name, size_fn=None, onk_exit=None, neighbors=(), rand_frac=None, draws=1000, kw=None):
    """候補 name（size_fn か onk_exit）に4つの手順を当てて、表を w に書く"""
    base = run4(want_curve=True)
    cand = run4(size_fn, onk_exit, want_curve=True, kw=kw)
    w(f"\n### 手順を当てた候補: {name}\n")
    h1, h2 = head()
    w(h1)
    w(h2)
    w(f"| 今のルール | {cells(base)} | — | — |")
    nc, nm = better(cand, base)
    w(f"| {name} | {cells(cand)} | {nc}/4 | {nm}/4 |")
    # (a)
    w("\n**(a) 上位の当たりを除く**（今のルールで倍率が一番大きかった売買を、その期間の合図から除いて両方を計算し直す。数字は候補−今のルール: 年率の差／最大下落率の差（マイナスが良い））\n")
    w("| 除いた数 | " + " | ".join(c[0] for c in bs.CONDS) + " | 両方良い期間 | 除いた売買（2015年〜NVDAを除く） |")
    w("|---|" + "---|" * (len(bs.CONDS) + 2))
    for k in (0, 1, 2, 3):
        drops = top_trades(base, k) if k else None
        b_ = run4(drops=drops) if k else base
        c_ = run4(size_fn, onk_exit, drops=drops, kw=kw) if k else cand
        nb = sum(1 for r, b in zip(c_, b_) if r["cagr"] > b["cagr"] + 1e-9 and r["mdd"] < b["mdd"] - 1e-9)
        lab = "、".join(f"{s} {a[:7]}" for s, a, b in (drops or {}).get(bs.CONDS[2][0], []))
        w(f"| {k} | " + " | ".join(f"{(r['cagr'] - b['cagr']) * 100:+.1f}pt／{(r['mdd'] - b['mdd']) * 100:+.0f}pt" for r, b in zip(c_, b_)) + f" | {nb}/4 | {lab or '—'} |")
        print(w.__self__[-1], flush=True)
    # (b)
    if rand_frac is not None:
        w(f"\n**(b) ランダムに同じ回数**（候補が売買ごとに付けた金額の割合（{rand_frac}）を、その期間の売買の間でランダムに入れ替える形を{draws}回。"
          "減らす回数と減らし方は同じで、どの売買を減らすかだけがランダム。「上回った割合」は、ランダムの形が候補より良かった割合（5%以下なら候補は上位5%））\n")
        w("| 期間 | 減らした回数／売買 | 候補 年率 | ランダム 年率の中央値 | ランダムが年率で上回った割合 | 候補 最大下落率 | ランダム 最大下落率の中央値 | ランダムが最大下落率で上回った割合 |")
        w("|---|---|---|---|---|---|---|---|")
        for cond, r in zip(bs.CONDS, cand):
            entries = [(s, d) for s, d, v in r["calls"]]
            mults = [v for s, d, v in r["calls"]]
            k = r["n_red"]
            rnd = random.Random(11)
            cs, ms = [], []
            for _ in range(draws):
                mm = mults[:]
                rnd.shuffle(mm)
                mp = dict(zip(entries, mm))
                rr = run1(cond, size_fn=(lambda s, d, _m=mp: _m.get((s, d), 1.0)))
                cs.append(rr["cagr"])
                ms.append(rr["mdd"])
            pc = sum(1 for x in cs if x >= r["cagr"] - 1e-12) / draws
            pm = sum(1 for x in ms if x <= r["mdd"] + 1e-12) / draws
            w(f"| {cond[0]} | {k}／{len(entries)} | {r['cagr'] * 100:.1f}% | {st.median(cs) * 100:.1f}% | {pc * 100:.0f}% | {r['mdd'] * 100:.0f}% | {st.median(ms) * 100:.0f}% | {pm * 100:.0f}% |")
            print(w.__self__[-1], flush=True)
    # (c)
    if neighbors:
        w("\n**(c) 近い値**（候補を含む近い形の、今のルールとの差。年率の差は大きいほど、最大下落率の差は小さいほど良い）\n")
        w("| 形 | " + " | ".join(f"{c[0]} 年率の差／最大下落率の差" for c in bs.CONDS) + " |")
        w("|---|" + "---|" * len(bs.CONDS))
        diffs = []
        for nb_ in neighbors:
            nm_, fn_, ox_ = nb_[:3]
            rr = run4(fn_, ox_, kw=nb_[3] if len(nb_) > 3 else kw)
            dd = [(r["cagr"] - b["cagr"], r["mdd"] - b["mdd"]) for r, b in zip(rr, base)]
            diffs.append(dd)
            w(f"| {nm_} | " + " | ".join(f"{a * 100:+.1f}pt／{b * 100:+.0f}pt" for a, b in dd) + " |")
        for lab, q in (("中央値", 50), ("下から25%（最大下落率は上から25%）", 25)):
            row = []
            for j in range(len(bs.CONDS)):
                a = np.percentile([d[j][0] for d in diffs], q)
                b = np.percentile([d[j][1] for d in diffs], 100 - q)
                row.append(f"{a * 100:+.1f}pt／{b * 100:+.0f}pt")
            w(f"| **{lab}** | " + " | ".join(row) + " |")
        print("\n".join(w.__self__[-3:]), flush=True)
    # (d)
    w("\n**(d) 月ごとの引き直し**（今のルールと候補の日々の資産の動きを、同じ月の組で10,000回引き直す）\n")
    w("| 期間 | 候補の年率が高い割合 | 候補の最大下落率が小さい割合 | 両方とも候補が良い割合 |")
    w("|---|---|---|---|")
    for cond, b, c in zip(bs.CONDS, base, cand):
        p1, p2, p3 = boot_month(b["curve"], c["curve"], b["days"])
        w(f"| {cond[0]} | {p1 * 100:.0f}% | {p2 * 100:.0f}% | {p3 * 100:.0f}% |")
    print("\n".join(w.__self__[-6:]), flush=True)


# ---------- 候補の形 ----------
def br200_pct(q):
    vals = [v for d, v in G["b200"].items() if "2015-01-02" <= d <= lt.DESIGN_END and v == v]
    return float(np.percentile(vals, q))


def br_fn(th, fr):
    feats = G["feats"]

    def f(s, d):
        ff = feats[s]
        v = ff["br200"][ff["_pos"][d]]
        return fr if (v == v and v < th) else 1.0
    return f


def vol_ref(n, q):
    feats = G["feats"]
    sbd = bs.sig_by_day(lt.SIG, ())
    vals = []
    for d, syms in sbd.items():
        if "2015-01-02" <= d <= lt.DESIGN_END:
            for s in syms:
                v = feats[s][f"vol{n}"][feats[s]["_pos"][d]]
                if v == v:
                    vals.append(v)
    return float(np.percentile(vals, q)), len(vals)


def vol_fn(n, ref):
    feats = G["feats"]

    def f(s, d):
        ff = feats[s]
        v = ff[f"vol{n}"][ff["_pos"][d]]
        return 1.0 if (v != v or v <= ref) else float(ref / v)
    return f


def cmd_robust(a, L):
    w = L.append
    q = 70
    th = br200_pct(q)
    nb = [(f"200日線より上が{br200_pct(p) * 100:.1f}%未満（{p}パーセンタイル）なら0.5倍", br_fn(br200_pct(p), 0.5), None) for p in (60, 65, 70, 75, 80)]
    w("## 1. 少ない売買で判断する手順を、前の検証で一番近かった形に当てる\n")
    robust(w, f"200日線より上が{th * 100:.1f}%未満（{q}パーセンタイル）なら0.5倍", size_fn=br_fn(th, 0.5), neighbors=nb, rand_frac="0.5倍か1倍", draws=a.draws)


def cmd_onk(a, L):
    w = L.append
    feats, spy = G["feats"], G["spy"]
    qq = G["qqq"]
    qd = sorted(qq)
    forms = [("52週高値から−25%", ("hi52", 0.25)), ("52週高値から−30%", ("hi52", 0.30)), ("52週高値から−35%", ("hi52", 0.35)),
             ("52週高値から−40%", ("hi52", 0.40)), ("52週高値から−50%", ("hi52", 0.50)), ("終値が200日線より下", ("ma200", None))]
    # 台帳: 2倍に届いた合図の、2倍の日からデータの最終日まで
    w("## 2. 恩株の残りに売る条件を付ける\n")
    w("### 2-1. 台帳で見る（資金の制約なし。2倍の日の終値から株価の最終日まで、持ち続けた場合と、条件で売ってQQQに置いた場合の倍率。税は入れない）\n")
    last = spy["date"][-1]
    for lab, sig in (("A: 今の合図（売上の条件あり）", lt.SIG), ("B: 売上の条件なし（参考）", {**lt.SIG, "rev": None})):
        rows = [r for r in lt.ledger(feats, "2015-01-02", "9999", sig) if r["how"] == "2倍"]
        w(f"\n#### {lab}: 2倍に届いた {len(rows)} 件\n")
        w("| 売る条件 | 売った件数 | 持ち続けた倍率の中央値 | 条件で売った倍率の中央値 | 条件で売った方が良かった件数 | 対数の差の平均（プラスなら売る方が良い） |")
        w("|---|---|---|---|---|---|")
        for nm, ox in forms:
            hold, ex, nsold, nwin, dl = [], [], 0, 0, []
            for r in rows:
                f = feats[r["sym"]]
                k0 = f["_pos"][r["end"]]
                c0 = f["c"][k0]
                h = f["c"][-1] / c0
                v = h
                for k in range(k0 + 1, len(f["c"])):
                    hit = (f["hi52"][k] <= 1 - ox[1]) if ox[0] == "hi52" else (f["ma200r"][k] < 1.0)
                    if hit:
                        d = f["date"][k]
                        q0 = qq.get(d)
                        q1 = qq[qd[-1]]
                        v = f["c"][k] / c0 * (q1 / q0 if q0 else 1.0)
                        nsold += 1
                        break
                hold.append(h)
                ex.append(v)
                nwin += v > h
                dl.append(np.log(v / h))
            w(f"| {nm} | {nsold} | {st.median(hold):.2f}倍 | {st.median(ex):.2f}倍 | {nwin} | {np.mean(dl):+.3f} |")
        print("\n".join(w.__self__[-9:]), flush=True)
    # 資金で回す
    w("\n### 2-2. 今の採用ルールに足して資金で回す（恩株を売った代金はQQQに戻し、利益に20.315%の税）\n")
    base = run4()
    h1, h2 = head(" | 恩株を売った回数（2015年〜NVDAを除く）")
    w(h1)
    w(h2)
    w(f"| 今のルール（持ち続ける） | {cells(base)} | — | — | 0 |")
    res_all = {}
    for nm, ox in forms:
        rr = run4(onk_exit=ox)
        res_all[nm] = rr
        nc, nmd = better(rr, base)
        nsold = sum(1 for x in rr[2]["log"] if x[4] == "恩株の売り")
        w(f"| {nm} | {cells(rr)} | {nc}/4 | {nmd}/4 | {nsold} |")
        print(w.__self__[-1], flush=True)
    w("\n（恩株を売った代金が次の1銘柄の金額に上乗せされるため、次の売買が大きくなる。売り方の効き目だけを見るため、下で代金を別のQQQに置く形も出す）")
    w("\n### 2-3. 恩株を売った代金を、次の売買に使わず別にQQQで持つ形\n")
    w(h1)
    w(h2)
    w(f"| 今のルール（持ち続ける） | {cells(base)} | — | — | 0 |")
    res2 = {}
    for nm, ox in forms:
        rr = run4(onk_exit=ox, onk_side=True)
        res2[nm] = rr
        nc, nmd = better(rr, base)
        nsold = sum(1 for x in rr[2]["log"] if x[4] == "恩株の売り")
        w(f"| {nm}（代金は別のQQQ） | {cells(rr)} | {nc}/4 | {nmd}/4 | {nsold} |")
        print(w.__self__[-1], flush=True)
    best = [nm for nm, rr in res_all.items() if better(rr, base) == (4, 4)]
    best2 = [nm for nm, rr in res2.items() if better(rr, base) == (4, 4)]
    w("\n4つの期間とも年率も最大下落率も良い形: " + ("、".join(best + [x + "（代金は別のQQQ）" for x in best2]) if best + best2 else "なし"))
    for nm in best[:1]:
        ox = dict(forms)[nm]
        nb = [(n2, None, o2) for n2, o2 in forms if o2[0] == "hi52"]
        robust(w, f"恩株の残りを {nm} で売る", onk_exit=ox, neighbors=nb, draws=a.draws)


def cmd_vol(a, L):
    w = L.append
    w("## 3. 値動きの大きさで買う金額を減らす（基準÷その銘柄の値動き、1倍まで。残りはQQQ）\n")
    base = run4()
    h1, h2 = head(" | 減らして買った回数（2015年〜NVDAを除く）")
    w(h1)
    w(h2)
    w(f"| 今のルール | {cells(base)} | — | — | 0 |")
    forms = []
    for n in (60, 126):
        for q in (25, 50, 75):
            ref, nv = vol_ref(n, q)
            forms.append((f"直近{n}日の値動き、基準 {ref * 100:.0f}%（2015〜2020年の合図の日の{q}パーセンタイル）", n, ref))
    res_all = {}
    for nm, n, ref in forms:
        rr = run4(vol_fn(n, ref))
        res_all[nm] = (rr, n, ref)
        nc, nmd = better(rr, base)
        w(f"| {nm} | {cells(rr)} | {nc}/4 | {nmd}/4 | {rr[2]['n_red']} |")
        print(w.__self__[-1], flush=True)
    best = [nm for nm, (rr, n, ref) in res_all.items() if better(rr, base) == (4, 4)]
    w("\n4つの期間とも年率も最大下落率も良い形: " + ("、".join(best) if best else "なし"))
    # 一番近かった形（年率が良い期間と最大下落率が良い期間の合計が最大、同点は最大下落率の期間が多い方）に手順を当てる
    near = max(res_all, key=lambda k: (sum(better(res_all[k][0], base)), better(res_all[k][0], base)[1]))
    rr, n, ref = res_all[near]
    w(f"\n一番近かった形（採用の候補ではない。手順を当てて、ランダムに減らした場合と比べる）: {near}")
    nb = [(n2, vol_fn(n_, r_), None) for n2, n_, r_ in forms if n_ == n]
    robust(w, near, size_fn=vol_fn(n, ref), neighbors=nb, rand_frac="基準÷値動き", draws=a.draws)


def cmd_back(a, L):
    """A: 恩株を売った後に買い戻す形（2026-12-07 ユーザーの指示「Aとbを検証」）"""
    w = L.append
    w("## A. 恩株を売った後に買い戻す形（売った代金はその銘柄の分として別にQQQで持ち、条件で全額を買い戻して恩株に戻す。売るたび・QQQを売るたびの利益に20.315%の税）\n")
    base = run4()
    h1, h2 = head(" | 恩株を売った回数／買い戻した回数（2015年〜NVDAを除く）")
    w(h1)
    w(h2)
    w(f"| 今のルール（持ち続ける） | {cells(base)} | — | — | 0／0 |")
    forms = [("52週高値から−25%で売り、52週高値の更新で買い戻す", ("hi52", 0.25), "nh"),
             ("52週高値から−30%で売り、52週高値の更新で買い戻す", ("hi52", 0.30), "nh"),
             ("52週高値から−35%で売り、52週高値の更新で買い戻す", ("hi52", 0.35), "nh"),
             ("52週高値から−50%で売り、52週高値の更新で買い戻す", ("hi52", 0.50), "nh"),
             ("200日線割れで売り、200日線の上に戻ったら買い戻す", ("ma200", None), "ma200"),
             ("200日線割れで売り、52週高値の更新で買い戻す", ("ma200", None), "nh")]
    res = {}
    for nm, ox, bk in forms:
        rr = run4(onk_exit=ox, kw={"onk_back": bk})
        res[nm] = rr
        nc, nmd = better(rr, base)
        lg = rr[2]["log"]
        ns = sum(1 for x in lg if x[4] == "恩株の売り")
        nbk = sum(1 for x in lg if x[4] == "恩株の買い戻し")
        w(f"| {nm} | {cells(rr)} | {nc}/4 | {nmd}/4 | {ns}／{nbk} |")
        print(w.__self__[-1], flush=True)
    best = [nm for nm, rr in res.items() if better(rr, base) == (4, 4)]
    w("\n4つの期間とも年率も最大下落率も良い形: " + ("、".join(best) if best else "なし"))
    # 売りと買い戻しの記録（一番近かった形）
    near = max(res, key=lambda k: (sum(better(res[k], base)), better(res[k], base)[1]))
    w(f"\n一番近かった形の売りと買い戻し: {near}\n")
    for cond, rr in zip(bs.CONDS, res[near]):
        ev = [x for x in rr["log"] if x[4] in ("恩株の売り", "恩株の買い戻し")]
        w(f"- {cond[0]}: " + ("、".join(f"{s} {d}{'売り' if why == '恩株の売り' else '買い戻し'}" for s, d, _, _, why in ev) or "なし"))
    for nm in best[:1]:
        ox, bk = [(o, b) for n2, o, b in forms if n2 == nm][0]
        nb = [(n2, None, o2, {"onk_back": b2}) for n2, o2, b2 in forms if b2 == bk and o2[0] == ox[0]]
        robust(w, nm, onk_exit=ox, neighbors=nb, draws=a.draws, kw={"onk_back": bk})


def cmd_be(a, L):
    """B: 終値で+X%以上になった後は損切りを買値（または50日線割れ）に引き上げる形（2026-12-07）"""
    w = L.append
    w("## B. 終値で+X%以上になった後は、損切りを買値に引き上げる形（2倍で55.7%を売る・−30%・189取引日はそのまま）\n")
    base = run4()
    h1, h2 = head(" | 引き上げた損切りで売った回数（2015年〜NVDAを除く）")
    w(h1)
    w(h2)
    w(f"| 今のルール | {cells(base)} | — | — | 0 |")
    forms = [(f"+{int(x * 100)}%の後は買値で売る", (x, "px", 0.0)) for x in (0.30, 0.40, 0.50, 0.60, 0.75)]
    forms.append(("+50%の後は50日線割れで売る", (0.50, "ma50", 0.0)))
    res = {}
    for nm, be in forms:
        rr = run4(kw={"be_stop": be})
        res[nm] = rr
        nc, nmd = better(rr, base)
        n_ = sum(1 for x in rr[2]["log"] if x[4] == "引き上げた損切り")
        w(f"| {nm} | {cells(rr)} | {nc}/4 | {nmd}/4 | {n_} |")
        print(w.__self__[-1], flush=True)
    best = [nm for nm, rr in res.items() if better(rr, base) == (4, 4)]
    w("\n4つの期間とも年率も最大下落率も良い形: " + ("、".join(best) if best else "なし"))
    near = max(res, key=lambda k: (sum(better(res[k], base)), better(res[k], base)[1]))
    w(f"\n一番近かった形で、引き上げた損切りで売った売買（売った日の終値の買値比と、今のルールでの手じまい）: {near}\n")
    for cond, rr, b in zip(bs.CONDS, res[near], base):
        bl = {(x[0], x[1]): x for x in b["log"] if x[4] in ("2倍", "損切り", "時間", "上場廃止")}
        ev = [x for x in rr["log"] if x[4] == "引き上げた損切り"]
        parts = []
        for s, d0, d1, m, why in ev:
            o = bl.get((s, d0))
            parts.append(f"{s} {d1} {m:.2f}倍" + (f"（今のルール: {o[4]} {o[3]:.2f}倍）" if o else "（今のルールでは買っていない）"))
        w(f"- {cond[0]}: " + ("、".join(parts) or "なし"))
    for nm in best[:1]:
        be = dict(forms)[nm]
        nb = [(n2, None, None, {"be_stop": b2}) for n2, b2 in forms if b2[1] == be[1]]
        robust(w, nm, neighbors=nb, draws=a.draws, kw={"be_stop": be})


def cmd_more(a, L):
    """A・Bの補足: Aの売りと買い戻しの値段、Bを資金の制約なしの台帳で（2026-12-07）"""
    w = L.append
    feats = G["feats"]
    w("## A の補足: 売りと買い戻しの値段（売った日の終値 → 買い戻した日の終値。買い戻しの方が高ければ、同じ株数は戻らない）\n")
    for nm, ox, bk in (("52週高値から−25%で売り、52週高値の更新で買い戻す", ("hi52", 0.25), "nh"),
                       ("200日線割れで売り、200日線の上に戻ったら買い戻す", ("ma200", None), "ma200")):
        w(f"\n### {nm}\n")
        w("| 期間 | 銘柄 | 売った日 | 売った日の終値 | 買い戻した日 | 買い戻した日の終値 | 買い戻し÷売り | 期間の最後の終値（買い戻していない場合） |")
        w("|---|---|---|---|---|---|---|---|")
        for cond in bs.CONDS:
            rr = run1(cond, onk_exit=ox, kw={"onk_back": bk})
            days = period_inputs(cond)[0]
            open_ = {}
            for s_, d, _, v, why in rr["log"]:
                f = feats[s_]
                if why == "恩株の売り":
                    open_.setdefault(s_, []).append((d, f["c"][f["_pos"][d]]))
                elif why == "恩株の買い戻し":
                    d0, c0 = open_[s_].pop(0)
                    w(f"| {cond[0]} | {s_} | {d0} | {c0:.2f} | {d} | {v:.2f} | {v / c0:.2f}倍 | — |")
            for s_, lst in open_.items():
                f = feats[s_]
                ke = max(k for k, dd in enumerate(f["date"]) if dd <= days[-1])
                for d0, c0 in lst:
                    w(f"| {cond[0]} | {s_} | {d0} | {c0:.2f} | — | — | — | {f['c'][ke]:.2f}（{f['c'][ke] / c0:.2f}倍） |")
        print("\n".join(w.__self__[-12:]), flush=True)
    w("\n## B の補足: 資金の制約なしの台帳で、損切りを買値に引き上げた場合（2015年以降の合図。1件 = 合図の翌日の寄り付きで買い、2倍・−30%・189取引日まで）\n")
    w("引き上げた損切りが働いた件数と、その売買の今のルールでの手じまい。差は「引き上げた損切りで売った倍率−今のルールの倍率」"
      "（2倍の売買は2倍の時点の倍率で比べ、その後の恩株の値動きは入れない）。\n")
    for lab, sig in (("A: 今の合図（売上の条件あり）", lt.SIG), ("B: 売上の条件なし（参考）", {**lt.SIG, "rev": None})):
        rows = lt.ledger(feats, "2015-01-02", "9999", sig)
        w(f"\n#### {lab}: {len(rows)} 件\n")
        w("| 形 | 働いた件数 | うち今のルールで2倍 | うち損切り | うち期限・保有中 | 差の合計 | 差の平均 |")
        w("|---|---|---|---|---|---|---|")
        names = {}
        for x in (0.30, 0.40, 0.50, 0.60, 0.75):
            n = n2 = ns = nt = 0
            diffs = []
            names[x] = []
            for r in rows:
                f = feats[r["sym"]]
                j = f["_pos"][r["buy"]]
                px = f["o"][j] * (1 + sim.COST)
                flag = False
                for k in range(j, f["_pos"][r["end"]] + 1):
                    c = f["c"][k]
                    if c >= 2 * px or c <= px * 0.7 or k - j >= lt.CFG["T"]:
                        break
                    if flag and c <= px:
                        n += 1
                        if r["how"] == "2倍":
                            n2 += 1
                        elif r["how"] == "損切り":
                            ns += 1
                        else:
                            nt += 1
                        diffs.append(c * (1 - sim.COST) / px - (1 + r["ret"]))
                        names[x].append(f"{r['sym']} {r['buy']}→{f['date'][k]} {c / px:.2f}倍（今のルール: {r['how']} {1 + r['ret']:.2f}倍）")
                        break
                    if c >= px * (1 + x):
                        flag = True
            w(f"| +{int(x * 100)}%の後は買値で売る | {n} | {n2} | {ns} | {nt} | {sum(diffs):+.2f} | {(st.mean(diffs) if diffs else 0):+.3f} |")
        for x in (0.30, 0.40):
            w(f"\n+{int(x * 100)}%の後は買値で売る形が働いた売買（買った日→売った日、売った倍率）: " + "、".join(names[x]))
        print("\n".join(w.__self__[-10:]), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["robust", "onk", "vol", "back", "be", "more"])
    ap.add_argument("--draws", type=int, default=1000)
    ap.add_argument("--out")
    a = ap.parse_args()
    spy, feats, qqq = setup()
    L = [f"株価の最終日: {spy['date'][-1]}。比べる相手は今の採用ルール（QQQの税・手数料込み）。\n"]
    {"robust": cmd_robust, "onk": cmd_onk, "vol": cmd_vol, "back": cmd_back, "be": cmd_be, "more": cmd_more}[a.cmd](a, L)
    txt = "\n".join(L) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
