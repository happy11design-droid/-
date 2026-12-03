#!/usr/bin/env python3
"""銘柄ごとの状況の勝率で、買い・空売り・見送りを決める（2026-12-04 ユーザーの指示「全て検証して」の検証1）

ユーザーの指示（2026-12-03）: 「もっと柔軟に臨機応変にこの時はこの方が勝率が高いから買いまたは空売りを判断して」
2026-12-03 の tools/situation_winrate.py は SOX の指数1本だけだったので、これは各銘柄で行う。

しくみ（後知恵なし。その日までに結果が分かっている過去の日だけを使う順送りの計算）:
1. 毎日の引けで、各銘柄の「状況」を数える。銘柄の状況（50日線の上下と向き・200日線の上下・60日の高値からの下げ・
   5日の値動き・RSI(14)・RSの順位）と、市場の状況（SOXの50日線の上下と向き・VIX）の組み合わせ（分け方は DEFS の6通り）
2. 同じ状況だった過去の「銘柄と日」（監視銘柄の全部をまとめて数える）の、その後 H 日（5・10・20）の値動き
   （次の日の寄り付き→H日後の寄り付き）から、買いの勝率（往復0.2%を超えて上がった割合）・空売りの勝率・平均を出す
   （H 日後の寄り付きが、その日の引けより前に来ている過去の分だけを数える）
3. 決め方: 勝率がしきい値（55%・60%）以上で平均も同じ向きの銘柄から、平均の値動きの大きい順に K 銘柄（4・10）。
   「買いだけ」は空売りをせず、その分は現金。同じ状況の過去が300件未満の銘柄は選ばない
4. 資金を H 個の組に分け、毎日1つの組が入れ替える（次の日の寄り付きで入り、H 日後の寄り付きで出る）。
   片道0.1%、空売りの貸株料 年1%、使っていない資金は短期国債（^IRX）の利息。損切りはしない
5. 監視銘柄は tools/backtest_ls.py と同じ（その日の S&P500 の構成銘柄で売買代金125万ドル以上。テーマ＝AI・半導体・
   データセンター関連の業種。87銘柄は今の一覧で後知恵あり）

使い方: python3 tools/backtest_retest.py run --stage situ [--watch87]
  環境変数 BT_SITU_OUT（書き出すファイル）、BT_SITU_H（例 "5,10,20"）、BT_SITU_K（例 "4,10"）、BT_SITU_LO（成績の始まり、既定 2015-01-02）
数値はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。採用はユーザーが決める。
"""
import datetime as dt
import json
import os
import sys

import numpy as np

COST, BORROW = 0.001, 0.01 / 252
MINN = 300
DOWN = [("2015〜16年の下げ", "2015-07-20", "2016-02-11"), ("2018年末の下げ", "2018-10-01", "2018-12-24"), ("コロナの下げ", "2020-02-19", "2020-03-23"),
        ("2022年の下げ", "2022-01-03", "2022-10-13"), ("2024年夏の下げ", "2024-07-10", "2024-08-07"), ("2025年春の下げ", "2025-02-19", "2025-04-08"),
        ("今回 10/01〜11/20", "2026-10-01", "2026-11-20")]
SPANS = [("2015〜2021年", "2015-01-02", "2021-12-31"), ("2022年〜", "2022-01-01", "2099-12-31")]
DC = {"Electrical Equipment & Parts", "Specialty Industrial Machinery", "Engineering & Construction", "Building Products & Equipment",
      "Utilities—Independent Power Producers", "REIT—Specialty"}


def sma(a, n):
    out = np.full(len(a), np.nan)
    if len(a) < n:
        return out
    ok = ~np.isnan(a)
    x = np.where(ok, a, 0.0)
    cs = np.concatenate([[0.0], np.cumsum(x)])
    cn = np.concatenate([[0], np.cumsum(ok)])
    s = cs[n:] - cs[:-n]
    c = cn[n:] - cn[:-n]
    out[n - 1:] = np.where(c == n, s / n, np.nan)
    return out


