#!/usr/bin/env python3
"""下げの合図の日だけ守る形（合図×守り方）を、下げの期間と上げの期間に分けて、87銘柄・全業種を1つの表に並べる
（2026-12-12 ユーザーの指示「下げているこのタイミングだけで採用しないと意味がない…臨機応変に対応できるように検証して」）。

入力: backtest_retest.py --stage opt2 の OPT_EQDUMP（OPT_EQDUMP_ALL=1）を、87銘柄と全業種で1つずつ。
期間は tools/eq_windows.py の WIN（下げ7つ）と UPW（上げ7つ）。どれも後から決めた期間で、成績を分けて見るためだけに使う。
差は期間ごとの損益（乱数30通りの中央値）を今のルールと比べ、対数でつないだ増減の比。

使い方: python3 tools/regime_matrix.py EQ87.json EQALL.json --ref87 名前 --refall 名前 [--out FILE]
数値の事実だけで、Claudeの売買判断は含まない。
"""
import argparse
import gzip
import json
import math
import os
import re
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eq_windows import UPW, WIN, stats, whole   # noqa: E402

LAB = {"V60d10e20": "VIXの急上昇か大手4社の決算", "sox50dn": "SOXが下向きの50日線の下", "qqq50dn": "QQQが下向きの50日線の下",
       "sox200dn": "SOXが200日線の下で50日線も下向き", "sox15h": "SOXが60日の高値から15%以上下", "vix25": "VIXが25以上"}


def label(nm):
    """合図の名前の日本語。重なる合図（a_b）は「a＆b」"""
    if nm in LAB:
        return LAB[nm]
    for a_ in LAB:
        if nm.startswith(a_ + "_") and nm[len(a_) + 1:] in LAB:
            return f"{LAB[a_]}＆{LAB[nm[len(a_) + 1:]]}"
    return nm


def action(rest, d):
    """形の名前の今のルールより後ろの部分から、守り方の短い名前を作る"""
    rest = rest.replace(f"（{d}）", "")
    if not rest:
        return None
    a = []
    m_ = re.search(r"保有を(\d)銘柄まで減らす", rest)   # 2026-12-12（案エ）: 合図が始まった翌朝に保有を減らす
    if m_:
        a.append(f"5取引日続きQQQが下なら{m_.group(1)}銘柄まで減らす" if "5取引日続き" in rest else f"始まった翌朝に{m_.group(1)}銘柄まで減らす")   # 案オ（2026-12-12）
    m_ = re.search(r"の日は保有(\d)銘柄まで", rest)
    if "強い候補" in rest:   # 案キ（2026-12-13）: 合図の日は強い候補だけ買う（保有の上限はそのまま、または保有N銘柄まで）
        a.append("強い候補だけ買う")
        if m_:
            a.append(f"保有{m_.group(1)}銘柄まで")
        return "＋".join(a)
    a.append(f"保有{m_.group(1)}銘柄まで" if m_ else "順張りだけ買わない" if "順張り" in rest else "買わない")
    if "全部売る" in rest:
        a.append("全部売る")
    if "BTAL" in rest:
        a.append("BTAL")
    elif "PSQ" in rest:
        a.append("PSQ")
    return "＋".join(a)


def load(path, ref):
    D = json.load(gzip.open(path, "rt") if path.endswith(".gz") else open(path))
    res = {}
    for nm, o in D.items():
        if nm.startswith("_"):
            continue
        days = o["days"]
        r = {}
        for lab, lo, hi in WIN + UPW:
            xs = [stats(days, p, lo, hi) for p in o["eq"]]
            xs = [x for x in xs if x[0] is not None]
            r[lab] = st.median(x[0] for x in xs) if xs else None
        ws = [whole(days, p) for p in o["eq"]]
        r["yr"] = st.median(x[0] for x in ws)
        r["mdd"] = st.median(x[1] for x in ws)
        res[nm] = r
    base = res[ref]
    out = {}
    for nm, r in res.items():
        if nm == ref:
            key = ("今のルール", "―")
        elif nm.startswith(ref):
            m = re.search(r"守り（([^）]+)）", nm[len(ref):])
            if not m:
                continue
            key = (m.group(1), action(nm[len(ref):], m.group(1)))
        else:
            continue
        lg = lambda x: math.log(1 + x)
        dn = sum(lg(r[l]) - lg(base[l]) for l, _, _ in WIN if r[l] is not None and base[l] is not None)
        up = sum(lg(r[l]) - lg(base[l]) for l, _, _ in UPW if r[l] is not None and base[l] is not None)
        nd = sum(1 for l, _, _ in WIN if r[l] is not None and r[l] > base[l] + 1e-9)
        nu = sum(1 for l, _, _ in UPW if r[l] is not None and r[l] >= base[l] - 1e-9)
        out[key] = dict(dn=math.exp(dn) - 1, up=math.exp(up) - 1, nd=nd, nu=nu, yr=r["yr"], mdd=r["mdd"],
                        better=(r["yr"] > base["yr"] and r["mdd"] < base["mdd"]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("eq87")
    ap.add_argument("eqall")
    ap.add_argument("--ref87", required=True)
    ap.add_argument("--refall", required=True)
    ap.add_argument("--out")
    a = ap.parse_args()
    A, B = load(a.eq87, a.ref87), load(a.eqall, a.refall)
    p = lambda x: f"{x * 100:+.1f}%"
    q = lambda x: f"{x * 100:.1f}%"
    L = ["| 合図 | 守り方 | 87銘柄 下げ7つの差 | 87銘柄 上げ7つの差 | 87銘柄 年率 | 87銘柄 最大下落率 | 全業種 下げ7つの差 | 全業種 上げ7つの差 | 全業種 年率 | 全業種 最大下落率 | 両方の監視銘柄で年率と最大下落率が良い |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    keys = [k for k in A if k in B]
    order = list(LAB)
    order += [k[0] for k in keys if k[0] not in order and k[0] != "今のルール"]
    keys.sort(key=lambda k: (-1 if k[0] == "今のルール" else order.index(k[0]), k[1]))
    for k in keys:
        x, y = A[k], B[k]
        both = "○" if x["better"] and y["better"] else ""
        d = "今のルール" if k[0] == "今のルール" else f"{label(k[0])}（{k[0]}）"
        L.append(f"| {d} | {k[1]} | {p(x['dn'])}（{x['nd']}/7） | {p(x['up'])}（{x['nu']}/7） | {q(x['yr'])} | {q(x['mdd'])} | "
                 f"{p(y['dn'])}（{y['nd']}/7） | {p(y['up'])}（{y['nu']}/7） | {q(y['yr'])} | {q(y['mdd'])} | {both} |")
    L.append("")
    L.append("- 下げ7つの差・上げ7つの差＝期間ごとの損益を今のルールと比べ、対数でつないだ増減の比。括弧は今のルールより良い（上げは以上の）期間の数。")
    L.append("- 数値の事実だけで、Claudeによる個別銘柄の売買判断ではない。")
    t = "\n".join(L) + "\n"
    if a.out:
        open(a.out, "w").write(t)
    print(t)


if __name__ == "__main__":
    main()
