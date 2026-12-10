#!/usr/bin/env python3
"""始める日をずらして、毎朝のツールをルールどおりに使った場合の成績を並べる（2026-12-11 ユーザーの指示
「分析ツールで11月から始めて日付をずらして1日おきに本日までルール通り実行した場合のそれぞれの成績を表示して。利益になっているタイミングはありますか？」）。

計算は週次レビューの節6（tools/theme_replay.py。著者の判定は使わず、毎朝の記録の合図だけで、4銘柄の枠・1銘柄＝資金÷4・
同じ業種2銘柄まで・損切り15%・ルールの手じまい・急落の底の指値・2倍ETFは案1）と同じ。違うのは始める日だけ:
  開始日 X ＝ X の朝（日本時間）のレポートから従い、その夜の米国の取引で最初の注文を出す。
  つまり X の前の取引日を「合図の日」とする記録（trade_date）から後だけを使い、資金はその日の引けに現金で始める。
参考として「待っている現金をQQQに置く」形（tools/replay_defense.py の R2.sim(idle="QQQ")）も並べる。
株価は Yahoo（tools/theme_scan.py の fetch_daily）から取り、取れない銘柄はバックテストのデータ（--cache はデータだけ）。
数値の事実だけで、Claudeの売買判断は含まない。

どのセッションでも:
  git fetch origin claude/ecstatic-tesla-660dhs && mkdir -p /tmp/rec && git archive FETCH_HEAD テーマ監視 | tar -x -C /tmp/rec
  python3 tools/backtest_cache.py restore
  python3 tools/replay_starts.py /tmp/rec/テーマ監視 --from 2026-11-02 --every 2 --out /tmp/starts.md
"""
import argparse
import os
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_defense as rd   # noqa: E402
import theme_replay as tr     # noqa: E402
from candidate_cohorts import cache_daily   # noqa: E402


def run(rec_dir, start_from, every, capital, get, to=None):
    allr = tr.load_records(rec_dir)
    rd.R2.GET = staticmethod(get)
    rp = rd.R2(allr, capital)          # 急落の底の指値を使い始めた日（limit_from）は記録の全体から決める
    cal = rp.spy["date"]
    days = [d for d in cal if d >= start_from and (not to or d <= to)]
    rows = []
    for n, x in enumerate(days):
        sig = cal[cal.index(x) - 1]
        rp.recs = [r for r in allr if r["trade_date"] >= sig]
        if not rp.recs:
            continue
        rows.append({"start": x, "sig": sig, "pick": n % every == 0,
                     "etf": rp.sim(use_etf=True), "qqq": rp.sim(use_etf=True, idle="QQQ"), "stock": rp.sim(use_etf=False)})
    return rp, allr, rows


def pct(x):
    return f"{x * 100:+.1f}%"


