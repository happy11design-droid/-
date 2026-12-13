#!/usr/bin/env python3
"""11月の下げで利益を出した投資家の手法から作った改善案を、毎朝の記録の候補で今のルールと並べる
（2026-12-12 ユーザーの指示「全て検証してみて」。案は `新分析ツール/バックテスト結果/実際の運用の期間の確認_2026-10-23/
11月の下げで利益を出した投資家の手法と改善案_2026-12-12.md` の 5.）。

計算は週次レビューの節6（tools/theme_replay.py）と、tools/replay_defense.py の R2.sim（待っている現金・守りの日の保有の上限）と同じ。
著者の判定は使わない。4銘柄の枠・1銘柄＝前の日の引けの資金÷4・同じ業種2銘柄まで・損切り15%・ルールの手じまい・急落の底の指値・
2倍ETFは案1（合図の日にS&P500が20週線で上昇なら）。片道0.1%。足した形は次のとおり（どれもその日の引けまでに分かる値で決める）。
  - 待っている現金の置き場所を、前の日の引けの状態で QQQ・BTAL・現金に切り替える（置き換えの日は売る分と買う分の片道0.1%ずつ）
      案1: 守りの日（V60d10e20）は BTAL、ほかの日は QQQ（または現金）
      案2: QQQ の終値が200日線の上なら QQQ、下なら BTAL
  - 守りの日は保有2銘柄まで（合図の日が守りの日で、保有が2銘柄以上なら買わない）
      V60d10e20（tools/replay_defense.py の defense_days）
      案3: ディストリビューション・デー（ナスダック総合指数の終値が前の日より0.2%以上下げ、出来高が前の日より多い日。25取引日たつか、
           その日の終値から5%以上上げたら数えない）が N 回以上の日（N=4〜7。backtest_retest.py の distIN と同じ計算）。QQQの出来高で数えた形も参考に並べる
  - 案A: 急落の底は同時に1銘柄（または2銘柄）まで（持っている急落の底の数で判定。約定しなかった指値は数えない）／急落の底は2倍ETFを使わない
  - 案B: 1日に新しく買うのは2銘柄（または1銘柄）まで（記録の買う順番で先のものから）
案4（アンカードVWAPの押し目）は毎朝の記録に合図がないので、ここでは再現できない（backtest_retest.py --stage opt2 の形で確かめる）。

株価は Yahoo（tools/theme_scan.py の fetch_daily）から取り、取れない銘柄はバックテストのデータ（--cache はデータだけ）。
BTAL は ~/.cache/stock_backtest/prices/BTAL.json にもある（2026-12-12 に足した）。
数値の事実だけで、Claudeの売買判断は含まない。

どのセッションでも:
  git fetch origin claude/ecstatic-tesla-660dhs && mkdir -p /tmp/rec && git archive FETCH_HEAD テーマ監視 | tar -x -C /tmp/rec
  python3 tools/backtest_cache.py restore
  python3 tools/replay_ideas.py /tmp/rec/テーマ監視 --from 2026-11-02 --out /tmp/ideas.md [--also 2026-10-02] [--cache]
"""
import argparse
import os
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_defense as rd   # noqa: E402
import theme_replay as tr     # noqa: E402

COST = tr.COST


def dist_days(q, ns=(4, 5, 6), drop=0.002, life=25, up=0.05):
    """ディストリビューション・デーの数が N 以上の日 {N: set(日付)}（その日の引けで分かる）"""
    c, v, days = q["c"], q["v"], q["date"]
    dd = {k for k in range(1, len(c)) if c[k] <= c[k - 1] * (1 - drop) and v[k] > v[k - 1] > 0}
    cnt = []
    for k in range(len(c)):
        n = 0
        for j in range(max(1, k - life + 1), k + 1):
            if j in dd and not any(c[x] >= c[j] * (1 + up) for x in range(j + 1, k + 1)):
                n += 1
        cnt.append(n)
    return {n: {days[k] for k in range(len(days)) if cnt[k] >= n} for n in ns}, {days[k]: cnt[k] for k in range(len(days))}, {days[k] for k in dd}


