#!/usr/bin/env python3
"""日ごとに「その日の候補をルールどおりに買って、最新の終値まで持った」場合の利益金額・利益率（2026-12-20 ユーザーの指示）

ユーザーの定義: 「11月1日に候補があればルール通りに買って本日まで持っていた場合の結果を表示。次に11月2日から候補があれば
ルール通りに買って本日までの結果を表示」。日ごとに、資金12,000ドル・保有なしから始める（日ごとに別々の計算）。

ルール（今のツールの売買ルール。tools/theme_replay.py の plan をそのまま使う）:
  - 資金12,000ドル、4銘柄まで・1銘柄3,000ドル（資金÷4）、同じ業種（Yahooの分類）は2銘柄まで、同じ銘柄は1つ
  - 毎朝の記録（record.json）の候補と表から外した候補（omitted）を記録の順（RSの高い順）に。パターンAだけ（予約Bは2026-10-25から注文しない）。
    ワインスタインと「（指値の2日目）」などの再掲は入れない
  - 買い方: 翌営業日の寄り付き（上限 limit を超えたら買わない）。急落の底は合図の日の終値の2%下に指値・3取引日（2026-11-03〜。先に終値が5日線を上回ったら取り消し）
  - 2倍ETF（案1）: 合図の日にSPYが20週線に対して上昇の局面なら、2倍ETFのある銘柄は2倍ETFで買う（損切りは元の株で判定）
  - 同じ日に買う順: 約定した日の早い順、同じ日なら記録の順
持ち方:
  損切りあり = 買値の15%下の逆指値（日中に届けばその値段、寄り付きで下回ればその寄り付き）で売る。ほかは最新の終値まで持つ
  損切りなし = 最新の終値まで持つ
  （--rule-exits で、ルールの手じまい（押し目＝上部バンド、急落の底＝5日線、順張り＝50日線・かぶせ線、大陰線）も入れた表を足す）
利益金額 = 3,000ドル×（売値÷買値−1−往復0.2%）の合計。利益率 = 利益金額 ÷ 12,000ドル。数値はルールの機械的な当てはめで、Claudeの売買判断は含まない。

使い方:
  tools/rule_cohorts.py <record.json を置いたディレクトリ> [--from 2026-11-01] [--to YYYY-MM-DD] [--rule-exits] [--out FILE] [--json FILE]
  記録は Routine用ブランチ: git fetch origin claude/ecstatic-tesla-660dhs && git archive FETCH_HEAD テーマ監視 | tar -x -C <ディレクトリ>
  株価は Yahoo（theme_scan.fetch_daily）。
"""
import argparse
import datetime as dt
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import theme_replay as tr

CAP = 12000.0
AMT = CAP / tr.SLOTS
MODES = ("hold_stop", "hold_nostop", "rule_stop", "rule_nostop")
WD = "月火水木金土日"


def _hold(stop_on):
    def run_trade(rule, s, k, px):
        stop, n = px * (1 - tr.STOP), len(s["c"])
        if stop_on:
            for j in range(k, n):
                if j > k and s["o"][j] <= stop:
                    return j, s["o"][j], "損切り", True
                if s["l"][j] <= stop:
                    return j, stop, "損切り", False
        return n - 1, s["c"][-1], "保有中", False
    return run_trade


def plan_with(rp, mode, r, c):
    try:
        if mode in ("hold_stop", "hold_nostop"):
            rp.run_trade = _hold(mode == "hold_stop")
            tr.STOP = 0.15
        else:
            rp.__dict__.pop("run_trade", None)
            tr.STOP = 0.15 if mode == "rule_stop" else 1.0   # 1.0 = 損切りの値段が0（届かない）
        return rp.plan(r, c, True)
    finally:
        rp.__dict__.pop("run_trade", None)
        tr.STOP = 0.15


