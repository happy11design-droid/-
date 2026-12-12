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
        w(f"| {LAB.get(nm, nm)} | " + " | ".join(cells) + f" | {sum(1 for d in ud if d in fs) / len(ud) * 100:.0f}% | {starts}回 | "
          f"{sum(1 for d in days if d in fs)}日（{sum(1 for d in days if d in fs) / len(days) * 100:.0f}%） |")
    w("\n- 数値の事実だけで、Claudeによる個別銘柄の売買判断ではない。")
    text = "\n".join(L) + "\n"
    if a.out:
        open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
