#!/usr/bin/env python3
"""毎朝の記録の候補で「守りの形（V60d10e20）」を再現する（2026-12-07 ユーザーの指示「検証して」、確かめ C）。

tools/theme_replay.py の再現（毎朝の記録 record.json の候補・4銘柄の枠・同じ業種2銘柄まで・損切り15%・ルールの手じまい・
急落の底の指値）に、次の2つを足して、今のルールと並べる。著者の判定は使わない。
  - 待っている現金をQQQに置く: 現金を前の日の引け→寄り付き、寄り付き→引けのQQQの値動きで増減させる。
    株を買うときはQQQを売る手数料（片道0.1%）を引く（backtest_retest.py の port と同じ考え方）。
  - 守り（V60d10e20）の日は保有2銘柄まで: 合図の日が次のどちらかの期間に入るとき、保有が2銘柄未満のときだけ買う。
      (1) VIXの終値が5取引日前の終値より60%以上高い日から10取引日（その日を含む）
      (2) 大手4社（MSFT・GOOGL・AMZN・META）の決算の翌取引日の値動きが、その季節で4社そろった日に平均−3%以下なら、その日から20取引日
    どちらもその日の引けで分かる値（backtest_retest.py の vixj60_10・eavg20 と同じ計算）。
株価は Yahoo（tools/theme_scan.py の fetch_daily）から取り、取れない銘柄はバックテストのデータ（~/.cache/stock_backtest/prices、
`python3 tools/backtest_cache.py restore` で戻す）を使う。--cache は Yahoo を使わずデータだけで計算する（Yahoo に届かないセッション用）。
大手4社の決算日は、データの earnings.json に、まだ取っていない日だけ Nasdaq の決算カレンダー（無料）から足す（取れなければデータだけ）。

週次レビュー（tools/theme_review.py の累計の節9）で毎週、2026-10-01 から（参考。この形はこの期間を含むデータで選んだ）と、
2026-12-04 の引けの合図から（選んだ後の答え合わせ）の2つを出す（2026-12-07 ユーザーの指示「検証して」の確かめ3。売買のルールは変えない）。

使い方:
  git fetch origin claude/ecstatic-tesla-660dhs && mkdir -p /tmp/rec && git archive FETCH_HEAD テーマ監視 | tar -x -C /tmp/rec
  python3 tools/replay_defense.py /tmp/rec/テーマ監視 [--start 2026-10-01] [--capital 12000] [--out FILE] [--cache]
数値の事実だけで、Claudeの売買判断は含まない。
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import theme_replay as tr   # noqa: E402
from candidate_cohorts import cache_daily   # noqa: E402

CACHE = os.path.expanduser("~/.cache/stock_backtest")
BIG4 = ("MSFT", "GOOGL", "AMZN", "META")


def cached_or_yahoo(sym):
    d = None
    try:
        from theme_scan import fetch_daily
        d = fetch_daily(sym)
    except Exception:   # 取れなければデータを使う
        d = None
    return d or cache_daily(sym)


def big4_earnings(lo, fetch=True):
    """大手4社の決算日 {銘柄: [日付, ...]}。データの earnings.json に、lo 以降でまだ取っていない平日を Nasdaq の決算カレンダーから足す"""
    pe, pd_ = os.path.join(CACHE, "earnings.json"), os.path.join(CACHE, "earnings_days.json")
    ej = json.load(open(pe)) if os.path.exists(pe) else {}
    done = set(json.load(open(pd_))) if os.path.exists(pd_) else set()
    out = {s: sorted({x[0] for x in ej.get(s, [])}) for s in BIG4}
    if not fetch:
        return out, 0
    import datetime as dt
    from concurrent.futures import ThreadPoolExecutor
    from fetch_earnings_history import one
    d, days = dt.date.fromisoformat(lo), []
    while d <= dt.date.today():
        if d.weekday() < 5 and d.isoformat() not in done:
            days.append(d.isoformat())
        d += dt.timedelta(days=1)
    got = 0
    if days and one(days[-1])[1] is None:   # 届かないときは待たずにデータだけで判定する
        return out, 0
    if days:
        with ThreadPoolExecutor(6) as ex:
            for day, rows in ex.map(one, days):
                if rows is None:
                    continue
                got += 1
                for sym, _ in rows:
                    if sym in BIG4 and day not in out[sym]:
                        out[sym] = sorted(out[sym] + [day])
    return out, got


def defense_days(get=cache_daily, earn=None, vix_th=0.60, vix_n=10, e_th=0.03, e_n=20):
    """守りの日（合図の日の集合）と、それぞれの理由"""
    q = get("QQQ")
    days = q["date"]
    di = {d: i for i, d in enumerate(days)}
    vx = get("^VIX")
    vm = dict(zip(vx["date"], vx["c"]))
    vv = [vm.get(d) for d in days]
    why = {}

    def hold(d0, n, tag):
        for j in range(di[d0], min(len(days), di[d0] + n)):
            why.setdefault(days[j], []).append(tag)

    vix_on = [days[k] for k in range(5, len(days)) if vv[k] and vv[k - 5] and vv[k] / vv[k - 5] - 1 >= vix_th]
    for d in vix_on:
        hold(d, vix_n, f"VIX急上昇（{d}）")
    if earn is None:
        earn, _ = big4_earnings("2099-01-01", fetch=False)
    rx = []
    for s in BIG4:
        g = get(s)
        if not g:
            continue
        gp = {d: k for k, d in enumerate(g["date"])}
        for d0 in earn.get(s, []):
            if d0 < "2014-06-01" or d0 not in gp or gp[d0] + 1 >= len(g["date"]):
                continue
            k = gp[d0]
            d1 = g["date"][k + 1]
            if d1 in di:
                rx.append((d1, s, g["c"][k + 1] / g["c"][k] - 1))
    rx.sort()
    seas, cur = [], []
    for r in rx:
        if cur and di[r[0]] - di[cur[-1][0]] > 20:
            seas.append(cur)
            cur = []
        cur.append(r)
    if cur:
        seas.append(cur)
    e_on = []
    for sz in seas:
        if len({r[1] for r in sz}) == 4 and sum(r[2] for r in sz) / len(sz) <= -e_th:
            d = sz[-1][0]
            e_on.append((d, sz))
            hold(d, e_n, f"大手4社の決算の平均{sum(r[2] for r in sz) / len(sz) * 100:+.1f}%（{d}）")
    return why, vix_on, e_on, days, seas


class R2(tr.Replay):
    GET = staticmethod(cache_daily)

    def get(self, sym):
        d = self.GET(sym)
        return tr.ts.cut(d, self.asof) if d and self.asof else d

    def sim(self, idle=None, cap_days=None, cap_n=2, use_etf=False):
        """theme_replay.Replay.simulate（cbk などの形を除いたもの）に、待っている現金のQQQと、守りの日の保有の上限を足した形"""
        COST, SLOTS, GCAP = tr.COST, tr.SLOTS, tr.GCAP
        cal = sorted({d for s in self.data.values() for d in s["date"] if d >= self.recs[0]["trade_date"]})
        rec_by = {r["trade_date"]: r for r in self.recs}
        q = self.get(idle) if idle else None
        qi = {d: i for i, d in enumerate(q["date"])} if q else {}
        cash, pos, done, curve, capped = self.cap0, [], [], [], []
        for di, day in enumerate(cal):
            if di and q and day in qi and qi[day] > 0 and cash > 0:   # 前の日の引け→寄り付き（始めの日は引けから始めるので数えない）
                cash *= q["o"][qi[day]] / q["c"][qi[day] - 1]
            for p in sorted(pos, key=lambda p: p["sym"]):
                if p["exit_date"] == day and not p["why"].startswith("保有中"):
                    cash += p["amt"] * (1 + p["ret"] + 2 * COST) * (1 - COST)
                    pos.remove(p)
                    done.append(p)
            prev = cal[di - 1] if di else None
            for back in cal[max(0, di - tr.ts.C_LIMIT_DAYS):di]:
                r = rec_by.get(back)
                if not r:
                    continue
                for c in self.sigs(r):
                    if len(pos) >= SLOTS or any(p["sym"] == c["sym"] for p in pos):
                        continue
                    t = self.plan(r, c, use_etf)
                    if not t or t["buy"] != day:
                        continue
                    g = self.ind.get(c["sym"])
                    if g and sum(1 for p in pos if self.ind.get(p["sym"]) == g) >= GCAP:
                        continue
                    if cap_days and r["trade_date"] in cap_days and len(pos) >= cap_n:
                        capped.append((r["trade_date"], day, c["sym"], t["rule"]))
                        continue
                    eq = cash + sum(p["amt"] * self.ratio(p, prev) for p in pos)
                    amt = min(eq / SLOTS, cash)
                    if amt <= 1:
                        continue
                    cash -= amt
                    if q:
                        cash -= min(cash, amt * COST)   # 置いていたQQQを売る手数料
                    pos.append({**t, "amt": amt * (1 - COST)})
            if di and q and day in qi and cash > 0:   # 寄り付き→引け
                cash *= q["c"][qi[day]] / q["o"][qi[day]]
            curve.append((day, cash + sum(p["amt"] * self.ratio(p, day) for p in pos)))
        peak, mdd = 0, 0
        for _, v in curve:
            peak = max(peak, v)
            mdd = max(mdd, 1 - v / peak)
        return {"final": curve[-1][1] if curve else self.cap0, "mdd": mdd, "done": done, "open": pos, "curve": curve, "capped": capped}


FORMS = [("今のルール", {}), ("＋待っている現金をQQQに置く", {"idle": "QQQ"}),
         ("＋待っている現金をQQQに置く＋守り（V60d10e20）の日は保有2銘柄まで", {"idle": "QQQ", "def": True}),
         ("＋守り（V60d10e20）の日は保有2銘柄まで（QQQなし）", {"def": True})]   # 2026-12-07: 最大下落率は下がる形（年率は確かめられない）


def run(rec_dir, start, capital, get, earn):
    recs = [r for r in tr.load_records(rec_dir) if r["trade_date"] >= start]
    if not recs:
        return None
    R2.GET = staticmethod(get)
    rp = R2(recs, capital)
    why, vix_on, e_on, _, seas = defense_days(get, earn)
    cap_days = {d for d in why if d >= start}
    res = {}
    for nm, kw in FORMS:
        kw = dict(kw)
        if kw.pop("def", False):
            kw["cap_days"] = cap_days
        res[nm] = rp.sim(**kw)
    return {"recs": recs, "rp": rp, "why": why, "vix_on": vix_on, "e_on": e_on, "seas": seas, "cap_days": cap_days, "res": res}


def days_lines(o, start, w):
    for d, sz in o["e_on"]:
        if d >= start:
            w(f"- 大手4社の決算: {d} に4社がそろい、翌日の値動きの平均 {sum(r[2] for r in sz) / len(sz) * 100:+.1f}%（"
              + "・".join(f"{s} {d1} {x * 100:+.1f}%" for d1, s, x in sz) + "）→ その日から20取引日")
    for d in o["vix_on"]:
        if d >= start:
            w(f"- VIXの急上昇: {d}（5取引日前より60%以上高い）→ その日から10取引日")
    cd = sorted(o["cap_days"])
    w(f"- 守りの日: {len(cd)}取引日" + (f"（{cd[0]}〜{cd[-1]}）" if cd else ""))
    last = o["seas"][-1] if o["seas"] else []
    if last and len({r[1] for r in last}) < 4:
        w(f"- 決算の季節の途中: " + "・".join(f"{s} {d1} {x * 100:+.1f}%" for d1, s, x in last) + "（4社そろったら判定）")


def table(o, capital, w):
    w(f"| 形 | 最終の資金（{capital:,.0f}ドルから） | 損益 | 最大下落率（含み損込み） | 売った売買 | 持っている | 守りで見送った買い |")
    w("|---|---|---|---|---|---|---|")
    for nm, _ in FORMS:
        r = o["res"][nm]
        w(f"| {nm} | {r['final']:,.0f} | {(r['final'] / capital - 1) * 100:+.1f}% | {r['mdd'] * 100:.1f}% | {len(r['done'])} | {len(r['open'])} | {len(r['capped'])} |")


STARTS = [("2026-10-01", "運用の期間の始めから（参考。V60d10e20 はこの期間を含むデータで選んだので、答え合わせにはならない）"),
          ("2026-12-04", "選んだ後から（答え合わせの本番。12/04 の引けまでのデータで選んだ形を、12/04 の引けの合図〔12/07 に買う分〕から後の毎朝の候補に当てる）")]


def section(rec_dir, capital=12000, get=cached_or_yahoo, fetch_earn=True,
            title="## 9. 守りの形（V60d10e20）の答え合わせ（ルールは変えずに記録だけ。著者の判定もClaudeの判断も使わない）"):
    """週次レビュー（累計）の節9"""
    earn, got = big4_earnings("2026-07-01", fetch=fetch_earn)
    memo = {}

    def get_(sym, _g=get):
        if sym not in memo:
            memo[sym] = _g(sym)
        return memo[sym]
    get = get_
    L = [title, ""]
    w = L.append
    w("「待っている現金をQQQに置く＋守り（VIXが5取引日で+60%以上の日から10取引日、または大手4社〔MSFT・GOOGL・AMZN・META〕の決算の翌日の平均が"
      "−3%以下の日から20取引日）の日は保有2銘柄まで」を、毎朝の記録の候補に当てて今のルールと並べる（`tools/replay_defense.py`。2026-12-07 ユーザーの指示「検証して」）。"
      "バックテストでは年率と最大下落率の両方が良くなると確かめられなかった（`新分析ツール/バックテスト結果/実際の運用の期間の確認_2026-10-23/守りV60d10e20を統計・税・毎朝の記録で確かめる_2026-12-07.md`）"
      "ので採用はしていない。元の株で計算（2倍ETFは使わない）、片道0.1%込み。\n")
    for start, lab in STARTS:
        o = run(rec_dir, start, capital, get, earn)
        w(f"### {lab}\n")
        if not o:
            w("まだ記録がない。\n")
            continue
        w(f"合図 {o['recs'][0]['trade_date']}〜{o['recs'][-1]['trade_date']}、株価 {o['rp'].last} まで。\n")
        days_lines(o, start, w)
        w("")
        table(o, capital, w)
        w("")
    if fetch_earn and not got:
        w("- 大手4社の決算日は Nasdaq に届かなかったので、データ（earnings.json）にある日だけで判定した。")
    w("- 数値の事実だけで、Claudeによる個別銘柄の売買判断ではない。")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--start", default="2026-10-01")
    ap.add_argument("--capital", type=float, default=12000)
    ap.add_argument("--out")
    ap.add_argument("--cache", action="store_true", help="Yahoo・Nasdaq を使わず、バックテストのデータ（restore したもの）だけで計算する")
    ap.add_argument("--section", action="store_true", help="週次レビューの節9の形で出す")
    a = ap.parse_args()
    get = cache_daily if a.cache else cached_or_yahoo
    if a.section:
        text = section(a.dir, a.capital, get, fetch_earn=not a.cache)
    else:
        earn, _ = big4_earnings("2026-07-01", fetch=not a.cache)
        o = run(a.dir, a.start, a.capital, get, earn)
        L = []
        w = L.append
        w(f"# 毎朝の記録の候補で守りの形（V60d10e20）を再現（{o['recs'][0]['trade_date']}〜{o['recs'][-1]['trade_date']} の合図、株価 {o['rp'].last} まで）\n")
        w("著者の判定は使わず、ルールの合図だけで売買した場合（tools/theme_replay.py と同じ再現）。元の株で計算（2倍ETFは使わない）。片道0.1%込み。\n")
        w("## 守りの日（この期間）\n")
        days_lines(o, a.start, w)
        w("\n## 結果\n")
        table(o, a.capital, w)
        res = o["res"]
        r3 = res[FORMS[2][0]]   # QQQ＋守り
        if r3["capped"]:
            w("\n## 守りの日に保有2銘柄で見送った買い\n")
            w("| 合図の日 | 買うはずだった日 | 銘柄 | ルール |")
            w("|---|---|---|---|")
            for x in r3["capped"]:
                w(f"| {x[0]} | {x[1]} | {x[2]} | {x[3]} |")
        base = res[FORMS[1][0]]
        bs_ = {(p["sym"], p["buy"]) for p in base["done"] + base["open"]}
        os_ = {(p["sym"], p["buy"]) for p in r3["done"] + r3["open"]}
        only_b = [p for p in base["done"] + base["open"] if (p["sym"], p["buy"]) not in os_]
        only_o = [p for p in r3["done"] + r3["open"] if (p["sym"], p["buy"]) not in bs_]
        if only_b or only_o:
            w("\n## 売買の違い（QQQだけの形 → 守りを足した形）\n")
            w("| 銘柄 | ルール | 買った日 | 売った日 | 理由 | 損益 |")
            w("|---|---|---|---|---|---|")
            for tag, ps in (("（守りの形では買わない）", only_b), ("（守りの形だけ買う）", only_o)):
                for p in sorted(ps, key=lambda p: p["buy"]):
                    w(f"| {tag}{p['sym']} | {p['rule']} | {p['buy']} | {p['exit_date']} | {p['why']} | {p['ret'] * 100:+.1f}% |")
        w("\n## 月末の資金\n")
        w("| 日 | " + " | ".join(nm for nm, _ in FORMS) + " |")
        w("|---|" + "---|" * len(FORMS))
        curves = {nm: dict(res[nm]["curve"]) for nm, _ in FORMS}
        ds = [d for d, _ in res[FORMS[0][0]]["curve"]]
        for i, d in enumerate(ds):
            if i + 1 == len(ds) or ds[i + 1][:7] != d[:7]:
                w(f"| {d} | " + " | ".join(f"{curves[nm].get(d, 0):,.0f}" for nm, _ in FORMS) + " |")
        w("\n- 数値の事実だけで、Claudeによる個別銘柄の売買判断ではない。")
        text = "\n".join(L) + "\n"
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    print(text)


if __name__ == "__main__":
    main()