def rsi14(C):
    n = len(C)
    out = np.full(n, np.nan)
    r = np.full(n, np.nan)
    r[1:] = C[1:] - C[:-1]
    ag = al = None
    cnt = 0
    for i in range(1, n):
        if np.isnan(r[i]):
            ag = al = None
            cnt = 0
            continue
        g, l_ = max(r[i], 0.0), max(-r[i], 0.0)
        if ag is None:
            ag, al, cnt = g, l_, 1
            continue
        if cnt < 14:
            ag, al, cnt = (ag * cnt + g) / (cnt + 1), (al * cnt + l_) / (cnt + 1), cnt + 1
        else:
            ag, al = (ag * 13 + g) / 14, (al * 13 + l_) / 14
        if cnt >= 14:
            out[i] = 100.0 if al == 0 else 100 - 100 / (1 + ag / al)
    return out


def trend4(C, m50):
    """0: 50日線の上で線が上向き 1: 上で下向き 2: 下で上向き 3: 下で下向き（-1 は不明）"""
    sl = np.full(len(C), np.nan)
    sl[10:] = m50[10:] / m50[:-10] - 1
    above = C > m50
    up = sl > 0
    k = np.where(above, np.where(up, 0, 1), np.where(up, 2, 3))
    return np.where(np.isnan(sl) | np.isnan(C), -1, k)


def roll_max(C, n):
    import warnings
    out = np.full(len(C), np.nan)
    if len(C) < n:
        return out
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        w = np.lib.stride_tricks.sliding_window_view(C, n)
        out[n - 1:] = np.nanmax(w, axis=1)
    return out


def bucket(x, edges):
    """edges の区切りで 0..len(edges)。nan は -1"""
    b = np.searchsorted(np.array(edges), x, side="right")
    return np.where(np.isnan(x), -1, b)


