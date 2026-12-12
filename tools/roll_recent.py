#!/usr/bin/env python3
"""OPT_ROLL の出力のうち、今回の期間の始める日（OPT_ROLL_REC の日から最終日まで）の成績を、形ごとに並べる（2026-12-12 ユーザーの指示「全て検証してみて」）。

始める日ごとに乱数（同じ日の候補の買う順番・候補の25%を見送る）OPT_ROLL_SEEDS 通りの中央値を出し、始める日の平均・最も悪い日・
今のルール（OPT_COMBO の最初の形）より良い始める日の数を並べる。tools/replay_ideas.py（毎朝の記録の候補）の確かめを、
バックテストの合図（2015年〜と同じ作り）で行うもの。
使い方: python3 tools/roll_recent.py ROLL.json [--from 2026-11-02] [--strip 形の名前の先頭] [--label 87銘柄]
数値の事実だけで、Claudeの売買判断は含まない。
"""
import argparse
import json
import statistics as st


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roll")
    ap.add_argument("--from", dest="lo", default="2026-11-02")
    ap.add_argument("--also", default="2026-10-02")
    ap.add_argument("--strip", default="")
    ap.add_argument("--label", default="")
    ap.add_argument("--out")
    a = ap.parse_args()
    R = json.load(open(a.roll))
    days, win, F = R["days"], R["win"], R["forms"]
    pos = {d: k for k, d in enumerate(days)}
    names = [n for n in F if not n.startswith("今のルール（傾き")]
    base = names[0]
    rec = sorted(d for d in F[base] if pos[d] + win > len(days) - 1 and d >= a.lo)
    short = lambda n: (n[len(a.strip):] if a.strip and n.startswith(a.strip) else n) or "（今のルール）"
    L = []
    w = L.append
    w(f"## 今回の期間に始めた場合（{a.label}。バックテストの合図、乱数{len(F[base][rec[0]])}通りの中央値。始める日 {rec[0]}〜{rec[-1]} の{len(rec)}通り、"
      f"株価は {days[-1]} まで）\n")
    w("始める日 X ＝ X の寄り付きから空の枠で買う（前の取引日の引けの合図から。tools/replay_ideas.py の開始日と同じ数え方）。\n")
    w(f"| 形 | 平均の損益 | 最も悪い | 最も良い | 利益の始める日 | 今のルールより良い始める日 | 最大下落率の平均 | {a.also} から |")
    w("|---|---|---|---|---|---|---|---|")
    for n in names:
        rs = [st.median(x[0] for x in F[n][d]) for d in rec]
        bs = [st.median(x[0] for x in F[base][d]) for d in rec]
        md = [st.median(x[1] for x in F[n][d]) for d in rec]
        al = F[n].get(a.also)
        alt = f"{st.median(x[0] for x in al) * 100:+.1f}%（{st.median(x[1] for x in al) * 100:.1f}%）" if al else "—"
        w(f"| {short(n)} | {st.mean(rs) * 100:+.1f}% | {min(rs) * 100:+.1f}% | {max(rs) * 100:+.1f}% | {sum(1 for x in rs if x > 0)}/{len(rs)} | "
          f"{sum(1 for x, y in zip(rs, bs) if x > y + 1e-9)}/{len(rs)} | {st.mean(md) * 100:.1f}% | {alt} |")
    w("\n- 数値の事実だけで、Claudeによる個別銘柄の売買判断ではない。")
    text = "\n".join(L) + "\n"
    if a.out:
        open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
