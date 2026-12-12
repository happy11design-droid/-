#!/usr/bin/env python3
"""監視銘柄ごとに、その監視銘柄の今のルールと比べて統計で確かめる（2026-12-07 ユーザーの指示「検証して」、確かめ A）。

tools/stat_compare.py は、ブートストラップを87銘柄の今のルールとだけ比べる（全業種の形も87銘柄と比べてしまう）。
ここでは87銘柄・全業種それぞれで、その監視銘柄の今のルール（OPT_EQDUMP の最初の形）と比べる。
入力: backtest_retest.py の OPT_EQDUMP（OPT_EQDUMP_ALL=1。形ごと・乱数30通りの毎日の資金、2015年〜）。

  1. 通しの成績（乱数の中央値）: 年率・最大下落率・2015〜2021年・2022年〜・1年の区切りの損益の平均・1年の中の下落率の悪い5%・今回の期間
  2. ブロック・ブートストラップ（定常ブートストラップ、平均20日のブロック、既定3,000回。stat_compare.py と同じ並べ直し）:
     乱数の平均の毎日の対数の騰落率を、今のルールと同じ日の組で並べ直し、年率の差・最大下落率の差の分布。
     「両方良い確率」＝同じ並べ直しの道で、年率が高く、かつ最大下落率が小さかった割合
  3. 選びすぎの確率（CSCV。pbo_check.py の eq と同じ16ブロック・12,870通りの分け方）を3つの選び方で:
     (a) 年率: 選ぶ側で今のルールとの差が一番大きい形 → 確かめる側で差が0以下の割合（pbo_check.py の (a) と同じ）
     (b) 最大下落率: 選ぶ側の道（選ぶ側のブロックをつないだ道）の最大下落率が一番小さい形 → 確かめる側で今のルール以上の割合
     (c) 両方: 選ぶ側で年率も最大下落率も今のルールより良い形のうち年率の差が一番大きい形 → 確かめる側で両方は良くならなかった割合
     あわせて、--focus の形が確かめる側（全部の分け方の半分の期間）で両方良かった割合
使い方: tools/stat_by_universe.py --eq87 FILE --eqall FILE --out FILE [--focus 名前の一部（$で始めると名前の末尾）] [--reps 3000]
数値の事実だけで、Claudeの売買判断は含まない。
"""
import argparse
import itertools
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stat_compare import ffill, mean_logret, path_mdd, stationary_idx, stats   # noqa: E402

BASE_TXT = "買う順番: RSの高い順＋遅らせて買う 急落の底 合図の日の終値の2%下の指値（3日間）"


def short(nm):
    s = nm.replace(BASE_TXT, "").replace("＋テーマの外の強い銘柄で空き枠を埋める（OPT_OUTSIDE=1、毎朝のツールと同じ）", "")
    return s.replace("待っている現金をQQQに置く", "待っている現金をQQQ") or "今のルール"


def mdd_rows(lr):
    """形×日の対数の騰落率 → 形ごとの道の最大下落率"""
    x = np.exp(np.cumsum(lr, axis=1))
    x = np.concatenate([np.ones((lr.shape[0], 1)), x], axis=1)
    pk = np.maximum.accumulate(x, axis=1)
    return (1 - x / pk).max(axis=1)


