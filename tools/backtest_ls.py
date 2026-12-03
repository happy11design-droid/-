#!/usr/bin/env python3
"""買いと空売りを同時に持つ形（RSの上位を買い・下位を空売り）と、毎日買いか空売りかを決める1日スイング（2026-12-03 ユーザーの指示）

ユーザーの指示: 「1と2を検証して」（1＝空売りと買いを両方保有する形、2＝その日その日の株価で臨機応変に変える形。
「3のデイトレードは私の間違いです。どちらかというと1日単位のスイングトレードの意味です」）

使い方（tools/backtest_retest.py の --stage ls から呼ぶ。株価は restore したバックテストのデータ）:
  2015年〜: python3 tools/backtest_retest.py run --stage ls [--watch87]
  1999〜2012年: BT_START=1999-11-01 BT_LIQ_DOLLAR=1 python3 tools/backtest_retest.py run --stage ls --cache ~/.cache/stock_backtest/long/era1999
  環境変数 BT_LS_OUT（書き出すファイル）、BT_LS_LO・BT_LS_HI（期間）

計算のしかた（共通）:
- 判断はその日の引け（その日までの株価だけ）。売買は次の日の寄り付き。損益は寄り付き→次の寄り付き（1日持つ）で数える
- 片道0.1%（同じ向きで持ち続ける銘柄はかからない）、空売りの貸株料 年1%、買いに使っていない資金は短期国債（^IRX）の利息
- 監視銘柄はその日の S&P500 の構成銘柄で、売買代金（50日平均の出来高×終値）125万ドル以上。テーマ＝AI・半導体・データセンター関連の業種
  （era と同じ）。--watch87 のときは 87銘柄（今の一覧。後知恵あり）も出す
- 数値はルールの条件どおりに機械的に計算したもので、個別銘柄の売買判断ではない
"""
import datetime as dt
import json
import os
import sys

COST, BORROW = 0.001, 0.01 / 252

DOWN_2015 = [("2018年末の下げ 2018-10-01〜12-24", "2018-10-01", "2018-12-24"), ("コロナの下げ 2020-02-19〜03-23", "2020-02-19", "2020-03-23"),
             ("2022年の下げ 2022-01-03〜10-13", "2022-01-03", "2022-10-13"), ("2024年夏の下げ 2024-07-10〜08-07", "2024-07-10", "2024-08-07"),
             ("2025年春の下げ 2025-02-19〜04-08", "2025-02-19", "2025-04-08"), ("今回 2026-10-01〜11-20", "2026-10-01", "2026-11-20")]
DOWN_1999 = [("ITバブルの崩壊 2000-03-10〜2002-10-09", "2000-03-10", "2002-10-09"), ("金融危機 2007-10-09〜2009-03-09", "2007-10-09", "2009-03-09")]
UP_2015 = [("上げの期間 2023-01-03〜2024-07-09", "2023-01-03", "2024-07-09")]
UP_1999 = [("上げの期間 2003-03-12〜2007-10-09", "2003-03-12", "2007-10-09")]


def sma_at(c, i, n):
    return sum(c[i - n + 1:i + 1]) / n if i >= n - 1 else None


def simulate(days, target, opens, irx, lo, hi):
    """target(d) -> {sym: 重み（＋は買い、−は空売り。資金に対する割合）}。d の引けで決め、次の日の寄り付きで入れ替える。
    opens[sym] = {日: 寄り付き}。戻り値: (日ごとの資金の列 [(日, 資金)], 売買の数)"""
    dd = [d for d in days if lo <= d <= hi]
    if len(dd) < 3:
        return [], 0
    eq, pos, curve, trades = 1.0, {}, [], 0   # pos: sym -> 持っている額（＋買い／−空売り。資金の単位）
    for k in range(len(dd) - 1):
        d, nx = dd[k], dd[k + 1]
        # 寄り付き d で入れ替え（前の日の引けで決めた形）
        if k > 0:
            want = target(dd[k - 1]) or {}
            new = {}
            for s, w in want.items():
                if opens.get(s, {}).get(d) is None or opens[s].get(nx) is None:
                    continue
                new[s] = w * eq
            for s in set(pos) | set(new):
                a, b = pos.get(s, 0.0), new.get(s, 0.0)
                if (a > 0) != (b > 0) or a == 0 or b == 0:   # 向きが変わる・新しく入る・やめる
                    ch = abs(a) + abs(b) if (a > 0) != (b > 0) else abs(a - b)
                    if ch > 0:
                        eq -= ch * COST
                        trades += 1
                else:
                    new[s] = a   # 同じ向きで持ち続ける銘柄は入れ替えない（コストなし）
            pos = new
        # 寄り付き d → 寄り付き nx の損益
        pnl, longv = 0.0, 0.0
        for s, v in pos.items():
            o0, o1 = opens[s].get(d), opens[s].get(nx)
            if o0 is None or o1 is None or o0 <= 0:
                continue
            r = o1 / o0 - 1
            pnl += v * r
            if v < 0:
                pnl -= abs(v) * BORROW
            else:
                longv += v
        pnl += max(0.0, eq - longv) * irx.get(d, 0.0)
        eq += pnl
        pos = {s: v * (opens[s][nx] / opens[s][d]) if opens[s].get(d) and opens[s].get(nx) else v for s, v in pos.items()}
        curve.append((nx, eq))
        if eq <= 0.01:
            break
    return curve, trades


