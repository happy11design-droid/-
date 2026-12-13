#!/usr/bin/env python3
"""下げの合図の日だけ守りに切り替える形（臨機応変）を、毎朝の記録の候補で今のルールと並べる
（2026-12-12 ユーザーの指示「検証の中で年間を通して行っているようですが、下げているこのタイミングだけで採用しないと意味がない。
上げ相場では普通にあがるのだから。臨機応変に対応できるように検証して欲しい」）。

合図（どれもその日の引けで分かる値。backtest_retest.py の SKIPSET と同じ計算）:
  V60d10e20 VIXの急上昇か大手4社の決算 / sox50dn SOXが下向きの50日線の下 / qqq50dn QQQが下向きの50日線の下 /
  sox200dn SOXが200日線の下で50日線も下向き / sox15h SOXが60日の高値から15%以上下 / vix25 VIXが25以上
守り方（合図の日だけ。ほかの日は今のルールのまま）:
  保有2銘柄まで＋現金はBTAL / 買わない＋現金はBTAL / 買わない＋始まった翌朝に全部売る＋現金はBTAL /
  買わない＋現金はPSQ（ナスダック100の逆） / 買わない＋全部売る＋PSQ / 保有2銘柄まで
計算は tools/replay_ideas.py（週次レビューの節6と同じ再現）。著者の判定は使わない。株価は Yahoo、取れなければバックテストのデータ。
どのセッションでも:
  git fetch origin claude/ecstatic-tesla-660dhs && mkdir -p /tmp/rec && git archive FETCH_HEAD テーマ監視 | tar -x -C /tmp/rec
  python3 tools/backtest_cache.py restore
  python3 tools/replay_regime.py /tmp/rec/テーマ監視 --out /tmp/regime.md [--cache] [--set ai|trim|late|strong]   # ai: 案ア・案イ、trim: 案エ、late: 案オ・案カ、strong: 案キ
数値の事実だけで、Claudeの売買判断は含まない。
"""
import argparse
import os
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_defense as rd   # noqa: E402
import replay_ideas as ri     # noqa: E402
import theme_replay as tr     # noqa: E402

DS = [("V60d10e20", "VIXの急上昇か大手4社の決算（V60d10e20）"), ("sox50dn", "SOXが下向きの50日線の下"), ("qqq50dn", "QQQが下向きの50日線の下"),
      ("sox200dn", "SOXが200日線の下で50日線も下向き"), ("sox15h", "SOXが60日の高値から15%以上下"), ("vix25", "VIXが25以上")]
ACTS = [("保有2銘柄まで＋現金はBTAL", "cap2", "BTAL", False), ("買わない＋現金はBTAL", "skip", "BTAL", False),
        ("買わない＋始まった翌朝に全部売る＋現金はBTAL", "skip", "BTAL", True), ("買わない＋現金はPSQ", "skip", "PSQ", False),
        ("買わない＋全部売る＋現金はPSQ", "skip", "PSQ", True), ("保有2銘柄まで", "cap2", None, False)]


def ma(c, k, n):
    return sum(c[k - n + 1:k + 1]) / n if k >= n - 1 else None


def flags(get, earn):
    why, *_ = rd.defense_days(get, earn)
    out = {"V60d10e20": set(why)}
    sx, qq, vx = get("^SOX"), get("QQQ"), get("^VIX")
    sc, sd = sx["c"], sx["date"]
    out["sox50dn"] = {sd[k] for k in range(60, len(sc)) if sc[k] < ma(sc, k, 50) < ma(sc, k - 10, 50)}
    out["sox200dn"] = {sd[k] for k in range(210, len(sc)) if sc[k] < ma(sc, k, 200) and ma(sc, k, 50) < sum(sc[k - 59:k - 9]) / 50}
    out["sox15h"] = {sd[k] for k in range(60, len(sc)) if sc[k] / max(sc[k - 59:k + 1]) - 1 <= -0.15}
    qc, qd = qq["c"], qq["date"]
    out["qqq50dn"] = {qd[k] for k in range(60, len(qc)) if qc[k] < ma(qc, k, 50) < ma(qc, k - 10, 50)}
    out["vix25"] = {d for d, c in zip(vx["date"], vx["c"]) if c >= 25}
    cal = qd
    starts = {nm: {cal[k + 1] for k in range(1, len(cal) - 1) if cal[k] in fs and cal[k - 1] not in fs} for nm, fs in out.items()}
    return out, starts


