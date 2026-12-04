#!/usr/bin/env python3
"""形を乗り換える・資金を複数の形に分ける（2026-12-04 ユーザーの指示「どんどん検証して」）

`--stage opt2` の OPT_EQDUMP（OPT_EQDUMP_ALL=1。形ごと・乱数30通りの日ごとの資金）を読み、次を計算する。
A. 乗り換え: 一定の日数ごとに、それまでの L 取引日の成績（損益、または損益÷最大下落率）が一番良かった形に乗り換える（後知恵なし）。
   乗り換えるたびに0.2%（売りと買いの手数料）を引く。
B. 分ける: 2つ・3つの形に資金を等分し、21取引日ごとに等分に戻す。
どちらも乱数ごとに計算し、中央値を出す。比べる相手は今のルール（OPT_REF の形）。

使い方: python3 tools/meta_forms.py --eq87 eqM_87.json --eqall eqM_all.json --base87 "<今のルールの名前>" --baseall "<…>" [--out FILE]
数値はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。採用はユーザーが決める。
"""
import argparse
import itertools
import json
import statistics as st

import numpy as np

SPANS = [("2015〜2021年", "2015-01-01", "2021-12-31"), ("2022年〜", "2022-01-01", "2099-12-31")]
NOW = ("2026-09-30", "2026-11-20")


def load(path):
    E = json.load(open(path))
    keys = [k for k in E if not k.startswith("_")]
    days = E[keys[0]]["days"]
    C = {}
    for k in keys:
        assert E[k]["days"] == days
        arr = np.array([[np.nan if v is None else v for v in cv] for cv in E[k]["eq"]], float)
        C[k] = arr
    return days, C


import bisect


def stats(days, eq, lo="0000", hi="9999"):
    i0, i1 = bisect.bisect_left(days, lo), bisect.bisect_right(days, hi)
    e = eq[i0:i1]
    ok = ~np.isnan(e)
    if ok.sum() < 30:
        return None
    dd_ = np.array(days[i0:i1])[ok]
    e = e[ok]
    yrs = (np.datetime64(dd_[-1]) - np.datetime64(dd_[0])).astype(int) / 365.25
    cagr = (e[-1] / e[0]) ** (1 / yrs) - 1 if yrs > 0.3 else e[-1] / e[0] - 1
    mdd = float((1 - e / np.maximum.accumulate(e)).max())
    return float(cagr), mdd


def roll(days, eq, base, i0, win=250, step=20):
    """250取引日の区切りの損益の、今のルールとの差の平均と、良かった割合、区切りの中の最大下落率の悪い5%"""
    diffs, dds = [], []
    for s in range(i0, len(days) - win, step):
        a, b = eq[s:s + win + 1], base[s:s + win + 1]
        if np.isnan(a).any() or np.isnan(b).any():
            continue
        diffs.append((a[-1] / a[0]) - (b[-1] / b[0]))
        dds.append(float((1 - a / np.maximum.accumulate(a)).max()))
    if not diffs:
        return None
    return float(np.mean(diffs)), float(np.mean([x > 0 for x in diffs])), float(np.percentile(dds, 95))


def mix(curves, i0, reb=21):
    """curves: [乱数×日] の形のリスト。i0 から等分で持ち、reb 日ごとに等分に戻す（乱数はまとめて計算）"""
    n = len(curves)
    S, T = curves[0].shape
    R = []
    for c in curves:
        r = np.zeros((S, T))
        with np.errstate(invalid="ignore", divide="ignore"):
            r[:, 1:] = c[:, 1:] / c[:, :-1] - 1
        r[~np.isfinite(r)] = 0.0
        R.append(r)
    R = np.stack(R, 2)   # S×T×n
    out = np.full((S, T), np.nan)
    w = np.full((S, n), 1.0 / n)
    v = np.ones(S)
    out[:, i0] = v
    for t in range(i0 + 1, T):
        g = w * (1 + R[:, t, :])
        gs = g.sum(1)
        v = v * gs
        w = g / gs[:, None]
        out[:, t] = v
        if (t - i0) % reb == 0:
            w = np.full((S, n), 1.0 / n)
    return out