def stats(curve, lo, hi):
    c = [(d, e) for d, e in curve if lo <= d <= hi]
    if len(c) < 2:
        return None
    base = c[0][1]
    peak, mdd = base, 0.0
    for _, e in c:
        peak = max(peak, e)
        mdd = max(mdd, 1 - e / peak)
    tot = c[-1][1] / base - 1
    yrs = (dt.date.fromisoformat(c[-1][0]) - dt.date.fromisoformat(c[0][0])).days / 365.25
    cagr = (c[-1][1] / base) ** (1 / yrs) - 1 if yrs > 0.5 and c[-1][1] > 0 else None
    return tot, mdd, cagr


def sleeve_curve(ctx, cache, univ="テーマ", n=5):
    """SOXが下向きの50日線の下の日だけ逆（RS下位n銘柄を買い・上位n銘柄を空売り）、ほかの日は現金、の資金の動き {日: 資金}
    （tools/backtest_retest.py の era の BT_ERA_SET=ls で、今のルールの空いた資金に入れるのに使う）"""
    env = run(ctx, cache, None, only_env=True)
    cv, _ = simulate(ctx["days"], env["regime_target"](univ, n, "cash"), env["opens"], env["irx"], ctx["days"][0], ctx["days"][-1])
    return dict(cv), env["dn50"]