def forms(fl, st_):
    F = [("今のルール", {})]
    for nm, lab in DS:
        fs = fl[nm]
        for alab, how, idle, sell in ACTS:
            kw = {"cap_days": fs, "cap_n": 2 if how == "cap2" else 0}
            if idle:
                kw["idle_fn"] = (lambda fs_, sym_: (lambda d: sym_ if d in fs_ else None))(fs, idle)
            if sell:
                kw["sell_days"] = st_[nm]
            F.append((f"{lab}: {alab}", kw))
    return F


# 2026-12-12 ユーザーの指示「全て検証して」（案ア・案イ）:
#   案ア 2つの合図が重なった日だけ守る（上げの途中の空振りを減らす）。組は前もって決めた6つ（4つの合図の組み合わせ全部）
#   案イ 合図の日は順張り（ミネルヴィニ・新高値V2・ワインスタイン）だけ買わない（押し目・急落の底は買う）
PAIRS = [("V60d10e20", "sox50dn"), ("V60d10e20", "qqq50dn"), ("V60d10e20", "sox200dn"), ("sox50dn", "qqq50dn"), ("sox50dn", "sox200dn"), ("qqq50dn", "sox200dn")]
SHORT = {"V60d10e20": "VIXの急上昇か決算", "sox50dn": "SOXの50日線", "qqq50dn": "QQQの50日線", "sox200dn": "SOXの200日線", "sox15h": "SOXの−15%", "vix25": "VIX25以上"}
ACTS_A = [("保有2銘柄まで", "cap2", None, False), ("保有2銘柄まで＋現金はBTAL", "cap2", "BTAL", False), ("買わない＋現金はBTAL", "skip", "BTAL", False),
          ("買わない＋始まった翌朝に全部売る＋現金はBTAL", "skip", "BTAL", True), ("買わない＋全部売る＋現金はPSQ", "skip", "PSQ", True)]
MOM = ("ミネルヴィニ", "新高値V2", "ワインスタイン")


def add_pairs(fl, cal):
    for a_, b_ in PAIRS:
        fl[f"{a_}_{b_}"] = fl[a_] & fl[b_]
    return {nm: {cal[k + 1] for k in range(1, len(cal) - 1) if cal[k] in fs and cal[k - 1] not in fs} for nm, fs in fl.items()}


def forms_ai(fl, st_):
    F = [("今のルール", {}), ("（参考）VIXの急上昇か大手4社の決算（V60d10e20）: 保有2銘柄まで", {"cap_days": fl["V60d10e20"], "cap_n": 2})]
    for a_, b_ in PAIRS:
        nm = f"{a_}_{b_}"
        fs = fl[nm]
        for alab, how, idle, sell in ACTS_A:
            kw = {"cap_days": fs, "cap_n": 2 if how == "cap2" else 0}
            if idle:
                kw["idle_fn"] = (lambda fs_, sym_: (lambda d: sym_ if d in fs_ else None))(fs, idle)
            if sell:
                kw["sell_days"] = st_[nm]
            F.append((f"案ア {SHORT[a_]}＆{SHORT[b_]}（{nm}）: {alab}", kw))
    for nm, lab in DS + [(f"{a_}_{b_}", f"{SHORT[a_]}＆{SHORT[b_]}") for a_, b_ in PAIRS]:
        fs = fl[nm]
        F.append((f"案イ {lab}（{nm}）: 順張りだけ買わない", {"cap_days": fs, "cap_n": 0, "cap_rules": MOM}))
        if "_" not in nm:
            F.append((f"案イ {lab}（{nm}）: 順張りだけ買わない＋現金はBTAL",
                      {"cap_days": fs, "cap_n": 0, "cap_rules": MOM, "idle_fn": (lambda fs_: (lambda d: "BTAL" if d in fs_ else None))(fs)}))
    return F


# 2026-12-12 ユーザーの指示「検証して」（案エ）: 守りの合図が始まった翌朝の寄り付きで、含み損の大きい順に売って保有を N 銘柄まで減らす
#   （今の「保有2銘柄まで」は新しく買わないだけで、持っている株は売らない）。合図は前もって決めた4つ
TRIM_D = [("V60d10e20", "VIXの急上昇か大手4社の決算（V60d10e20）"), ("V60d10e20_sox200dn", "VIXの急上昇か決算＆SOXの200日線"),
          ("sox200dn", "SOXが200日線の下で50日線も下向き"), ("qqq50dn", "QQQが下向きの50日線の下")]


