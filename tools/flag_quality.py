#!/usr/bin/env python3
"""下げの合図（守りの合図）が、下げの期間をどれだけ早く・どれだけ捕まえ、上げの期間にどれだけ空振りしたかを数える
（2026-12-12 ユーザーの指示「下げているこのタイミングだけで採用しないと意味がない。上げ相場では普通にあがるのだから。臨機応変に対応できるように検証して欲しい」）。

入力: backtest_retest.py --stage opt2 の OPT_DUMPFLAGS（合図の名前 → 合図の日の並び）。
  - 下げの期間ごと: 最初の合図の日と、下げの始まりから何取引日目か・期間の何%の日に合図が出ていたか・その時点のQQQの下げ
  - 上げの期間: 合図が出ていた日の割合・合図が始まった回数（空振り）
下げ・上げの期間は後から決めたもので、合図の当たり方を見るためだけに使う（tools/eq_windows.py と同じ期間）。
使い方: python3 tools/flag_quality.py FLAGS.json --names V60d10e20,sox50dn,... [--out FILE]
数値の事実だけで、Claudeの売買判断は含まない。
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eq_windows import UPW, WIN   # noqa: E402

CACHE = os.path.expanduser("~/.cache/stock_backtest/prices")
LAB = {"V60d10e20": "VIXの急上昇か大手4社の決算（V60d10e20）", "sox50dn": "SOXが下向きの50日線の下", "qqq50dn": "QQQが下向きの50日線の下",
       "sox200dn": "SOXが200日線の下で50日線も下向き", "sox15h": "SOXが60日の高値から15%以上下", "vix25": "VIXが25以上"}


def lab_(nm):
    """重なる合図（a_b、2026-12-12 案ア）は「a＆b」"""
    if nm in LAB:
        return LAB[nm]
    for a_ in LAB:
        if nm.startswith(a_ + "_") and nm[len(a_) + 1:] in LAB:
            return f"{LAB[a_]}＆{LAB[nm[len(a_) + 1:]]}"
    return nm


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("flags")
    ap.add_argument("--names", required=True)
    ap.add_argument("--out")
    a = ap.parse_args()
    F = json.load(open(a.flags))
    q = json.load(open(os.path.join(CACHE, "QQQ.json")))
    days = [r[0] for r in q if r[0] >= "2015-01-02"]
    qc = {r[0]: r[4] for r in q}
    L = []
    w = L.append
    names = a.names.split(",")
    w(f"## 下げの合図の当たり方（2015-01-02〜{days[-1]}。下げ・上げの期間は後から決めたもので、当たり方を見るためだけに使う）\n")
    w("「何日目」＝下げの期間の始まりから最初に合図が出た日まで（取引日）。括弧はその日までのQQQの下げ（期間の前の日の終値から）。"
      "「捕まえた割合」＝下げの期間の日のうち合図が出ていた日の割合。\n")
    dl = [x for x in WIN]
    w("| 合図 | " + " | ".join(x[0] for x in dl) + " | 上げの期間に合図が出ていた日 | 上げの期間に合図が始まった回数 | 2015年〜の合図の日 |")
    w("|---|" + "---|" * (len(dl) + 3))
    for nm in names:
        fs = set(F.get(nm, []))
        cells = []
        for lab, lo, hi in dl:
            wd = [d for d in days if lo <= d <= hi]
            if not wd:
                cells.append("—")
                continue
            hit = [d for d in wd if d in fs]
            k0 = days.index(wd[0])
            base = qc[days[k0 - 1]] if k0 > 0 else qc[wd[0]]
            if hit:
                n = wd.index(hit[0]) + 1
                cells.append(f"{n}日目（{(qc[hit[0]] / base - 1) * 100:+.0f}%）・{len(hit) / len(wd) * 100:.0f}%")
            else:
                cells.append("出ない")
        ud = [d for lab, lo, hi in UPW for d in days if lo <= d <= hi]
        us = set(ud)
        starts = sum(1 for k in range(1, len(days)) if days[k] in us and days[k] in fs and days[k - 1] not in fs)
        w(f"| {lab_(nm)} | " + " | ".join(cells) + f" | {sum(1 for d in ud if d in fs) / len(ud) * 100:.0f}% | {starts}回 | "
          f"{sum(1 for d in days if d in fs)}日（{sum(1 for d in days if d in fs) / len(days) * 100:.0f}%） |")
    # 2. 合図の値打ち（個別銘柄の選び方を除いた、指数だけの見方）: 合図の日の引けの翌日のQQQの騰落（引け→引け）を、下げ・上げの期間に分けて足す。
    #    合図の日にQQQを持たなかったとすると、下げの期間の分は避けた損、上げの期間の分は逃した利益になる。
    import math
    nxt = {days[k]: math.log(qc[days[k + 1]] / qc[days[k]]) for k in range(len(days) - 1)}
    dset = {d for lab, lo, hi in WIN for d in days if lo <= d <= hi}
    uset = {d for lab, lo, hi in UPW for d in days if lo <= d <= hi}
    w("\n### 合図の日の翌日のQQQ（指数だけの見方。合図の日の引け→翌日の引け、片道の費用なし）\n")
    w("合図の日にQQQを持たなかったとすると、「下げの期間」の列は避けた損、「上げの期間」の列は逃した利益。差し引きがプラスなら、指数だけで見て合図で守る値打ちがある。\n")
    w("「上げの期間」は、始めの30取引日（下げの底の後の戻り。合図が遅れて残っている分）と、それより後（上げの途中の空振り）に分けた。\n")
    w("| 合図 | 合図の日の翌日（年率換算） | 合図のない日の翌日（年率換算） | 下げの期間で合図の日の翌日の合計 | 上げの期間で合図の日の翌日の合計 | うち底の後の30取引日 | うちそれより後 | 差し引き（避けた損−逃した利益） |")
    w("|---|---|---|---|---|---|---|---|")
    early = set()
    for lab, lo, hi in UPW:
        early |= set([d for d in days if lo <= d <= hi][:30])
    for nm in names:
        fs = set(F.get(nm, []))
        on = [nxt[d] for d in nxt if d in fs]
        off = [nxt[d] for d in nxt if d not in fs]
        sd = sum(nxt[d] for d in nxt if d in fs and d in dset)
        su = sum(nxt[d] for d in nxt if d in fs and d in uset)
        so = sum(nxt[d] for d in nxt if d in fs and d not in dset and d not in uset)
        ann = lambda xs: (math.exp(sum(xs) / len(xs) * 252) - 1) * 100 if xs else float("nan")
        se = sum(nxt[d] for d in nxt if d in fs and d in uset and d in early)
        sl = su - se
        ne = sum(1 for d in nxt if d in fs and d in uset and d in early)
        nl = sum(1 for d in nxt if d in fs and d in uset and d not in early)
        w(f"| {lab_(nm)} | {ann(on):+.1f}%（{len(on)}日） | {ann(off):+.1f}%（{len(off)}日） | {(math.exp(sd) - 1) * 100:+.1f}% | "
          f"{(math.exp(su) - 1) * 100:+.1f}% | {(math.exp(se) - 1) * 100:+.1f}%（{ne}日） | {(math.exp(sl) - 1) * 100:+.1f}%（{nl}日） | "
          f"{(math.exp(-(sd + su + so)) - 1) * 100:+.1f}% |")
    w("\n- 数値の事実だけで、Claudeによる個別銘柄の売買判断ではない。")
    text = "\n".join(L) + "\n"
    if a.out:
        open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