def compute(rec_dir, d_from="2026-11-01", d_to=None):
    recs = tr.load_records(rec_dir)
    rp = tr.Replay(recs, CAP)
    by_td = {r["trade_date"]: r for r in recs}
    cal = rp.spy["date"]
    first = min(by_td) if by_td else "9999"
    rows = []
    for i in range(1, len(cal)):
        day = cal[i]
        if day < d_from or (d_to and day > d_to) or cal[i - 1] < first:
            continue
        r = by_td.get(cal[i - 1])
        row = {"day": day, "sig": cal[i - 1], "has_rec": r is not None, "n_sig": 0, "bought": [], "skipped": [], "res": {m: 0.0 for m in MODES}, "det": []}
        if r is None:
            rows.append(row)
            continue
        sg = rp.sigs(r)
        row["n_sig"] = len(sg)
        row["n_rec"] = len(r["candidates"]) + len(r.get("omitted") or [])
        filled = []
        for idx, c in enumerate(sg):
            t = plan_with(rp, "hold_stop", r, c)
            if t:
                filled.append((t["buy"], idx, c))
            else:
                row["skipped"].append((c["sym"], "約定せず（指値に届かない・上限超え）"))
        filled.sort(key=lambda x: (x[0], x[1]))
        bought = []
        for _, idx, c in filled:
            if len(bought) >= tr.SLOTS:
                row["skipped"].append((c["sym"], "4銘柄の枠"))
                continue
            if any(b["sym"] == c["sym"] for b in bought):
                row["skipped"].append((c["sym"], "同じ銘柄"))
                continue
            g = rp.ind.get(c["sym"])
            if g and sum(1 for b in bought if rp.ind.get(b["sym"]) == g) >= tr.GCAP:
                row["skipped"].append((c["sym"], "同じ業種2銘柄"))
                continue
            bought.append(c)
        row["bought"] = [c["sym"] for c in bought]
        for m in MODES:
            for c in bought:
                t = plan_with(rp, m, r, c)
                row["res"][m] += AMT * t["ret"]
                row["det"].append({"mode": m, "sym": c["sym"], "rule": t["rule"], "etf": t["etf"], "buy": t["buy"], "px": t["px"],
                                   "exit_date": t["exit_date"], "exit": t["exit"], "why": t["why"], "ret": t["ret"]})
        rows.append(row)
    return {"last": rp.last, "rows": rows}


def _lab(d):
    x = dt.date.fromisoformat(d)
    return f"{x.month}/{x.day}（{WD[x.weekday()]}）"


def table(rows, a="hold_stop", b="hold_nostop"):
    L = ["| 買った日 | 損切りあり 利益金額 | 利益率 | 損切りなし 利益金額 | 利益率 |", "|---|---|---|---|---|"]
    for r in rows:
        if not r["has_rec"]:
            L.append(f"| {_lab(r['day'])} | 記録なし | | | |")
        elif r["n_sig"] == 0:
            L.append(f"| {_lab(r['day'])} | {'候補なし' if not r.get('n_rec') else '予約（B）の候補だけ（今は注文しない）'} | | | |")
        elif not r["bought"]:
            L.append(f"| {_lab(r['day'])} | 候補あり・買えず | | | |")
        else:
            A, B = r["res"][a], r["res"][b]
            L.append(f"| {_lab(r['day'])} | {A:+,.0f}ドル | {A / CAP * 100:+.1f}% | {B:+,.0f}ドル | {B / CAP * 100:+.1f}% |")
    bb = [r for r in rows if r["bought"]]
    if bb:
        sa, sb = sum(r["res"][a] for r in bb), sum(r["res"][b] for r in bb)
        better = sum(r["res"][a] > r["res"][b] + 0.5 for r in bb)
        worse = sum(r["res"][a] < r["res"][b] - 0.5 for r in bb)
        L.append("")
        L.append(f"買った日 {len(bb)}日（日ごとに別々に12,000ドルから）: 損切りあり 1日平均 {sa / len(bb):+,.0f}ドル（{sa / len(bb) / CAP * 100:+.1f}%）・プラス{sum(r['res'][a] > 0 for r in bb)}日、"
                 f"損切りなし 1日平均 {sb / len(bb):+,.0f}ドル（{sb / len(bb) / CAP * 100:+.1f}%）・プラス{sum(r['res'][b] > 0 for r in bb)}日。"
                 f"損切りありの方が良かった日 {better}日・損切りなしの方が良かった日 {worse}日・同じ {len(bb) - better - worse}日（損切りに届いた銘柄がない日）")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rec_dir")
    ap.add_argument("--from", dest="d_from", default="2026-11-01")
    ap.add_argument("--to", dest="d_to")
    ap.add_argument("--rule-exits", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--json")
    a = ap.parse_args()
    res = compute(a.rec_dir, a.d_from, a.d_to)
    txt = [f"株価の最終日: {res['last']}（利益金額・利益率はこの日の終値まで）", "", table(res["rows"])]
    if a.rule_exits:
        txt += ["", "ルールの手じまいも入れた場合:", "", table(res["rows"], "rule_stop", "rule_nostop")]
    s = "\n".join(txt)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(s + "\n")
    else:
        print(s)
    if a.json:
        json.dump(res, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