def forms_trim(fl, st_):
    F = [("今のルール", {}), ("（参考）VIXの急上昇か大手4社の決算（V60d10e20）: 保有2銘柄まで（減らさない）", {"cap_days": fl["V60d10e20"], "cap_n": 2})]
    for nm, lab in TRIM_D:
        fs = fl[nm]
        for n_ in (2, 3, 1):
            F.append((f"案エ {lab}: 始まった翌朝に{n_}銘柄まで減らす＋保有{n_}銘柄まで", {"cap_days": fs, "cap_n": n_, "trim": (st_[nm], n_)}))
        F.append((f"案エ {lab}: 始まった翌朝に2銘柄まで減らす＋保有2銘柄まで＋現金はBTAL",
                  {"cap_days": fs, "cap_n": 2, "trim": (st_[nm], 2), "idle_fn": (lambda fs_: (lambda d: "BTAL" if d in fs_ else None))(fs)}))
    return F


# 2026-12-12 ユーザーの指示「両方検証して」（案オ・案カ）:
#   案オ 下げが続いたときだけ減らす: 合図が始まった日 s から5取引日後（s+5）も合図が続き、QQQの終値が s の終値より下なら、s+6 の寄り付きで減らす
#   案カ 減らした後は、合図が終わるまで新しく買わない（減らして空いた枠で、下げの途中にまた買わない）
LATE_D = [("V60d10e20", "VIXの急上昇か大手4社の決算（V60d10e20）"), ("V60d10e20_sox200dn", "VIXの急上昇か決算＆SOXの200日線")]


def late_starts(fl, cal, qc):
    return {nm: {cal[k + 6] for k in range(1, len(cal) - 6) if cal[k] in fs and cal[k - 1] not in fs and cal[k + 5] in fs and qc[cal[k + 5]] < qc[cal[k]]}
            for nm, fs in fl.items()}


def forms_late(fl, st_, lt_):
    v = fl["V60d10e20"]
    F = [("今のルール", {}), ("（参考）VIXの急上昇か大手4社の決算（V60d10e20）: 保有2銘柄まで（減らさない）", {"cap_days": v, "cap_n": 2}),
         ("（参考・案エ）VIXの急上昇か大手4社の決算（V60d10e20）: 始まった翌朝に2銘柄まで減らす＋保有2銘柄まで", {"cap_days": v, "cap_n": 2, "trim": (st_["V60d10e20"], 2)}),
         ("（参考・案エ）VIXの急上昇か大手4社の決算（V60d10e20）: 始まった翌朝に1銘柄まで減らす＋保有1銘柄まで", {"cap_days": v, "cap_n": 1, "trim": (st_["V60d10e20"], 1)})]
    for nm, lab in LATE_D:
        fs = fl[nm]
        btal = (lambda fs_: (lambda d: "BTAL" if d in fs_ else None))(fs)
        for n_ in (1, 2):
            F.append((f"案オ {lab}: 5取引日続きQQQが下なら{n_}銘柄まで減らす＋保有{n_}銘柄まで", {"cap_days": fs, "cap_n": n_, "trim": (lt_[nm], n_)}))
        for n_ in (1, 2):
            F.append((f"案カ {lab}: 始まった翌朝に{n_}銘柄まで減らす＋買わない", {"cap_days": fs, "cap_n": 0, "trim": (st_[nm], n_)}))
        F.append((f"案カ {lab}: 始まった翌朝に2銘柄まで減らす＋買わない＋現金はBTAL", {"cap_days": fs, "cap_n": 0, "trim": (st_[nm], 2), "idle_fn": btal}))
        F.append((f"案オ＋案カ {lab}: 5取引日続きQQQが下なら2銘柄まで減らす＋買わない", {"cap_days": fs, "cap_n": 0, "trim": (lt_[nm], 2)}))
    return F


# 2026-12-13 ユーザーの指示「検証して」（案キ）: 守りの合図（V60d10e20）の日は、「保有2銘柄まで」の代わりに強い候補だけ買う。
#   強い候補＝合図の日に150日線が20取引日前より上で、RS≧90（87銘柄の候補だけに当てる。テーマの外の候補はそのまま）。
#   保有の上限はそのまま（4銘柄）と、保有3銘柄まで。参考に、強い候補だけ＋保有2銘柄まで、保有3銘柄まで（強さの条件なし）
def forms_strong(fl):
    v = fl["V60d10e20"]
    lab = "VIXの急上昇か大手4社の決算（V60d10e20）"
    sg = (v, 90)
    return [("今のルール", {}),
            (f"（参考）{lab}: 保有2銘柄まで", {"cap_days": v, "cap_n": 2}),
            (f"（参考）{lab}: 保有3銘柄まで", {"cap_days": v, "cap_n": 3}),
            (f"案キ① {lab}: 強い候補だけ買う（保有4銘柄まで）", {"strong": sg}),
            (f"案キ② {lab}: 強い候補だけ買う＋保有3銘柄まで", {"strong": sg, "cap_days": v, "cap_n": 3}),
            (f"（参考）{lab}: 強い候補だけ買う＋保有2銘柄まで", {"strong": sg, "cap_days": v, "cap_n": 2})]