class R3(rd.R2):
    def open_ratio(self, t, day):
        """保有中の t の、day の寄り付きでの値段の比（買値に対する）。2倍ETFはETFの寄り付き"""
        if t["etf"]:
            e = self.etf[t["etf"]]
            if day in e["date"]:
                return e["o"][e["date"].index(day)] / t["e_in"]
            return self.ratio(t, day)
        s = self.data[t["sym"]]
        if day in s["date"]:
            return s["o"][s["date"].index(day)] / t["px"]
        return self.ratio(t, day)

    def sim3(self, idle_fn=None, cap_days=None, cap_n=2, use_etf=True, rcap=None, daycap=None, no2x=(), sell_days=None, cap_rules=None, trim=None, strong=None):
        """idle_fn(前の日) → "QQQ" | "BTAL" | "PSQ" | None。rcap=(ルール名の組, 数)。daycap=1日に新しく買う数。no2x=2倍ETFを使わないルール名。
        cap_n=0 なら cap_days の合図の日は買わない。sell_days: その日の寄り付きで持っている株を全部売る（2026-12-12 臨機応変の確かめ）。
        strong=(合図の日の集合, RSの下限): その合図の日は、87銘柄の候補は強さの条件（strong_ok: 150日線が20取引日前より上でRS≧下限）を満たすものだけ買う
        （案キ、2026-12-13 ユーザーの指示「検証して」。テーマの外の候補はそのまま）"""
        SLOTS, GCAP = tr.SLOTS, tr.GCAP
        cal = sorted({d for s in self.data.values() for d in s["date"] if d >= self.recs[0]["trade_date"]})
        rec_by = {r["trade_date"]: r for r in self.recs}
        px = {}

        def idx(sym):
            if sym not in px:
                g = self.get(sym)
                px[sym] = (g, {d: i for i, d in enumerate(g["date"])}) if g else (None, {})
            return px[sym]
        cash, pos, done, curve, capped, skipped = self.cap0, [], [], [], [], []
        cur = idle_fn(cal[0]) if idle_fn else None   # 始めの日の引けで置く（始めの手数料は数えない。R2.sim と同じ）
        switches = 0
        for di, day in enumerate(cal):
            if di and cur and cash > 0:   # 前の日の引け→寄り付き
                g, gi = idx(cur)
                if g and day in gi and gi[day] > 0:
                    cash *= g["o"][gi[day]] / g["c"][gi[day] - 1]
            for p in sorted(pos, key=lambda p: p["sym"]):
                if p["exit_date"] == day and not p["why"].startswith("保有中"):
                    cash += p["amt"] * (1 + p["ret"] + 2 * COST) * (1 - COST)
                    pos.remove(p)
                    done.append(p)
            if trim and di and day in trim[0] and len(pos) > trim[1]:   # 案エ（2026-12-12）: 前の日の引けで含み損の大きい順に、寄り付きで売って trim[1] 銘柄まで減らす
                for p in sorted(pos, key=lambda p: (self.ratio(p, cal[di - 1]), p["sym"]))[:len(pos) - trim[1]]:
                    v = self.open_ratio(p, day)
                    cash += p["amt"] * v * (1 - COST)
                    done.append({**p, "exit_date": day, "why": "守りで減らした", "ret": v - 1 - 2 * COST})
                    pos.remove(p)
            if sell_days and day in sell_days and pos:   # 守りの合図が始まった翌朝の寄り付きで全部売る
                for p in sorted(pos, key=lambda p: p["sym"]):
                    v = self.open_ratio(p, day)
                    cash += p["amt"] * v * (1 - COST)
                    done.append({**p, "exit_date": day, "why": "守りで売った", "ret": v - 1 - 2 * COST})
                pos = []
            prev = cal[di - 1] if di else None
            new_n = 0
            for back in cal[max(0, di - tr.ts.C_LIMIT_DAYS):di]:
                r = rec_by.get(back)
                if not r:
                    continue
                for c in self.sigs(r):
                    if len(pos) >= SLOTS or any(p["sym"] == c["sym"] for p in pos):
                        continue
                    rule = tr.rule_of(c["kind"])
                    t = self.plan(r, c, use_etf and rule not in no2x)
                    if not t or t["buy"] != day:
                        continue
                    g_ = self.ind.get(c["sym"])
                    if g_ and sum(1 for p in pos if self.ind.get(p["sym"]) == g_) >= GCAP:
                        continue
                    # cap_rules: 守りの日に止めるルールを絞る（例 順張りの ("ミネルヴィニ", "新高値V2", "ワインスタイン")。2026-12-12「全て検証して」案イ）
                    if cap_days and r["trade_date"] in cap_days and len(pos) >= cap_n and (cap_rules is None or rule in cap_rules):
                        capped.append((r["trade_date"], day, c["sym"], t["rule"], "守りの日"))
                        continue
                    if strong and r["trade_date"] in strong[0] and not self.strong_ok(c, r["trade_date"], strong[1]):
                        skipped.append((r["trade_date"], day, c["sym"], t["rule"], "強さの条件"))
                        continue
                    if rcap and t["rule"] in rcap[0] and sum(1 for p in pos if p["rule"] in rcap[0]) >= rcap[1]:
                        skipped.append((r["trade_date"], day, c["sym"], t["rule"], "急落の底の数"))
                        continue
                    if daycap and new_n >= daycap:
                        skipped.append((r["trade_date"], day, c["sym"], t["rule"], "1日の数"))
                        continue
                    eq = cash + sum(p["amt"] * self.ratio(p, prev) for p in pos)
                    amt = min(eq / SLOTS, cash)
                    if amt <= 1:
                        continue
                    cash -= amt
                    if cur:
                        cash -= min(cash, amt * COST)   # 置いていたETFを売る手数料
                    pos.append({**t, "amt": amt * (1 - COST)})
                    new_n += 1
            if di and cur and cash > 0:   # 寄り付き→引け
                g, gi = idx(cur)
                if g and day in gi:
                    cash *= g["c"][gi[day]] / g["o"][gi[day]]
            if idle_fn:   # 引けで次の日の置き場所を決める
                nxt = idle_fn(day)
                if nxt != cur:
                    cash *= (1 - COST) ** ((cur is not None) + (nxt is not None))
                    cur, switches = nxt, switches + 1
            curve.append((day, cash + sum(p["amt"] * self.ratio(p, day) for p in pos)))
        peak, mdd = 0, 0
        for _, v in curve:
            peak = max(peak, v)
            mdd = max(mdd, 1 - v / peak)
        return {"final": curve[-1][1] if curve else self.cap0, "mdd": mdd, "done": done, "open": pos, "curve": curve,
                "capped": capped, "skipped": skipped, "switches": switches}