def switch(curves, names, i0, L, Q, crit):
    S, T = curves[0].shape
    out = np.full((S, T), np.nan)
    picks = []
    for s in range(S):
        v, cur = 1.0, None
        out[s, i0] = v
        for t0 in range(i0, T - 1, Q):
            best, bv = 0, None
            for j, c in enumerate(curves):
                seg = c[s, max(0, t0 - L):t0 + 1]
                if np.isnan(seg).any() or len(seg) < 2:
                    continue
                ret = seg[-1] / seg[0] - 1
                if crit == "calmar":
                    dd = float((1 - seg / np.maximum.accumulate(seg)).max())
                    sc = ret / max(dd, 0.05)
                else:
                    sc = ret
                if bv is None or sc > bv:
                    best, bv = j, sc
            if cur is not None and best != cur:
                v *= 1 - 0.002
            cur = best
            if s == 0:
                picks.append(names[best])
            c = curves[best]
            for t in range(t0 + 1, min(t0 + Q, T - 1) + 1):
                if np.isnan(c[s, t]) or np.isnan(c[s, t - 1]):
                    out[s, t] = v
                    continue
                v *= c[s, t] / c[s, t - 1]
                out[s, t] = v
    return out, picks


def summ(days, arr, base_arr, i0):
    rows = []
    for s in range(arr.shape[0]):
        f = stats(days, arr[s], days[i0])
        sp = [stats(days, arr[s], max(lo, days[i0]), hi) for _, lo, hi in SPANS]
        now = stats(days, arr[s], *NOW)
        nw = arr[s][days.index(NOW[1])] / arr[s][days.index(NOW[0])] - 1 if NOW[1] in days else None
        rl = roll(days, arr[s], base_arr[s], i0)
        rows.append((f, sp, nw, rl))

    def med(fn):
        xs = [fn(r) for r in rows]
        xs = [x for x in xs if x is not None]
        return st.median(xs) if xs else None
    return {"cagr": med(lambda r: r[0][0] if r[0] else None), "mdd": med(lambda r: r[0][1] if r[0] else None),
            "s1": med(lambda r: r[1][0][0] if r[1][0] else None), "s2": med(lambda r: r[1][1][0] if r[1][1] else None),
            "now": med(lambda r: r[2]), "rdiff": med(lambda r: r[3][0] if r[3] else None), "rgood": med(lambda r: r[3][1] if r[3] else None),
            "rdd": med(lambda r: r[3][2] if r[3] else None)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--eq87")
    ap.add_argument("--eqall")
    ap.add_argument("--base87")
    ap.add_argument("--baseall")
    ap.add_argument("--out")
    a = ap.parse_args()
    U = []
    for tag, p, b in (("87銘柄", a.eq87, a.base87), ("全業種", a.eqall, a.baseall)):
        days, C = load(p)
        C = {k: v for k, v in C.items() if not k.startswith("今のルール（傾き")}
        names = list(C)
        short = {k: ("今のルール" if k == b else k[len(b):].lstrip("＋")) for k in names}
        U.append((tag, days, C, names, short, b))
    res = {}
    for tag, days, C, names, short, b in U:
        i15 = next(i for i, d in enumerate(days) if d >= "2015-01-02")
        i17 = next(i for i, d in enumerate(days) if d >= "2017-01-03")
        base = C[b]
        res[(tag, "base15")] = summ(days, base, base, i15)
        res[(tag, "base17")] = summ(days, base, base, i17)
        for k in names:
            res[(tag, "単独", short[k])] = summ(days, C[k], base, i15)
        for n in (2, 3):
            for combo in itertools.combinations(names, n):
                nm = "＋".join(short[k] for k in combo)
                res[(tag, "分ける", nm)] = summ(days, mix([C[k] for k in combo], i15), base, i15)
        for L in (126, 252, 504):
            for Q in (21, 63):
                for crit in ("return", "calmar"):
                    arr, picks = switch([C[k] for k in names], [short[k] for k in names], i17, L, Q, crit)
                    nm = f"直近{L}取引日の{'損益' if crit == 'return' else '損益÷最大下落率'}が一番良い形に{Q}取引日ごとに乗り換え"
                    res[(tag, "乗り換え", nm)] = summ(days, arr, base, i17)
                    res[(tag, "乗り換え先", nm)] = picks
        print(tag, "完了")
    out = []
    w = out.append

    def pc(x, sgn=False):
        return "-" if x is None else (f"{x * 100:+.1f}%" if sgn else f"{x * 100:.1f}%")

    def pt(x):
        return "-" if x is None else f"{x * 100:+.1f}pt"
    w("乱数30通りの中央値。年率・最大下落率は通し、1年の区切りは250取引日の損益の今のルールとの差（20取引日ごと）。今回は 9/30→11/20 の損益。\n")
    for kind, i_lab in (("分ける", "base15"), ("乗り換え", "base17"), ("単独", "base15")):
        rows = []
        keys = sorted({k[2] for k in res if len(k) == 3 and k[1] == kind})
        for nm in keys:
            r87, ra = res.get(("87銘柄", kind, nm)), res.get(("全業種", kind, nm))
            if not r87 or not ra:
                continue
            b87, ba = res[("87銘柄", i_lab)], res[("全業種", i_lab)]
            ok = r87["cagr"] > b87["cagr"] and r87["mdd"] < b87["mdd"] and ra["cagr"] > ba["cagr"] and ra["mdd"] < ba["mdd"]
            okr = ok and r87["rdiff"] > 0 and ra["rdiff"] > 0
            rows.append((ok, okr, nm, r87, ra))
        b87, ba = res[("87銘柄", i_lab)], res[("全業種", i_lab)]
        lab = {"分ける": "B. 資金を2つ・3つの形に分ける（2015年〜）", "乗り換え": "A. 成績の良い形に乗り換える（2017年〜。直近504取引日を見るため）", "単独": "参考: 形ごと（2015年〜）"}[kind]
        w(f"## {lab}\n")
        w(f"- 両方の監視銘柄で年率が上がり最大下落率も下がった形: {sum(1 for r in rows if r[0])}通り / {len(rows)}通り。そのうち1年の区切りの差も両方プラス: {sum(1 for r in rows if r[1])}通り\n")
        w("| 形 | 87銘柄 年率 | 最大下落率 | 2015〜21年 / 2022年〜 | 今回 | 1年の区切りの差（良い割合） | 全業種 年率 | 最大下落率 | 2015〜21年 / 2022年〜 | 今回 | 1年の区切りの差（良い割合） | 両方良い |")
        w("|---|---|---|---|---|---|---|---|---|---|---|---|")
        w(f"| 今のルール | {pc(b87['cagr'])} | {pc(b87['mdd'])} | {pc(b87['s1'])} / {pc(b87['s2'])} | {pc(b87['now'], 1)} | — | {pc(ba['cagr'])} | {pc(ba['mdd'])} | {pc(ba['s1'])} / {pc(ba['s2'])} | {pc(ba['now'], 1)} | — | |")
        rows.sort(key=lambda r: (not r[1], not r[0], -(r[3]["cagr"] + r[4]["cagr"])))
        for ok, okr, nm, r87, ra in rows[: (60 if kind == "分ける" else 100)]:
            w(f"| {nm} | {pc(r87['cagr'])} | {pc(r87['mdd'])} | {pc(r87['s1'])} / {pc(r87['s2'])} | {pc(r87['now'], 1)} | {pt(r87['rdiff'])}（{pc(r87['rgood'])}） | "
              f"{pc(ra['cagr'])} | {pc(ra['mdd'])} | {pc(ra['s1'])} / {pc(ra['s2'])} | {pc(ra['now'], 1)} | {pt(ra['rdiff'])}（{pc(ra['rgood'])}） | {'◎' if okr else ('○' if ok else '')} |")
        w("")
    w("## 乗り換え先（乱数1つ目。3か月・1か月ごとに選ばれた形）\n")
    for k, v in res.items():
        if len(k) == 3 and k[1] == "乗り換え先" and "63取引日" in k[2]:
            from collections import Counter
            w(f"- {k[0]}・{k[2]}: " + "、".join(f"{n}（{c}回）" for n, c in Counter(v).most_common()))
    text = "\n".join(out) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    print(text[:4000])


if __name__ == "__main__":
    main()