# 2026-12-13 ユーザーの指示「検証して」: 「強い候補だけ＋保有2銘柄まで」のRSの線を80・85・90・95に変えても同じように良くなるか（2015年以降の確かめと同じ形）
def forms_strongrs(fl):
    v = fl["V60d10e20"]
    lab = "VIXの急上昇か大手4社の決算（V60d10e20）"
    F = [("今のルール", {}), (f"（参考）{lab}: 保有2銘柄まで", {"cap_days": v, "cap_n": 2})]
    for n_ in (90, 80, 85, 95):
        F.append((f"{lab}: 強い候補（RS≧{n_}）だけ買う＋保有2銘柄まで", {"strong": (v, n_), "cap_days": v, "cap_n": 2}))
    return F


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--from", dest="lo", default="2026-11-02")
    ap.add_argument("--also", default="2026-10-02")
    ap.add_argument("--capital", type=float, default=12000)
    ap.add_argument("--out")
    ap.add_argument("--cache", action="store_true")
    ap.add_argument("--set", default="regime", choices=["regime", "ai", "trim", "late", "strong", "strongrs"],
                    help="regime: 合図6つ×守り方6つ / ai: 案ア（重なる合図）・案イ（順張りだけ止める） / trim: 案エ（保有を減らす） / late: 案オ（下げが続いたら減らす）・案カ（減らして買わない） / strong: 案キ（合図の日は強い候補だけ買う） / strongrs: 強い候補だけ＋保有2銘柄までのRSの線80〜95")
    a = ap.parse_args()
    get = rd.cache_daily if a.cache else rd.cached_or_yahoo
    memo = {}

    def g(sym, _g=get):
        if sym not in memo:
            memo[sym] = _g(sym)
        return memo[sym]
    earn, _ = rd.big4_earnings("2026-07-01", fetch=not a.cache)
    allr = tr.load_records(a.dir)
    ri.R3.GET = staticmethod(g)
    rp = ri.R3(allr, a.capital)
    fl, st_ = flags(g, earn)
    lt_ = {}
    if a.set in ("ai", "trim", "late"):
        st_ = add_pairs(fl, g("QQQ")["date"])
        if a.set == "late":
            q_ = g("QQQ")
            lt_ = late_starts(fl, q_["date"], dict(zip(q_["date"], q_["c"])))
        F = forms_ai(fl, st_) if a.set == "ai" else forms_trim(fl, st_) if a.set == "trim" else forms_late(fl, st_, lt_)
    elif a.set in ("strong", "strongrs"):
        F = forms_strong(fl) if a.set == "strong" else forms_strongrs(fl)
    else:
        F = forms(fl, st_)
    cal = rp.spy["date"]
    starts = [d for d in cal if d >= a.lo]
    rows = []
    for x in [a.also] + starts:
        sig = cal[cal.index(x) - 1]
        rp.recs = [r for r in allr if r["trade_date"] >= sig]
        if rp.recs:
            rows.append((x, {nm: rp.sim3(**kw) for nm, kw in F}))
    main_rows = [r for r in rows if r[0] != a.also]
    also = next((r for r in rows if r[0] == a.also), None)
    cap = a.capital
    L = []
    w = L.append
    w(f"# 下げの合図の日だけ守りに切り替える形を、毎朝の記録の候補で確かめる（株価は {rp.last} の引けまで）\n" if a.set == "regime" else
      f"# 案ア（2つの合図が重なった日だけ守る）・案イ（合図の日は順張りだけ止める）を、毎朝の記録の候補で確かめる（株価は {rp.last} の引けまで）\n" if a.set == "ai" else
      f"# 案エ（守りの合図が始まった翌朝に保有を減らす）を、毎朝の記録の候補で確かめる（株価は {rp.last} の引けまで）\n" if a.set == "trim" else
      f"# 案キ（守りの合図の日は強い候補だけ買う）を、毎朝の記録の候補で確かめる（株価は {rp.last} の引けまで）\n" if a.set == "strong" else
      f"# 強い候補だけ＋保有2銘柄までの、強い候補のRSの線を変えて毎朝の記録の候補で確かめる（株価は {rp.last} の引けまで）\n" if a.set == "strongrs" else
      f"# 案オ（下げが続いたときだけ減らす）・案カ（減らした後は合図が終わるまで買わない）を、毎朝の記録の候補で確かめる（株価は {rp.last} の引けまで）\n")
    w("計算は `tools/replay_ideas.py`（週次レビューの節6と同じ再現、著者の判定は使わない、2倍ETFは案1、片道0.1%）。合図の日だけ守り、ほかの日は今のルールのまま。"
      f"開始日 X ＝ X の朝のレポートから従う。開始日は {main_rows[0][0]}〜{main_rows[-1][0]} の{len(main_rows)}通りと、参考に {a.also}。`tools/replay_regime.py`。\n")
    w("## この期間の合図の日\n")
    for nm, lab in (DS + [(f"{a_}_{b_}", f"{SHORT[a_]}＆{SHORT[b_]}") for a_, b_ in PAIRS] if a.set == "ai" else TRIM_D if a.set == "trim" else LATE_D if a.set in ("late", "strong", "strongrs") else DS):
        if a.set in ("strong", "strongrs") and nm != "V60d10e20":
            continue
        d_ = sorted(d for d in fl[nm] if d >= "2026-09-15")
        s_ = sorted(d for d in st_[nm] if d >= "2026-09-15")
        w(f"- {lab}: {len(d_)}取引日" + (f"（{d_[0]}〜{d_[-1]}）" if d_ else "") + (("、減らす日（合図が始まった翌朝）: " if a.set in ("trim", "late") else "、全部売る日（合図が始まった翌朝）: ") + "・".join(s_) if s_ and a.set not in ("strong", "strongrs") else "")
          + (("、案オの減らす日（5取引日続きQQQが下）: " + ("・".join(sorted(d for d in lt_[nm] if d >= "2026-09-15")) or "なし")) if a.set == "late" else ""))
    if a.set == "strongrs":   # 合図の日の候補（パターンA）のうち、RSの線ごとの強い候補の数
        v = fl["V60d10e20"]
        L_ = [(r["trade_date"], c) for r in allr if r["trade_date"] in v and r["trade_date"] >= "2026-09-15" for c in rp.sigs(r)]
        w(f"\n- 合図の日の候補（パターンA、延べ {len(L_)}件）のうち強い候補（150日線が上向きでRSが線以上。テーマの外の候補は条件なしで数える）: "
          + "、".join(f"RS≧{n_} {sum(1 for d, c in L_ if rp.strong_ok(c, d, n_))}件" for n_ in (80, 85, 90, 95)))
    if a.set == "strong":   # 合図の日の候補（パターンA）と強さの条件
        v = fl["V60d10e20"]
        L_ = [(r["trade_date"], c) for r in allr if r["trade_date"] in v and r["trade_date"] >= "2026-09-15" for c in rp.sigs(r)]
        ok_ = [(d, c) for d, c in L_ if rp.strong_ok(c, d, 90)]
        w(f"\n### 合図の日の候補（パターンA、延べ {len(L_)}件）のうち強い候補（150日線が上向きでRS≧90。テーマの外の候補は条件なしで数える）: {len(ok_)}件\n")
        w("| 合図の日 | 銘柄 | 合図 | RS | 強い候補 |")
        w("|---|---|---|---|---|")
        for d, c in L_:
            w(f"| {d} | {c['sym']}{'' if c['sym'] in rp.group else '（テーマの外）'} | {tr.rule_of(c['kind'])} | {c.get('rs') or 0:.0f} | {'○' if rp.strong_ok(c, d, 90) else ''} |")
    w("\n## 結果\n")
    w(f"| 合図 | 守り方 | {len(main_rows)}通りの平均 | 最も悪い | 最も良い | 今のルールより良い開始日 | 最大下落率の最悪 | {a.also} から（最大下落率） |")
    w("|---|---|---|---|---|---|---|---|")
    base = F[0][0]
    for nm, _ in F:
        rs = [r[1][nm]["final"] / cap - 1 for r in main_rows]
        bs = [r[1][base]["final"] / cap - 1 for r in main_rows]
        md = [r[1][nm]["mdd"] for r in main_rows]
        lab, _, act = nm.partition(": ")
        x = also[1][nm] if also else None
        w(f"| {lab} | {act or '―'} | {st.mean(rs) * 100:+.1f}% | {min(rs) * 100:+.1f}% | {max(rs) * 100:+.1f}% | "
          f"{sum(1 for p, q in zip(rs, bs) if p > q + 1e-9)}/{len(rs)} | {max(md) * 100:.1f}% | "
          + (f"{(x['final'] / cap - 1) * 100:+.1f}%（{x['mdd'] * 100:.1f}%）" if x else "—") + " |")
    w("\n- 数値の事実だけで、Claudeによる個別銘柄の売買判断ではない。")
    text = "\n".join(L) + "\n"
    if a.out:
        open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