def build_forms(rp, get, earn):
    why, vix_on, e_on, _, seas = rd.defense_days(get, earn)
    v60 = set(why)
    q = get("QQQ")
    dsets, dcnt, ddays = dist_days(q, ns=(5,))
    dsI, dcI, ddI = dist_days(get("^IXIC"), ns=(4, 5, 6, 7))   # オニールの元の数え方（ナスダック総合指数の出来高）
    qc, qd = q["c"], q["date"]
    q200 = {qd[i]: qc[i] > sum(qc[i - 199:i + 1]) / 200 for i in range(199, len(qc))}
    F = [
        ("今のルール", {}),
        ("＋待っている現金をQQQに置く", {"idle_fn": lambda d: "QQQ"}),
        ("＋QQQ＋守り（V60d10e20）の日は保有2銘柄まで", {"idle_fn": lambda d: "QQQ", "cap_days": v60}),
        ("案1 ＋守り（V60d10e20）は保有2銘柄まで＋待っている現金はQQQ、守りの日はBTAL", {"idle_fn": lambda d: "BTAL" if d in v60 else "QQQ", "cap_days": v60}),
        ("案1（QQQなし）＋守りは保有2銘柄まで＋守りの日だけ待っている現金をBTAL", {"idle_fn": lambda d: "BTAL" if d in v60 else None, "cap_days": v60}),
        ("案1（保有の上限なし）＋待っている現金はQQQ、守りの日はBTAL", {"idle_fn": lambda d: "BTAL" if d in v60 else "QQQ"}),
        ("案2 ＋待っている現金はQQQが200日線の上ならQQQ、下ならBTAL", {"idle_fn": lambda d: "QQQ" if q200.get(d) else "BTAL"}),
        ("（参考）待っている現金は200日線の上だけQQQ、下は現金", {"idle_fn": lambda d: "QQQ" if q200.get(d) else None}),
        ("案3 ＋ディストリビューション・デー（ナスダック総合指数）5回以上の日は保有2銘柄まで", {"cap_days": dsI[5]}),
        ("案3の近く: 4回以上", {"cap_days": dsI[4]}),
        ("案3の近く: 6回以上", {"cap_days": dsI[6]}),
        ("案3の近く: 7回以上", {"cap_days": dsI[7]}),
        ("案3（QQQの出来高で数える）5回以上", {"cap_days": dsets[5]}),
        ("案A ＋急落の底は同時に1銘柄まで", {"rcap": (("急落の底",), 1)}),
        ("案A ＋急落の底は同時に2銘柄まで", {"rcap": (("急落の底",), 2)}),
        ("案A ＋急落の底は2倍ETFを使わない", {"no2x": ("急落の底",)}),
        ("案B ＋1日に新しく買うのは2銘柄まで", {"daycap": 2}),
        ("案B ＋1日に新しく買うのは1銘柄まで", {"daycap": 1}),
    ]
    info = {"v60": v60, "vix_on": vix_on, "e_on": e_on, "dsets": dsets, "dcnt": dcnt, "ddays": ddays, "dsI": dsI, "dcI": dcI, "ddI": ddI,
            "q200": q200, "qlast": qd[-1]}
    return F, info


