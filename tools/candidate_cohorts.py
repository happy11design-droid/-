#!/usr/bin/env python3
"""毎朝の候補を「その日ごとに買った」場合の成績（2026-12-03 ユーザーの指示）

**注意（2026-12-20）: この計算はルールどおりではない**（その日の候補を全部同じ金額で買う。4銘柄の枠・資金12,000ドル・同じ業種の上限・2倍ETFなし、
予約Bも約定扱い）。「〇月〇日の候補を買っていたら今日までどうだったか」「日ごとに買った場合」は tools/rule_cohorts.py で計算する。
週次レビューの節8も 2026-12-20 から rule_cohorts.py（ユーザーの指示「置き換えて」）。ここは候補1件ごとの平均を見たいときの参考だけ。

「10月1日の候補を買って今日まで持った成績、10月2日の候補を買って今日まで持った成績…を続けたときに判定が正しいのか」を、
毎朝の記録（record.json）と最新の株価で計算する。週次レビュー（tools/theme_review.py の累計）の節8として毎週出す。

2つの持ち方:
  (1) 今日まで持つ: 買った日から最新の終値まで持ちっぱなし（ユーザーの指定）
  (2) ルールどおり: 損切り15%（日中の逆指値）＋ルールの手じまい（引けで成立→翌日の寄り付き）。theme_review.follow と同じ
  （--json の行には、損切りなし・ルールの手じまいだけの結果も rule_ns_ret などで入る。2026-12-19）
買い方（theme_review の節2と同じ。ただし予約（B）は約定の記録ではなく、値段が届いたかで機械的に約定させる）:
  A（成行）= 翌日の寄り付き。上限（limit）を超えたら買わない
  急落の底（A、limit_buy あり。2026-11-03〜）= 合図の日の終値の2%下に指値、3取引日。先に終値が5日線を上回ったら取り消し。2日目・3日目の再掲は数えない
  B（予約）= 翌日だけ有効の逆指値（stop_buy）・指値（limit_buy）。届けば約定（2026-10-25 で予約の注文はやめた）
片道0.1%のコスト込み。数値の事実だけで、Claudeの売買判断は含まない。

使い方:
  tools/candidate_cohorts.py <record.json を置いたディレクトリ> [--asof YYYY-MM-DD] [--out FILE] [--json FILE] [--cache]
  株価は Yahoo（tools/theme_scan.py の fetch_daily）から取り、取れない銘柄はバックテストのデータ（~/.cache/stock_backtest/prices、
  `python3 tools/backtest_cache.py restore` で戻す）を使う。--cache は Yahoo を使わずデータだけで計算する（Yahoo に届かないセッション用）。
  データは週次レビュー（土曜のRoutine）が `backtest_cache.py refresh --watch --records` と `save` で新しくする（手順書 2-3）。
どのセッションでも:
  git fetch origin claude/ecstatic-tesla-660dhs && mkdir -p /tmp/rec && git archive FETCH_HEAD テーマ監視 | tar -x -C /tmp/rec
  python3 tools/backtest_cache.py restore && python3 tools/candidate_cohorts.py /tmp/rec/テーマ監視 --cache --out /tmp/cohorts.md
"""
import argparse
import collections
import glob
import json
import os
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backtest_swing as bs   # noqa: E402
import backtest_trend as bt   # noqa: E402

STOP, COST = 0.15, 0.001


def rule_of(kind):
    for k in ("新高値", "急落", "ボリンジャー", "ミネルヴィニ", "ワインスタイン"):
        if k in kind:
            return k
    return "?"


def load_records(rec_dir):
    by_td = {}
    for f in sorted(glob.glob(os.path.join(rec_dir, "**", "*.json"), recursive=True)):
        try:
            r = json.load(open(f, encoding="utf-8"))
        except (ValueError, OSError):
            continue
        if isinstance(r, dict) and r.get("trade_date") and "candidates" in r:
            by_td[r["trade_date"]] = r      # 同じ取引日の記録が2つあれば後の方（実行日の新しい方）
    return [by_td[k] for k in sorted(by_td)]