def run(ctx, cache, watch87=None):
    import backtest_lib as bl
    from backtest_caps import THEME
    data, members, ind = ctx["data"], ctx["members"], ctx["ind"]
    AI = set(THEME) | DC
    lo_eval = os.environ.get("BT_SITU_LO", "2015-01-02")
    Hs = [int(x) for x in os.environ.get("BT_SITU_H", "5,10,20").split(",")]
    Ks = [int(x) for x in os.environ.get("BT_SITU_K", "4,10").split(",")]
    sx = bl.load_prices(cache, "^SOX")
    days = [d for d in sx["date"] if d >= "2013-01-02"]
    di = {d: i for i, d in enumerate(days)}
    T = len(days)
    syms = sorted(data)
    S = len(syms)
    O = np.full((T, S), np.nan)
    C = np.full((T, S), np.nan)
    RS = np.full((T, S), np.nan)
    LIQ = np.zeros((T, S), bool)
    MEM = np.zeros((T, S), bool)
    for j, s in enumerate(syms):
        D = data[s]
        v50 = D.get("vol50")
        mem = members.get(s, [])
        for i, d in enumerate(D["date"]):
            k = di.get(d)
            if k is None:
                continue
            O[k, j] = D["o"][i] or np.nan
            C[k, j] = D["c"][i] or np.nan
            RS[k, j] = D["rs"][i] if D["rs"][i] is not None else np.nan
            LIQ[k, j] = bool(v50 and v50[i] is not None and D["c"][i] and v50[i] * D["c"][i] >= 1_250_000)
        for k, d in enumerate(days):
            if d >= D["date"][0] and d <= D["date"][-1]:
                MEM[k, j] = bl.is_member(mem, d)
    print("株価をそろえた", T, S, file=sys.stderr)
    # 銘柄の状況
    tr = np.full((T, S), -1, np.int8)
    a200 = np.full((T, S), -1, np.int8)
    dd = np.full((T, S), -1, np.int8)
    r5 = np.full((T, S), -1, np.int8)
    rsb = np.full((T, S), -1, np.int8)
    for j in range(S):
        c = C[:, j]
        if np.isnan(c).all():
            continue
        m50, m200 = sma(c, 50), sma(c, 200)
        tr[:, j] = trend4(c, m50)
        a200[:, j] = np.where(np.isnan(m200), -1, (c > m200).astype(int))
        d60 = c / roll_max(c, 60) - 1
        dd[:, j] = bucket(-d60, [0.05, 0.15, 0.30])
        x5 = np.full(T, np.nan)
        x5[5:] = c[5:] / c[:-5] - 1
        r5[:, j] = bucket(x5, [-0.10, -0.03, 0.03, 0.10])
        rsb[:, j] = bucket(rsi14(c), [30, 50, 70])
    rsr = bucket(RS, [30, 70]).astype(np.int8)
    # 市場の状況
    sxc = np.array([c for d, c in zip(sx["date"], sx["c"]) if d >= "2013-01-02"], float)
    sox4 = trend4(sxc, sma(sxc, 50))
    vx = bl.load_prices(cache, "^VIX")
    vmap = dict(zip(vx["date"], vx["c"]))
    vv = np.array([vmap.get(d) or np.nan for d in days], float)
    vixb = bucket(vv, [20, 30])
    SOX = np.broadcast_to(sox4.astype(np.int8)[:, None], (T, S))
    VIX = np.broadcast_to(vixb.astype(np.int8)[:, None], (T, S))
    DEFS = [
        ("銘柄の50日線×SOXの50日線", [(tr, 4), (SOX, 4)]),
        ("銘柄の50日線・60日の高値からの下げ・5日の値動き", [(tr, 4), (dd, 4), (r5, 5)]),
        ("銘柄の50日線・RSI(14)・SOXの50日線", [(tr, 4), (rsb, 4), (SOX, 4)]),
        ("銘柄の50日線・200日線・下げ・5日・SOXの50日線", [(tr, 4), (a200, 2), (dd, 4), (r5, 5), (SOX, 4)]),
        ("上の5つ＋RSの順位・VIX", [(tr, 4), (a200, 2), (dd, 4), (r5, 5), (SOX, 4), (rsr, 3), (VIX, 3)]),
        ("RSの順位・5日の値動き・SOXの50日線・VIX", [(rsr, 3), (r5, 5), (SOX, 4), (VIX, 3)]),
    ]
    irx_p = os.path.join(os.path.expanduser("~/.cache/stock_backtest/long/index"), "^IRX_full.json")
    irm = {r[0]: r[4] / 100 / 252 for r in json.load(open(irx_p)) if r[4]} if os.path.exists(irx_p) else {}
    RF = np.array([irm.get(d, 0.0) for d in days])

    def elig(univ):
        base = MEM & LIQ & ~np.isnan(C) & ~np.isnan(RS)
        if univ == "87":
            m = np.array([s in watch87 for s in syms])
            return (~np.isnan(C) & ~np.isnan(RS)) & m[None, :]
        if univ == "テーマ":
            m = np.array([ind.get(s) in AI for s in syms])
            return base & m[None, :]
        return base
    univs = ["全業種", "テーマ"] + (["87"] if watch87 else [])
    if os.environ.get("BT_SITU_UNIV"):   # 例 "87" や "全業種,テーマ"
        univs = [u for u in univs if u in os.environ["BT_SITU_UNIV"].split(",")]
    dsel = os.environ.get("BT_SITU_DEFS")   # 例 "1,4"（DEFS の番号、0から）。監視銘柄ごとに "全業種:1,4;87:all"
    def defs_for(u):
        if not dsel:
            return DEFS
        m = dict(x.split(":", 1) for x in dsel.split(";")) if ":" in dsel else {u: dsel}
        v = m.get(u, "all")
        return DEFS if v == "all" else [DEFS[int(i)] for i in v.split(",")]
    t0 = di.get(next(d for d in days if d >= lo_eval))
    rows = []

    def statsof(curve, lo, hi):
        idx = [k for k in range(t0, T) if lo <= days[k] <= hi and not np.isnan(curve[k])]
        if len(idx) < 2:
            return None
        e = curve[idx]
        peak = np.maximum.accumulate(e)
        mdd = float((1 - e / peak).max())
        tot = float(e[-1] / e[0] - 1)
        yrs = (dt.date.fromisoformat(days[idx[-1]]) - dt.date.fromisoformat(days[idx[0]])).days / 365.25
        cagr = float((e[-1] / e[0]) ** (1 / yrs) - 1) if yrs > 0.5 and e[-1] > 0 else None
        return tot, mdd, cagr

    def simulate(sel, H):
        """sel[k] = [(列, 向き +1/-1), ...]（k の引けで決めた銘柄）。資金を H 組に分けて毎日1組が入れ替える。戻り値: 日ごとの資金"""
        curve = np.full(T, np.nan)
        V = np.full(H, 1.0 / H)
        val = np.zeros((T, H))
        val[:t0 + 1, :] = 1.0 / H
        for j in range(H):
            k = t0 + j   # この組が最初に決める日
            # 始まりまでは現金
            for t in range(t0 + 1, min(k + 2, T)):
                V[j] *= 1 + RF[t]
                val[t, j] = V[j]
            while k + 1 < T:
                e = k + 1
                x = min(e + H, T - 1)
                picks = sel[k] if k < len(sel) else []
                n = len(picks)
                cash = V[j]
                pos = []
                if n:
                    Kslot = sel.K
                    alloc = V[j] / Kslot
                    for col, sd in picks:
                        if np.isnan(O[e, col]):
                            continue
                        cash -= alloc
                        pos.append((col, sd, alloc * (1 - COST)))
                # e の引け〜x の寄り付きまで
                for t in range(e, x + 1):
                    if t > e:
                        cash *= 1 + RF[t]
                    if t < x:
                        mv = 0.0
                        for col, sd, a in pos:
                            c = C[t, col]
                            if np.isnan(c):
                                c = _last(C, e, t, col, O[e, col])
                            g = c / O[e, col] - 1
                            mv += a * (1 + sd * g) - (a * BORROW * (t - e + 1) if sd < 0 else 0)
                        val[t, j] = cash + mv
                # x の寄り付きで出る
                mv = 0.0
                for col, sd, a in pos:
                    px = O[x, col]
                    if np.isnan(px):
                        px = _last(C, e, x, col, O[e, col])
                    g = px / O[e, col] - 1
                    v = a * (1 + sd * g) - (a * BORROW * (x - e) if sd < 0 else 0)
                    mv += v - abs(v) * COST
                V[j] = cash + mv
                if x >= T - 1:
                    val[T - 1, j] = V[j]
                    break
                k = x - 1
        curve[t0:] = val[t0:].sum(1)
        return curve

    for univ in univs:
        EL = elig(univ)
        # 次の日の寄り付きがある日だけ選べる
        NX = np.zeros((T, S), bool)
        NX[:-1] = ~np.isnan(O[1:])
        ELs = EL & NX
        for dname, parts in defs_for(univ):
            key = np.zeros((T, S), np.int32)
            bad = np.zeros((T, S), bool)
            mult = 1
            for arr, nb in parts:
                key += np.where(arr < 0, 0, arr).astype(np.int32) * mult
                bad |= arr < 0
                mult *= nb
            NB = mult
            for H in Hs:
                # 先の値動き（k の次の寄り付き → H 日後の寄り付き）
                FR = np.full((T, S), np.nan)
                FR[:T - 1 - H] = O[1 + H:T] / O[1:T - H] - 1
                cnt = np.zeros(NB)
                sm = np.zeros(NB)
                wl = np.zeros(NB)
                ws = np.zeros(NB)
                ST = {}   # k -> (列, 平均, 買いの勝率, 空売りの勝率)
                for k in range(T):
                    s_ = k - 1 - H   # この日の引けまでに結果が分かる日
                    if s_ >= 0:
                        m = EL[s_] & ~bad[s_] & ~np.isnan(FR[s_])
                        if m.any():
                            kk = key[s_][m]
                            fr = FR[s_][m]
                            np.add.at(cnt, kk, 1)
                            np.add.at(sm, kk, fr)
                            np.add.at(wl, kk, fr > 0.002)
                            np.add.at(ws, kk, fr < -0.002)
                    if k < t0 - 1:
                        continue
                    m = ELs[k] & ~bad[k]
                    cols = np.nonzero(m)[0]
                    if not len(cols):
                        ST[k] = None
                        continue
                    kk = key[k][cols]
                    n = cnt[kk]
                    ok = n >= MINN
                    cols, kk, n = cols[ok], kk[ok], n[ok]
                    if not len(cols):
                        ST[k] = None
                        continue
                    ST[k] = (cols, sm[kk] / n, wl[kk] / n, ws[kk] / n)
                for thr in (0.55, 0.60):
                    for longonly in (False, True):
                        for K in Ks:
                            sel = _Sel(K)
                            nl = ns = 0
                            for k in range(T):
                                st = ST.get(k)
                                if not st:
                                    sel.append([])
                                    continue
                                cols, mu, pl, ps = st
                                sc = np.where((pl >= thr) & (mu > 0), mu, -np.inf)
                                if not longonly:
                                    sc = np.where((ps >= thr) & (mu < 0), -mu, sc)
                                okc = np.isfinite(sc)
                                if not okc.any():
                                    sel.append([])
                                    continue
                                ix = np.nonzero(okc)[0]
                                ix = ix[np.argsort(-sc[ix])][:K]
                                pk = [(int(cols[i]), 1 if mu[i] > 0 else -1) for i in ix]
                                nl += sum(1 for _, sd in pk if sd > 0)
                                ns += sum(1 for _, sd in pk if sd < 0)
                                sel.append(pk)
                            cv = simulate(sel, H)
                            nm = f"{univ}｜{dname}｜{H}日｜勝率{int(thr * 100)}%以上｜{'買いだけ' if longonly else '買いと空売り'}｜{K}銘柄"
                            full = statsof(cv, lo_eval, "2099-12-31")
                            sp = [statsof(cv, a, b) for _, a, b in SPANS]
                            ph = [statsof(cv, a, b) for _, a, b in DOWN]
                            rows.append((nm, full, sp, ph, nl, ns))
                            print(nm, "年率", None if not full or full[2] is None else round(full[2] * 100, 1),
                                  "最大下落率", None if not full else round(full[1] * 100, 1), file=sys.stderr)
        # 参考: 等金額で持つ
        rows.append((f"{univ}｜参考: 監視銘柄を等金額で買って持つ（毎日入れ替え）",) + _ref(simulate_eq(O, C, ELs, RF, T, t0), statsof))
    L = []
    w = L.append
    w(f"## 銘柄ごとの状況の勝率で決める形（成績は {lo_eval}〜{days[-1]}）\n")
    w(f"監視銘柄: {'・'.join(univs)}。損切りなし。片道0.1%・貸株料 年1%・使っていない資金に短期国債の利息。下げの期間は損益（その期間の最大下落率）。税は引いていない。\n")
    head = "| 形 | 年率 | 最大下落率 | " + " | ".join(p[0] for p in SPANS) + " | " + " | ".join(p[0] for p in DOWN) + " | 買い・空売りの数 |"
    w(head)
    w("|" + "---|" * (len(SPANS) + len(DOWN) + 4))

    def cell(x):
        return f"{x[0] * 100:+.0f}%（{x[1] * 100:.0f}%）" if x else "-"
    for nm, full, sp, ph, nl, ns in rows:
        fc = f"{full[2] * 100:+.1f}%" if full and full[2] is not None else "-"
        fm = f"{full[1] * 100:.0f}%" if full else "-"
        spc = [f"{x[2] * 100:+.1f}%（{x[1] * 100:.0f}%）" if x and x[2] is not None else cell(x) for x in sp]
        w(f"| {nm} | {fc} | {fm} | " + " | ".join(spc) + " | " + " | ".join(cell(x) for x in ph) + f" | {nl}・{ns} |")
    text = "\n".join(L) + "\n"
    out = os.environ.get("BT_SITU_OUT")
    if out:
        open(out, "w", encoding="utf-8").write(text)
        json.dump([(r[0], r[1], r[2], r[3], r[4], r[5]) for r in rows], open(out + ".json", "w"), ensure_ascii=False)
    print(text)


class _Sel(list):
    def __init__(self, K):
        super().__init__()
        self.K = K


def _last(C, e, t, col, dflt):
    w = C[e:t + 1, col]
    w = w[~np.isnan(w)]
    return w[-1] if len(w) else dflt


def simulate_eq(O, C, EL, RF, T, t0):
    """毎日、監視銘柄を等金額で持つ（寄り付き→次の寄り付き。入れ替えの手数料は数えない参考）"""
    curve = np.full(T, np.nan)
    v = 1.0
    curve[t0] = v
    for k in range(t0, T - 2):
        cols = np.nonzero(EL[k])[0]
        r = O[k + 2, cols] / O[k + 1, cols] - 1
        r = r[~np.isnan(r)]
        v *= 1 + (r.mean() if len(r) else RF[k + 1])
        curve[k + 1] = v
    return curve


def _ref(cv, statsof):
    full = statsof(cv, os.environ.get("BT_SITU_LO", "2015-01-02"), "2099-12-31")
    sp = [statsof(cv, a, b) for _, a, b in SPANS]
    ph = [statsof(cv, a, b) for _, a, b in DOWN]
    return full, sp, ph, 0, 0
