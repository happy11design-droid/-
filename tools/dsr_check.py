#!/usr/bin/env python3
"""試した回数で割り引いたシャープ比（DSR、Bailey・López de Prado 2014）を出す（前回の優先3。2026-12-09 ユーザーの指示「検証できてない案件は全て検証して」）

入力: backtest_retest.py --stage opt2 を OPT_EQLITE=ファイル で動かして書き出した、形ごとの日々の上昇率（乱数30通りの平均）。
  1. 形ごとのシャープ比（年率に直した値）と、形どうしの日々の上昇率の相関の平均 ρ
  2. 実質の試行数 N ≈ ρ + (1−ρ)×M（M＝試した形の数）。M は「この回に試した形の数」と「これまでに試した数（--trials で渡す）」の2通り
  3. 期待される最大のシャープ比 SR0 = √V[SR] × ((1−γ)Φ⁻¹(1−1/N) + γΦ⁻¹(1−1/(N·e)))（V[SR] は形どうしのシャープ比のばらつき）
  4. DSR = Φ((SR − SR0)√(T−1) ÷ √(1 − 歪度×SR + (尖度−1)/4×SR²))（SR は日次）。0.95以上なら「試した回数を割り引いても偶然とは言いにくい」
使い方: python3 tools/dsr_check.py ファイル [ファイル…] [--trials 1000] [--names 形の名前;…] [--out ファイル]
"""
import argparse
import json
import math
import statistics as st
from statistics import NormalDist

G = 0.5772156649
N01 = NormalDist()


def moments(x):
    n = len(x)
    m = sum(x) / n
    v = sum((a - m) ** 2 for a in x) / (n - 1)
    sd = math.sqrt(v)
    sk = sum((a - m) ** 3 for a in x) / n / sd ** 3 if sd else 0.0
    ku = sum((a - m) ** 4 for a in x) / n / sd ** 4 if sd else 3.0
    return m, sd, sk, ku


def corr(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((x - mb) ** 2 for x in b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(va * vb) if va and vb else 0.0


def sr0(var_sr, n):
    if n <= 1:
        return 0.0
    return math.sqrt(var_sr) * ((1 - G) * N01.inv_cdf(1 - 1 / n) + G * N01.inv_cdf(1 - 1 / (n * math.e)))


def dsr(sr, sr_0, t, sk, ku):
    den = 1 - sk * sr + (ku - 1) / 4 * sr ** 2
    return N01.cdf((sr - sr_0) * math.sqrt(t - 1) / math.sqrt(den)) if den > 0 else float("nan")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--trials", type=int, default=0, help="これまでに試した形の数（分かる範囲）")
    ap.add_argument("--names", default="", help="DSR を出す形（; 区切り）。なければ今のルールとシャープ比の上位5つ")
    ap.add_argument("--out")
    ap.add_argument("--diff", action="store_true", help="形の日々の上昇率から今のルール（ref）の上昇率を引いた差で計算する（今のルールより良いと言えるか）")
    a = ap.parse_args()
    forms, ref, label = {}, None, []
    for p in a.files:
        d = json.load(open(p))
        ref = ref or d.get("ref")
        for k, v in d["forms"].items():
            forms[f"{k}" if k not in forms else f"{k}（{p}）"] = v
        label.append(f"{p}（{len(d['forms'])}形、{d['days'][0]}〜{d['days'][-1]}）")
    # 全部の形で値のある日だけ
    n = min(len(v) for v in forms.values())
    keep = [k for k in range(n) if all(v[k] is not None for v in forms.values())]
    R = {nm: [v[k] for k in keep] for nm, v in forms.items()}
    Rraw = R
    if a.diff:   # 2026-12-09: 今のルールとの差の系列で、差のシャープ比が試した数で割り引いても残るかを見る
        base_ = R[ref]
        R = {nm: [x - y for x, y in zip(v, base_)] for nm, v in R.items() if nm != ref}
    T = len(keep)
    stats = {nm: moments(x) for nm, x in R.items()}
    srd = {nm: (m / sd if sd else 0.0) for nm, (m, sd, sk, ku) in stats.items()}
    names = list(R)
    pairs = [(i, j) for i in range(len(names)) for j in range(i + 1, len(names))]
    if len(pairs) > 3000:
        import random
        random.seed(1)
        pairs = random.sample(pairs, 3000)
    rho = st.mean(corr(R[names[i]], R[names[j]]) for i, j in pairs) if pairs else 1.0
    M = len(names)
    var_sr = st.pvariance(list(srd.values())) if M > 1 else 0.0
    L = []
    w = L.append
    w("# 試した回数で割り引いたシャープ比（DSR）" + (": 今のルールとの差" if a.diff else "") + "\n")
    if a.diff:
        w(f"各形の日々の上昇率から、今のルール（{ref}）の日々の上昇率を引いた差で計算した。差のシャープ比がプラスで DSR が0.95以上なら、試した回数を割り引いても「今のルールより良い」と言いやすい。年率の欄は、形の年率−今のルールの年率（同じ日々で計算）。\n")
    w("入力: " + "、".join(label) + f"。日数 {T}。形どうしの日々の上昇率の相関の平均 ρ={rho:.3f}。形どうしの日次のシャープ比のばらつき（分散）{var_sr:.2e}。\n")
    rows = []
    for m_lab, m_ in (("この回に試した形", M), ("これまでに試した数（--trials）", a.trials)):
        if not m_:
            continue
        neff = rho + (1 - rho) * m_
        s0 = sr0(var_sr, neff)
        rows.append((m_lab, m_, neff, s0))
    w("| 試した数の数え方 | M | 実質の試行数 N | 偶然でも出る最大のシャープ比 SR0（年率） |")
    w("|---|---|---|---|")
    for m_lab, m_, neff, s0 in rows:
        w(f"| {m_lab} | {m_} | {neff:.0f} | {s0 * math.sqrt(252):.2f} |")
    want = [x for x in a.names.split(";") if x] or ([ref] if ref in R else []) + sorted(R, key=lambda k: -srd[k])[:5]
    w("\n| 形 | シャープ比（年率） | " + ("年率の差（形−今のルール）" if a.diff else "年率（日々の平均から）") + " | 歪度 | 尖度 | " + " | ".join(f"DSR（{r[0]}）" for r in rows) + " |")
    w("|---|---|---|---|---|" + "---|" * len(rows))
    seen = set()
    for nm in want:
        if nm not in R or nm in seen:
            continue
        seen.add(nm)
        m, sd, sk, ku = stats[nm]
        cagr_ = lambda xs: math.exp(sum(math.log(1 + x) for x in xs) / T * 252) - 1
        cg = cagr_(Rraw[nm]) - cagr_(Rraw[ref]) if a.diff else cagr_(R[nm])
        w(f"| {nm} | {srd[nm] * math.sqrt(252):.2f} | {cg * 100:.1f}% | {sk:.2f} | {ku:.1f} | " + " | ".join(f"{dsr(srd[nm], r[3], T, sk, ku):.3f}" for r in rows) + " |")
    w("\n- DSR は「シャープ比が、試した数だけ形を作れば偶然でも出る最大の値（SR0）を上回っている確率」。0.95以上を合格の目安にする（Bailey・López de Prado 2014）。")
    w("- 形どうしの相関が高いと実質の試行数は少なくなる。新分析ツールは乱数30通りの平均の日々の上昇率で計算した（1通りより滑らかで、シャープ比が少し高めに出る）。恩株ツールは乱数を使わない1通り。")
    txt = "\n".join(L)
    if a.out:
        open(a.out, "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