def run(rec_dir, start_from, capital, get, earn, also=()):
    allr = tr.load_records(rec_dir)
    R3.GET = staticmethod(get)
    rp = R3(allr, capital)
    F, info = build_forms(rp, get, earn)
    cal = rp.spy["date"]
    starts = [d for d in cal if d >= start_from]
    rows = []
    for x in list(also) + starts:
        if x not in cal:
            continue
        sig = cal[cal.index(x) - 1]
        rp.recs = [r for r in allr if r["trade_date"] >= sig]
        if not rp.recs:
            continue
        rows.append({"start": x, "sig": sig, "extra": x in also, "res": {nm: rp.sim3(**kw) for nm, kw in F}})
    return rp, F, info, rows


def pct(x):
    return f"{x * 100:+.1f}%"


def report(rp, F, info, rows, capital):
    L = []
    w = L.append
    main_rows = [r for r in rows if not r["extra"]]
    base = F[0][0]
    w(f"# 11月の下げで利益を出した投資家の手法から作った改善案を、毎朝の記録の候補で確かめる（株価は {rp.last} の引けまで）\n")
    w("計算は週次レビューの節6（`tools/theme_replay.py`）と `tools/replay_defense.py` と同じ: 著者の判定は使わず、毎朝の記録の合図（パターンA）を、"
      "4銘柄の枠・1銘柄＝前の日の引けの資金÷4・同じ業種2銘柄まで・記録の買う順番どおりに売買する。損切り15%、ルールの手じまい、急落の底の指値、"
      f"2倍ETFは案1。片道0.1%。資金 {capital:,.0f}ドル。`tools/replay_ideas.py`。\n")
    w("- 開始日 X ＝ X の朝（日本時間）のレポートから従う（X の前の取引日の合図から使う）。")
    w(f"- 開始日は {main_rows[0]['start']}〜{main_rows[-1]['start']} の全部の取引日（{len(main_rows)}通り）。")
    w("- 案4（アンカードVWAPの押し目）は毎朝の記録に合図がないので、ここにはない。\n")
    v60 = sorted(d for d in info["v60"] if d >= "2026-09-15")
    w("## この期間の合図の日\n")
    for d, sz in info["e_on"]:
        if d >= "2026-09-15":
            w(f"- 守り（V60d10e20）の大手4社の決算: {d}（平均 {sum(r[2] for r in sz) / len(sz) * 100:+.1f}%）→ 20取引日")
    for d in info["vix_on"]:
        if d >= "2026-09-15":
            w(f"- 守り（V60d10e20）のVIXの急上昇: {d} → 10取引日")
    w(f"- 守り（V60d10e20）の日: {len(v60)}取引日" + (f"（{v60[0]}〜{v60[-1]}）" if v60 else ""))
    for lab, ddk, dsk, ns in (("ナスダック総合指数", "ddI", "dsI", (4, 5, 6, 7)), ("QQQ", "ddays", "dsets", (5,))):
        dd = sorted(d for d in info[ddk] if d >= "2026-09-15")
        w(f"- ディストリビューション・デー（{lab}の出来高、2026-09-15〜）: {len(dd)}日（" + "・".join(d[5:] for d in dd) + "）")
        for n in ns:
            s = sorted(d for d in info[dsk][n] if d >= "2026-09-15")
            w(f"  - {n}回以上の日: {len(s)}取引日" + (f"（{s[0]}〜{s[-1]}。続いていない日もある）" if s else ""))
    b200 = sorted(d for d, v in info["q200"].items() if d >= "2026-09-15" and not v)
    w(f"- QQQの終値が200日線の下の日: {len(b200)}取引日" + (f"（{b200[0]}〜{b200[-1]}）" if b200 else ""))
    w(f"- QQQの株価の最終日: {info['qlast']}\n")

    w(f"## 開始日{len(main_rows)}通りのまとめ\n")
    w("| 形 | 平均の損益 | 中央値 | 最も悪い | 最も良い | 利益の開始日 | 今のルールより良い開始日 | 最大下落率の平均 | 最大下落率の最悪 |")
    w("|---|---|---|---|---|---|---|---|---|")
    for nm, _ in F:
        rs = [r["res"][nm]["final"] / capital - 1 for r in main_rows]
        bs = [r["res"][base]["final"] / capital - 1 for r in main_rows]
        md = [r["res"][nm]["mdd"] for r in main_rows]
        better = sum(1 for a, b in zip(rs, bs) if a > b + 1e-9)
        w(f"| {nm} | {pct(st.mean(rs))} | {pct(st.median(rs))} | {pct(min(rs))} | {pct(max(rs))} | {sum(1 for x in rs if x > 0)}/{len(rs)} | "
          f"{better}/{len(rs)} | {st.mean(md) * 100:.1f}% | {max(md) * 100:.1f}% |")
    w("")
    ex = [r for r in rows if r["extra"]]
    for r in ex:
        w(f"## 参考: {r['start']} から（{r['sig']} の引けの合図から）\n")
        w("| 形 | 最終の資金 | 損益 | 最大下落率 | 売った売買 | 持っている | 見送った買い（延べの回数。指値の3日間は毎日数える） | 待っている現金の置き場所の切り替え |")
        w("|---|---|---|---|---|---|---|---|")
        for nm, _ in F:
            x = r["res"][nm]
            w(f"| {nm} | {x['final']:,.0f} | {pct(x['final'] / capital - 1)} | {x['mdd'] * 100:.1f}% | {len(x['done'])} | {len(x['open'])} | "
              f"{len(x['capped']) + len(x['skipped'])} | {x['switches']} |")
        w("")
    w("## 開始日ごとの損益\n")
    short = ["今", "QQQ", "QQQ守", "案1", "案1現", "案1上なし", "案2", "200現", "D5", "D4", "D6", "D7", "DQ5", "A1", "A2", "A2x", "B2", "B1"]
    w("列: " + "・".join(f"{s}＝{nm}" for s, (nm, _) in zip(short, F)) + "\n")
    w("| 開始日 | " + " | ".join(short) + " |")
    w("|---|" + "---|" * len(short))
    for r in main_rows:
        w(f"| {r['start']} | " + " | ".join(pct(r["res"][nm]["final"] / capital - 1) for nm, _ in F) + " |")
    w("")
    w("- 数値の事実だけで、Claudeによる個別銘柄の売買判断ではない。")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--from", dest="start_from", default="2026-11-02")
    ap.add_argument("--also", nargs="*", default=["2026-10-02"])
    ap.add_argument("--capital", type=float, default=12000)
    ap.add_argument("--out")
    ap.add_argument("--cache", action="store_true")
    a = ap.parse_args()
    get = rd.cache_daily if a.cache else rd.cached_or_yahoo
    earn, _ = rd.big4_earnings("2026-07-01", fetch=not a.cache)
    rp, F, info, rows = run(a.dir, a.start_from, a.capital, get, earn, a.also)
    text = report(rp, F, info, rows, a.capital)
    if a.out:
        open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