def cut(d, asof):
    if not asof:
        return d
    n = sum(1 for x in d["date"] if x <= asof)
    return {k: v[:n] for k, v in d.items()}


def compute(recs, getdata, asof=None):
    """getdata(sym) -> 日足の dict（date/o/h/l/c/v）か None。行のリストを返す"""
    from theme_review import follow   # 週次レビューと同じ手じまい
    cache, rows = {}, []
    for r in recs:
        T = r["trade_date"]
        for c in r["candidates"]:
            sym, kind = c["sym"], c.get("kind") or ""
            if "日目）" in kind:
                continue
            if sym not in cache:
                d = getdata(sym)
                if d:
                    d = cut(d, asof)
                    if len(d["c"]) > 60:
                        bt.prepare(d)
                        bs.prepare(d)
                    else:
                        d = None
                cache[sym] = d
            s = cache[sym]
            row = {"td": T, "sym": sym, "kind": kind, "rule": rule_of(kind), "pat": c.get("pattern") or "?",
                   "verdict": c.get("verdict") or "", "rs": c.get("rs")}
            if not s or T not in s["date"]:
                rows.append({**row, "status": "株価なし"})
                continue
            i = s["date"].index(T)
            if i + 1 >= len(s["c"]):
                rows.append({**row, "status": "まだ買えない"})
                continue
            k, px = i + 1, s["o"][i + 1]
            if row["pat"] == "A" and "急落" in kind and c.get("limit_buy"):
                k = None
                for j in range(i + 1, min(i + 4, len(s["c"]))):
                    if s["l"][j] <= c["limit_buy"]:
                        k = j
                        break
                    if s["c"][j] > sum(s["c"][j - 4:j + 1]) / 5:
                        break
                if k is None:
                    rows.append({**row, "status": "指値に届かず見送り"})
                    continue
                px = min(s["o"][k], c["limit_buy"])
            elif row["pat"] == "B":
                if c.get("stop_buy"):
                    if s["h"][k] < c["stop_buy"]:
                        rows.append({**row, "status": "予約に届かず"})
                        continue
                    px = max(s["o"][k], c["stop_buy"])
                elif c.get("limit_buy"):
                    if s["l"][k] > c["limit_buy"]:
                        rows.append({**row, "status": "予約に届かず"})
                        continue
                    px = min(s["o"][k], c["limit_buy"])
            elif c.get("limit") and px > c["limit"]:
                rows.append({**row, "status": "上限を超えて買わない"})
                continue
            last = len(s["c"]) - 1
            rule = {"急落": "急落"}.get(row["rule"], row["rule"])
            od, op, why = follow(rule, s, k, px, px * (1 - STOP))
            od2, op2, why2 = follow(rule, s, k, px, 0.0)   # 2026-12-19: 損切りなし（ルールの手じまいだけ）と比べるため
            rows.append({**row, "status": "約定", "buy_date": s["date"][k], "buy": px, "last_date": s["date"][last],
                         "last": s["c"][last], "hold": s["c"][last] / px - 1 - 2 * COST,
                         "low": min(s["l"][j] for j in range(k, last + 1)) / px - 1,
                         "exit_date": od, "exit": op, "why": why, "rule_ret": op / px - 1 - 2 * COST,
                         "exit_ns_date": od2, "exit_ns": op2, "why_ns": why2, "rule_ns_ret": op2 / px - 1 - 2 * COST})
    return rows


def pct(x):
    return f"{x * 100:+.1f}%"