def run(ctx, cache, watch87=None, only_env=False):
    import backtest_lib as bl
    from backtest_caps import THEME
    data, members, ind, days = ctx["data"], ctx["members"], ctx["ind"], ctx["days"]
    DC = {"Electrical Equipment & Parts", "Specialty Industrial Machinery", "Engineering & Construction", "Building Products & Equipment",
          "Utilities—Independent Power Producers", "REIT—Specialty"}
    AI = set(THEME) | DC
    lo = os.environ.get("BT_LS_LO", days[0])
    hi = os.environ.get("BT_LS_HI", days[-1])
    era = lo < "2010"
    pos = {s: {d: i for i, d in enumerate(data[s]["date"])} for s in data}
    opens = {s: {d: data[s]["o"][i] for i, d in enumerate(data[s]["date"]) if data[s]["o"][i]} for s in data}
    sx = bl.load_prices(cache, "^SOX")
    opens["^SOX"] = {d: o for d, o in zip(sx["date"], sx["o"]) if o}
    sxc = {d: c for d, c in zip(sx["date"], sx["c"])}
    sxi = {d: i for i, d in enumerate(sx["date"])}
    irx_p = os.path.join(os.path.expanduser("~/.cache/stock_backtest/long/index"), "^IRX_full.json")
    irx = {r[0]: r[4] / 100 / 252 for r in json.load(open(irx_p)) if r[4]} if os.path.exists(irx_p) else {}

    def elig(d, univ):
        out = []
        for s, ix in pos.items():
            i = ix.get(d)
            if i is None or i < 60:
                continue
            S = data[s]
            if univ == "87":
                if s not in watch87:
                    continue
            else:
                if not bl.is_member(members.get(s, []), d):
                    continue
                v50 = S.get("vol50")
                if not v50 or v50[i] is None or v50[i] * S["c"][i] < 1_250_000:
                    continue
                if univ == "テーマ" and ind.get(s) not in AI:
                    continue
            if S["rs"][i] is None:
                continue
            out.append((s, i))
        return out

    cache_e = {}

    def E(d, univ):
        k = (d, univ)
        if k not in cache_e:
            cache_e[k] = elig(d, univ)
        return cache_e[k]

    # ---------- 1. 買いと空売りを同時に持つ（RSの上位を買い・下位を空売り） ----------
    def ls_target(univ, n, weekly, mode="ls"):
        last = {}

        def f(d):
            if weekly and dt.date.fromisoformat(d).weekday() != 4 and last:   # 金曜の引けで決める（それ以外の日は前の形のまま）
                return last
            e = sorted(E(d, univ), key=lambda x: data[x[0]]["rs"][x[1]])
            if len(e) < 2 * n + 2:
                return last
            top, bot = [s for s, _ in e[-n:]], [s for s, _ in e[:n]]
            if mode == "rev":   # 逆（弱い銘柄を買い、強い銘柄を空売り）
                top, bot, mode_ = bot, top, "ls"
            else:
                mode_ = mode
            w = 0.5 / n if mode_ == "ls" else 1.0 / n
            t = {}
            if mode_ in ("ls", "long"):
                t.update({s: w for s in top})
            if mode_ in ("ls", "short"):
                t.update({s: -w for s in bot})
            last.clear()
            last.update(t)
            return t
        return f

    # ---------- 1b. 下げの合図の日だけ逆（弱い銘柄を買い・強い銘柄を空売り） ----------
    m50 = [None] * len(sx["c"])
    acc = 0.0
    for i, c_ in enumerate(sx["c"]):
        acc += c_
        if i >= 50:
            acc -= sx["c"][i - 50]
        if i >= 49:
            m50[i] = acc / 50
    dn50 = {sx["date"][i] for i in range(60, len(sx["c"])) if sx["c"][i] < m50[i] and m50[i] < m50[i - 10]}

    def regime_target(univ, n, off):
        st_ = {"reg": None, "last": {}}

        def f(d):
            reg = d in dn50
            fri = dt.date.fromisoformat(d).weekday() == 4
            if reg == st_["reg"] and not fri and st_["last"]:
                return st_["last"]
            st_["reg"] = reg
            e = sorted(E(d, univ), key=lambda x: data[x[0]]["rs"][x[1]])
            if len(e) < 2 * n + 2:
                return st_["last"]
            top, bot = [s for s, _ in e[-n:]], [s for s, _ in e[:n]]
            if reg:   # 下げの合図: 弱い銘柄を買い・強い銘柄を空売り（各 0.5/n）
                t = {s: 0.5 / n for s in bot}
                t.update({s: -0.5 / n for s in top})
            elif off == "long":   # 合図のない日: RS上位n銘柄を買う
                t = {s: 1.0 / n for s in top}
            else:
                t = {}
            st_["last"] = t
            return t
        return f

    if only_env:
        return {"regime_target": regime_target, "opens": opens, "irx": irx, "dn50": dn50}

    # ---------- 2. 毎日買いか空売りかを決める1日スイング ----------
    def sig(c, i, kind):
        if i < 21:
            return 0
        if kind == "mom1":     # 前の日より上げて引けたら買い、下げたら空売り（流れに乗る）
            return 1 if c[i] > c[i - 1] else -1
        if kind == "rev1":     # 逆（下げたら買い、上げたら空売り）
            return -1 if c[i] > c[i - 1] else 1
        if kind == "ma5":      # 終値が5日線の上なら買い、下なら空売り
            return 1 if c[i] > sma_at(c, i, 5) else -1
        if kind == "ma5r":     # 逆
            return -1 if c[i] > sma_at(c, i, 5) else 1
        if kind == "ma20":     # 終値が20日線の上なら買い、下なら空売り
            return 1 if c[i] > sma_at(c, i, 20) else -1
        if kind == "rev1L":    # 下げて引けたら買い、上げたら現金（買いだけ）
            return 1 if c[i] < c[i - 1] else 0
        if kind == "mom1L":    # 上げて引けたら買い、下げたら現金（買いだけ）
            return 1 if c[i] > c[i - 1] else 0
        if kind == "ma5rL":    # 5日線の下なら買い、上なら現金（買いだけ）
            return 1 if c[i] < sma_at(c, i, 5) else 0
        return 0

    def idx_target(kind):
        c = sx["c"]

        def f(d):
            i = sxi.get(d)
            if i is None:
                return {}
            s_ = sig(c, i, kind)
            return {"^SOX": float(s_)} if s_ else {}
        return f

    def stk_target(univ, kind):
        def f(d):
            e = E(d, univ)
            if not e:
                return {}
            w = 1.0 / len(e)
            t = {}
            for s, i in e:
                s_ = sig(data[s]["c"], i, kind)
                if s_:
                    t[s] = s_ * w
            return t
        return f

    def hold_target(univ):   # 参考: その日の監視銘柄を等金額で買って持つ
        def f(d):
            e = E(d, univ)
            return {s: 1.0 / len(e) for s, _ in e} if e else {}
        return f

    def sox_hold(d):
        return {"^SOX": 1.0}

    univs = ["全業種", "テーマ"] + (["87"] if watch87 else [])
    forms = [("参考: SOXの指数を持ちっぱなし", sox_hold), ]
    for u in univs:
        forms.append((f"参考: {u}を等金額で買って持つ", hold_target(u)))
    for u in univs:
        for n in (2, 5):
            for wk in (False, True):
                forms.append((f"1. {u}: RS上位{n}銘柄を買い・下位{n}銘柄を空売り（{'毎週' if wk else '毎日'}入れ替え）", ls_target(u, n, wk)))
        forms.append((f"1. {u}: 逆にRS下位5銘柄を買い・上位5銘柄を空売り（毎週）", ls_target(u, 5, True, "rev")))
        forms.append((f"1. {u}: RS下位5銘柄だけ空売り（毎週。比べる元）", ls_target(u, 5, True, "short")))
        forms.append((f"1. {u}: RS上位5銘柄だけ買い（毎週。比べる元）", ls_target(u, 5, True, "long")))
    for u in univs:
        forms.append((f"1b. {u}: SOXが下向きの50日線の下の日だけ逆（RS下位5を買い・上位5を空売り）、ほかの日は現金", regime_target(u, 5, "cash")))
        forms.append((f"1b. {u}: SOXが下向きの50日線の下の日は逆（RS下位5を買い・上位5を空売り）、ほかの日はRS上位5を買い", regime_target(u, 5, "long")))
    KIND = [("mom1", "前の日に上げたら買い・下げたら空売り"), ("rev1", "前の日に下げたら買い・上げたら空売り"),
            ("ma5", "5日線の上なら買い・下なら空売り"), ("ma5r", "5日線の下なら買い・上なら空売り"), ("ma20", "20日線の上なら買い・下なら空売り"),
            ("mom1L", "前の日に上げたら買い・下げたら現金（買いだけ）"), ("rev1L", "前の日に下げたら買い・上げたら現金（買いだけ）"),
            ("ma5rL", "5日線の下なら買い・上なら現金（買いだけ）")]
    for k, lab in KIND:
        forms.append((f"2. SOXの指数: {lab}", idx_target(k)))
    for u in univs:
        for k, lab in KIND:
            forms.append((f"2. {u}の各銘柄: {lab}", stk_target(u, k)))

    only = os.environ.get("BT_LS_ONLY")   # 名前にこの文字を含む形だけ計算する（足した形だけを計算し直すとき）
    if only:
        forms = [f for f in forms if only in f[0] or f[0].startswith("参考")]
    phases = (DOWN_1999 + UP_1999) if era else (DOWN_2015 + UP_2015)
    rows = []
    for name, tg in forms:
        cv, ntr = simulate(days, tg, opens, irx, lo, hi)
        full = stats(cv, lo, hi)
        ph = [stats(cv, a, b) for _, a, b in phases]
        rows.append((name, full, ph, ntr))
        print(name, "完了", file=sys.stderr)
    L = []
    w = L.append
    w(f"## 期間 {lo}〜{hi}\n")
    w("損益は寄り付き→次の日の寄り付き。片道0.1%・貸株料 年1%・待っている資金に短期国債の利息。下げ・上げの期間は損益（その期間の最大下落率）。\n")
    head = "| 形 | " + " | ".join(p[0] for p in phases) + " | 全期間の年率 | 全期間の最大下落率 | 売買の数 |"
    w(head)
    w("|" + "---|" * (len(phases) + 4))
    for name, full, ph, ntr in rows:
        cells = [f"{x[0] * 100:+.0f}%（{x[1] * 100:.0f}%）" if x else "-" for x in ph]
        fc = f"{full[2] * 100:+.1f}%" if full and full[2] is not None else "-"
        fm = f"{full[1] * 100:.0f}%" if full else "-"
        w(f"| {name} | " + " | ".join(cells) + f" | {fc} | {fm} | {ntr} |")
    text = "\n".join(L) + "\n"
    out = os.environ.get("BT_LS_OUT")
    if out:
        open(out, "w", encoding="utf-8").write(text)
    print(text)