def report(rp, allr, rows, capital, every):
    L = []
    w = L.append
    w(f"# 始める日をずらして毎朝のツールをルールどおりに使った場合（株価は {rp.last} の引けまで）\n")
    w("計算は週次レビューの節6（`tools/theme_replay.py`）と同じ: 著者の判定は使わず、毎朝の記録の合図（表に出した候補＋枠外で省いた候補、"
      "パターンAだけ）を、4銘柄の枠・1銘柄＝前の日の引けの資金÷4・同じ業種2銘柄まで・記録の買う順番どおりに売買する。"
      "損切り15%（日中の逆指値）、ルールの手じまい（押し目は上部バンドの指値・大陰線、急落の底は5日線・大陰線・指値は合図の日の終値の2%下で3取引日、"
      "順張りは50日線割れ・かぶせ線）、2倍ETFは案1（合図の日にS&P500が20週線で上昇なら）。片道0.1%。"
      f"資金 {capital:,.0f}ドル。\n")
    w("- 開始日 X ＝ X の朝（日本時間）のレポートから従い、その夜の米国の取引で最初の注文を出す（X の前の取引日の合図から使う）。")
    w(f"- 「1日おき」は米国の取引日で数えた（{every}取引日ごと）。間の日も下の「全部の取引日」に出す。")
    w("- 「待っている現金をQQQ」は参考（2026-10-11 のユーザー決定の置き場所。週次レビューの節6には入っていない）。現金をQQQの値動きで増減させ、株を買うときはQQQを売る手数料を引く。")
    have = {r["trade_date"] for r in allr}
    cal = rp.spy["date"]
    lo = rows[0]["sig"] if rows else None
    miss = [d for d in cal if lo and lo <= d < rp.last and d not in have]
    if miss:
        w(f"- 毎朝の記録がない合図の日: {'、'.join(miss)}（その日の合図は入っていない）")
    w("")

    def table(sel, title):
        w(f"## {title}\n")
        w(f"| 開始日 | 最初に使う合図の日 | {rp.last[5:]}の資金 | 損益 | 最大下落率 | 売った売買（勝ち/件数） | 保有中（含み益/件数） | 参考: 待っている現金をQQQ | 参考: 2倍ETFを使わない |")
        w("|---|---|---|---|---|---|---|---|---|")
        for r in sel:
            a = r["etf"]
            w(f"| {r['start']} | {r['sig']} | {a['final']:,.0f}ドル | {pct(a['final'] / capital - 1)} | {a['mdd'] * 100:.1f}% | "
              f"{sum(p['ret'] > 0 for p in a['done'])}/{len(a['done'])} | {sum(p['ret'] > 0 for p in a['open'])}/{len(a['open'])} | "
              f"{pct(r['qqq']['final'] / capital - 1)} | {pct(r['stock']['final'] / capital - 1)} |")
        rets = [r["etf"]["final"] / capital - 1 for r in sel]
        if rets:
            w(f"\n{len(rets)}通り: 利益 {sum(x > 0 for x in rets)}通り、平均 {pct(st.mean(rets))}、中央値 {pct(st.median(rets))}、"
              f"一番良い {pct(max(rets))}、一番悪い {pct(min(rets))}。"
              f"待っている現金をQQQの形で利益 {sum(r['qqq']['final'] > capital for r in sel)}通り。\n")

    table([r for r in rows if r["pick"]], f"{every}取引日ごと（依頼の「1日おき」）")
    table(rows, "全部の取引日（参考）")
    w("## 開始日ごとの売買（2倍ETFも使う今のルール）\n")
    for r in rows:
        if not r["pick"]:
            continue
        a = r["etf"]
        w(f"### 開始日 {r['start']}（{a['final']:,.0f}ドル、{pct(a['final'] / capital - 1)}）\n")
        ps = sorted(a["done"] + a["open"], key=lambda p: (p["buy"], p["sym"]))
        if not ps:
            w("買いなし\n")
            continue
        w("| 合図の日 | 銘柄 | ルール | 2倍ETF | 買った日 | 売った日（保有中は最新） | 株の損益 | 枠の損益 | 理由 |")
        w("|---|---|---|---|---|---|---|---|---|")
        for p in ps:
            w(f"| {p['sig']} | {p['sym']} | {p['rule']} | {p['etf'] or ''} | {p['buy']} | {p['exit_date']} | "
              f"{pct(p['stock_ret'])} | {pct(p['ret'])} | {p['why']} |")
        w("")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--from", dest="start_from", default="2026-11-02", help="最初の開始日（米国の取引日）")
    ap.add_argument("--to", help="最後の開始日")
    ap.add_argument("--every", type=int, default=2, help="何取引日ごとに表に出すか（2＝1日おき）")
    ap.add_argument("--capital", type=float, default=12000)
    ap.add_argument("--out")
    ap.add_argument("--cache", action="store_true", help="Yahooを使わず、バックテストのデータ（restore したもの）だけで計算する")
    a = ap.parse_args()
    get = cache_daily if a.cache else rd.cached_or_yahoo
    rp, allr, rows = run(a.dir, a.start_from, a.every, a.capital, get, a.to)
    text = report(rp, allr, rows, a.capital, a.every)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    print(text)


if __name__ == "__main__":
    main()