def section(rows, title="## 8. 日ごとに候補を買った場合（その日の候補を全部買い、今日まで持つ／ルールどおり）"):
    L = []
    w = L.append
    f = [r for r in rows if r["status"] == "約定"]
    lastd = max((r["last_date"] for r in f), default="-")
    w(title + "\n")
    w(f"毎朝の候補（表に出した候補。予約（B）は値段が届いたら約定とみなす）を、その日ごとに全部買った場合。株価は {lastd} の引けまで。"
      "「今日まで」は買った日から最新の終値まで持ちっぱなし、「ルールどおり」は損切り15%とルールの手じまいで売った場合（売っていなければ最新の終値）。"
      "1件＝同じ金額。片道0.1%込み。同じ銘柄が続けて候補に出た日は、それぞれの日に買ったものとして数える。\n")
    if not f:
        w("約定した候補なし\n")
        return "\n".join(L)

    def line(lab, g):
        h, q = [r["hold"] for r in g], [r["rule_ret"] for r in g]
        return (f"| {lab} | {len(g)} | {pct(st.mean(h))} | {pct(st.median(h))} | {sum(x > 0 for x in h)} | "
                f"{pct(st.mean(q))} | {sum(x > 0 for x in q)} | {sum(r['why'] == '損切り' for r in g)} |")
    w("| 区分 | 件数 | 今日まで 平均 | 今日まで 中央値 | 今日まで プラス | ルールどおり 平均 | ルールどおり プラス | 損切り |")
    w("|---|---|---|---|---|---|---|---|")
    w(line("全部", f))
    groups = [("著者: 買い", lambda r: r["verdict"].startswith("買い")), ("著者: 様子見", lambda r: r["verdict"] == "様子見"),
              ("成行・指値（A）", lambda r: r["pat"] == "A"), ("予約（B）", lambda r: r["pat"] == "B")]
    for k in ("ボリンジャー", "急落", "新高値", "ミネルヴィニ", "ワインスタイン"):
        groups.append((f"ルール: {k}", lambda r, k=k: r["rule"] == k))
    for lab, fn in groups:
        g = [r for r in f if fn(r)]
        if g:
            w(line(lab, g))
    seen, u = set(), []
    for r in f:
        if (r["sym"], r["rule"]) not in seen:
            seen.add((r["sym"], r["rule"]))
            u.append(r)
    w(line("同じ銘柄・ルールは最初の日だけ", u))
    w("")
    w("| シグナルの日 | 件数 | 今日まで 平均 | プラス | ルールどおり 平均 | プラス | 銘柄（★＝著者が買い、数字は今日までの損益） |")
    w("|---|---|---|---|---|---|---|")
    by = collections.defaultdict(list)
    for r in f:
        by[r["td"]].append(r)
    for d in sorted(by):
        g = by[d]
        h, q = [r["hold"] for r in g], [r["rule_ret"] for r in g]
        names = " ".join(f"{r['sym']}{'★' if r['verdict'].startswith('買い') else ''}{r['hold'] * 100:+.0f}" for r in g)
        w(f"| {d} | {len(g)} | {pct(st.mean(h))} | {sum(x > 0 for x in h)} | {pct(st.mean(q))} | {sum(x > 0 for x in q)} | {names} |")
    other = collections.Counter(r["status"] for r in rows if r["status"] != "約定")
    if other:
        w("\n- 買わなかった候補: " + "、".join(f"{k} {v}件" for k, v in other.items()))
    w("- 計算は数値の事実だけで、Claudeによる個別銘柄の売買判断ではない。")
    return "\n".join(L) + "\n"


CACHE = os.path.expanduser("~/.cache/stock_backtest/prices")


def cache_daily(sym):
    """バックテストのデータの日足（分割調整済み・配当調整なし）。なければ None"""
    p = os.path.join(CACHE, sym + ".json")
    if not os.path.exists(p):
        return None
    rows = json.load(open(p))
    return {"date": [r[0] for r in rows], "o": [r[1] for r in rows], "h": [r[2] for r in rows], "l": [r[3] for r in rows],
            "c": [r[4] for r in rows], "v": [r[5] or 0 for r in rows]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--asof")
    ap.add_argument("--out")
    ap.add_argument("--json")
    ap.add_argument("--cache", action="store_true", help="Yahooを使わず、バックテストのデータ（restore したもの）だけで計算する")
    a = ap.parse_args()
    if a.cache:
        get = cache_daily
    else:
        from theme_scan import fetch_daily

        def get(sym):
            d = None
            try:
                d = fetch_daily(sym)
            except Exception:   # 取れなければデータを使う
                d = None
            return d or cache_daily(sym)
    rows = compute(load_records(a.dir), get, a.asof)
    text = section(rows)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    if a.json:
        json.dump(rows, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(text)


if __name__ == "__main__":
    main()