def one(path, focus, reps, L):
    w = L.append
    d = json.load(open(path))
    names = [k for k in d if not k.startswith(("今のルール（傾き", "_"))]
    base = names[0]
    days = d[base]["days"]
    E = {n: ffill(d[n]["eq"]) for n in names}
    LV = {n: ffill(d[n]["live"]) for n in names if d[n].get("live")}
    live_from = next(i for i, x in enumerate(d[base]["live"][0]) if x is not None) if d[base].get("live") else None
    S = {n: stats(E[n], days) for n in names}
    w(f"### 1. 通しの成績（{days[0]}〜{days[-1]}、乱数30通りの中央値）\n")
    w("| 形 | 年率 | 最大下落率 | 2015〜2021年 | 2022年〜 | 1年の損益の平均 | 1年の中の下落率の悪い5% | 今回の期間 |")
    w("|---|---|---|---|---|---|---|---|")
    for n in names:
        s = S[n]
        lv = (np.median(LV[n][:, -1] / LV[n][:, live_from] - 1) * 100) if n in LV and live_from is not None else float("nan")
        w(f"| {short(n)} | {s['cagr'] * 100:.1f}% | {s['mdd'] * 100:.1f}% | {s['c1'] * 100:.1f}% | {s['c2'] * 100:.1f}% | "
          f"{s['r1'].mean() * 100:+.1f}% | {np.quantile(s['m1'], 0.95) * 100:.0f}% | {lv:+.1f}% |")
    LR = {n: mean_logret(E[n]) for n in names}
    n_ = len(LR[base])
    cand = names[1:]
    w(f"\n### 2. ブロック・ブートストラップ（今のルールと同じ日の組で並べ直す、平均20日のブロック、{reps}回）\n")
    w("| 形 | 年率の差の中央値 | 95%の範囲 | 年率が良い確率 | 最大下落率の差の中央値 | 最大下落率が小さい確率 | 両方良い確率 |")
    w("|---|---|---|---|---|---|---|")
    M = np.vstack([LR[n] for n in names])
    dif, ddf = [], []
    for _ in range(reps):
        idx = stationary_idx(n_)
        lr = M[:, idx]
        ann = lr.sum(axis=1) / n_ * 252
        md = mdd_rows(lr)
        dif.append(ann[1:] - ann[0])
        ddf.append(md[1:] - md[0])
    dif, ddf = np.array(dif), np.array(ddf)
    boot = {}
    for k, n in enumerate(cand):
        x, y = dif[:, k], ddf[:, k]
        both = np.mean((x > 0) & (y < 0))
        boot[n] = (np.median(x), np.mean(x > 0), np.median(y), np.mean(y < 0), both)
        w(f"| {short(n)} | {np.median(x) * 100:+.1f}pt | {np.quantile(x, 0.025) * 100:+.1f}〜{np.quantile(x, 0.975) * 100:+.1f}pt | "
          f"{np.mean(x > 0) * 100:.0f}% | {np.median(y) * 100:+.1f}pt | {np.mean(y < 0) * 100:.0f}% | {both * 100:.0f}% |")
    # 3. CSCV
    blocks = np.array_split(np.arange(n_), 16)
    cnt = a_bad = b_bad = c_bad = c_have = 0
    f_both = 0
    # --focus が「$」で始まるときは、名前の末尾がその文字の形（同じ文字を含むほかの形と分ける）
    fk = next((k for k, n in enumerate(names) if focus and (n.endswith(focus[1:]) if focus.startswith("$") else focus in n)), None)
    pick_a, pick_b, pick_c = {}, {}, {}
    for c in itertools.combinations(range(16), 8):
        isx = np.concatenate([blocks[i] for i in c])
        osx = np.concatenate([blocks[i] for i in range(16) if i not in c])
        li, lo = M[:, isx], M[:, osx]
        ai, ao = li.sum(axis=1), lo.sum(axis=1)
        mi, mo = mdd_rows(li), mdd_rows(lo)
        cnt += 1
        k = 1 + int(np.argmax(ai[1:] - ai[0]))
        pick_a[k] = pick_a.get(k, 0) + 1
        a_bad += ao[k] <= ao[0]
        k = 1 + int(np.argmin(mi[1:]))
        pick_b[k] = pick_b.get(k, 0) + 1
        b_bad += mo[k] >= mo[0]
        ok = [j for j in range(1, len(names)) if ai[j] > ai[0] and mi[j] < mi[0]]
        if ok:
            k = max(ok, key=lambda j: ai[j])
            pick_c[k] = pick_c.get(k, 0) + 1
            c_have += 1
            c_bad += not (ao[k] > ao[0] and mo[k] < mo[0])
        if fk:
            f_both += ao[fk] > ao[0] and mo[fk] < mo[0]

    def top(p):
        return "、".join(f"{short(names[k])} {v / cnt * 100:.0f}%" for k, v in sorted(p.items(), key=lambda x: -x[1])[:3])
    w(f"\n### 3. 選びすぎの確率（16ブロック・{cnt}通りの分け方、形 {len(cand)}個＋今のルール）\n")
    w(f"- (a) 年率で選ぶ: 確かめる側で今のルール以下になった割合 **{a_bad / cnt * 100:.1f}%**（よく選ばれた形: {top(pick_a)}）")
    w(f"- (b) 最大下落率で選ぶ: 確かめる側で今のルール以上の下落率になった割合 **{b_bad / cnt * 100:.1f}%**（よく選ばれた形: {top(pick_b)}）")
    if c_have:
        w(f"- (c) 両方良い形のうち年率で選ぶ（選ぶ側で両方良い形があった分け方 {c_have / cnt * 100:.0f}%）: 確かめる側で両方は良くならなかった割合 "
          f"**{c_bad / c_have * 100:.1f}%**（よく選ばれた形: {top(pick_c)}）")
    if fk:
        w(f"- {short(names[fk])} を前もって決めた形として: 確かめる側（{cnt}通りの半分の期間）で年率も最大下落率も今のルールより良かった割合 "
          f"**{f_both / cnt * 100:.1f}%**")
    return {"names": names, "boot": boot, "S": S}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--eq87", required=True)
    ap.add_argument("--eqall", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--focus")
    ap.add_argument("--reps", type=int, default=3000)
    a = ap.parse_args()
    L = ["# 監視銘柄ごとに今のルールと比べて統計で確かめる\n",
         "- 87銘柄は今の毎朝のツールと同じ形（テーマの外の強い銘柄で空き枠を埋める）、全業種はテーマの外なし。どちらも乱数30通り。",
         "- ブートストラップと選びすぎの確率は、乱数30通りの平均の毎日の対数の騰落率で計算する。\n"]
    for lab, p in (("87銘柄", a.eq87), ("全業種", a.eqall)):
        L.append(f"## {lab}\n")
        one(p, a.focus, a.reps, L)
        L.append("")
    L.append("- 数値を条件どおりに計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(a.out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
