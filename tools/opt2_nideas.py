"""新分析ツール: 株ブログ・投資記事の案（N1〜N53）を opt2 で確かめるための形（2026-12-09 ユーザーの指示「検証できてない案件は全て検証して」）。

案の一覧は reports/株ブログと投資記事からの改善策.md。tools/backtest_retest.py の opt2 から呼ぶ（環境変数 OPT_NIDEAS を付けたときだけ）。
    OPT_NIDEAS=1            … 形を足す（N5・N48・N51 の新しい合図は OPT_NIDEAS=N5,N48,N51 のように名前を並べたときだけ作る）
形の名前は「N番号 内容」。OPT_COMBO で「今のルール＋N…」のようにつなぐ。

backtest_retest.py の側に足した入り口:
    main          : main_signals() … 新しい買いの合図（N5 の急落の底・N48 の決算の窓・N51 の4%の上抜け）を base に足す
    stock_trades  : exit_hook(nx, b, s) … 売りの形（b の i1・xp を変える、または自前の推移 path を返す）
    make          : filt(nf, trs, sp) … 買う前の見送り・買う順番・2倍ETFを使わない印（no2x）
                    post(npost, trs, sp) … 2倍ETFに替えた後の推移の直し（N21）
    setup(C)      : 形の辞書を返す。日の集合（相場全体の守り）を SKIPSET・KD に、買う順番を PR に足す
すべて合図の日の引けまでに分かる値だけを使う（後知恵なし）。経済指標は発表の遅れを入れる。
"""
import bisect
import csv
import datetime as dt
import json
import math
import os

C = {}          # opt_stage の変数（setup で入れる）
_POS = {}
_EMA = {}
_F = {}


# ---------- 共通 ----------
def pos(sym):
    if sym not in _POS:
        _POS[sym] = {d: k for k, d in enumerate(C["data"][sym]["date"])}
    return _POS[sym]


def kof(sym, d):
    s = C["data"].get(sym)
    return pos(sym).get(d) if s else None


def ema(sym, n):
    key = (sym, n)
    if key not in _EMA:
        c = C["data"][sym]["c"]
        a, out, e = 2 / (n + 1), [], None
        for x in c:
            e = x if e is None else e + a * (x - e)
            out.append(e)
        _EMA[key] = out
    return _EMA[key]


def sma(c, j, n):
    return sum(c[j - n + 1:j + 1]) / n if j >= n - 1 else None


def rets(c, a, b):
    """c[a..b] の日々の上昇率"""
    return [c[i] / c[i - 1] - 1 for i in range(max(1, a), b + 1) if c[i - 1]]


def std(x):
    if len(x) < 2:
        return None
    m = sum(x) / len(x)
    return math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1))


def L(path):
    return os.path.join(C["cache"], "long", "index", path)


def closes(sym):
    """長い日足（long/index）と株価のキャッシュをつないだ終値 {日付: 終値}"""
    key = ("cl", sym)
    if key in _F:
        return _F[key]
    out = {}
    p = L(sym + "_full.json")
    if os.path.exists(p):
        for r in json.load(open(p)):
            if r[4]:
                out[r[0]] = r[4]
    try:
        from backtest_lib import load_prices
        d = load_prices(C["cache"], sym)
        out.update(zip(d["date"], d["c"]))
    except Exception:
        pass
    _F[key] = out
    return out


def series_on_days(sym):
    cl = closes(sym)
    days = C["days"]
    out, last = [], None
    for d in days:
        last = cl.get(d, last)
        out.append(last)
    return out


def fred(sid, avail_fn):
    """FRED の月次 → [(使える日, 月, 値)]。avail_fn(月の1日) で発表の遅れを入れる"""
    out = []
    for r in csv.reader(open(L(sid + ".csv"))):
        try:
            v = float(r[1])
        except (ValueError, IndexError):
            continue
        m = dt.date.fromisoformat(r[0])
        out.append((avail_fn(m).isoformat(), m, v))
    return out


def add_month(m, k, day=1):
    y, mo = m.year + (m.month - 1 + k) // 12, (m.month - 1 + k) % 12 + 1
    return dt.date(y, mo, day)


def dayset_from_monthly(rows, cond):
    """月次の値（発表後に使える）で cond(過去の値の列) が真の月の、使える日から次の発表までの取引日"""
    rows = sorted(rows, key=lambda r: r[1])
    days = C["days"]
    out, hist = set(), []
    marks = []
    for avail, m, v in rows:
        hist.append(v)
        marks.append((avail, cond(list(hist))))
    marks.sort()
    j, on = 0, False
    for d in days:
        while j < len(marks) and marks[j][0] <= d:
            on = marks[j][1]
            j += 1
        if on:
            out.add(d)
    return out


def yoy_list(vals, lag=12):
    return [None if i < lag or not vals[i - lag] else vals[i] / vals[i - lag] - 1 for i in range(len(vals))]


def pctile(vals, q):
    v = sorted(x for x in vals if x is not None)
    return v[int(len(v) * q)] if v else None


# ---------- 合図の日の特徴（後知恵なし） ----------
def feat(t, name):
    key = (t["sym"], t.get("sd0") or t["sd"], name)
    if key in _F:
        return _F[key]
    v = _feat(t["sym"], t.get("sd0") or t["sd"], name)
    _F[key] = v
    return v


def _feat(sym, d, name):
    s = C["data"].get(sym)
    k = kof(sym, d)
    if not s or k is None:
        return None
    o, h, l, c, v = s["o"], s["h"], s["l"], s["c"], s["v"]
    if name == "r5":
        return c[k] / c[k - 5] - 1 if k >= 5 else None
    if name == "vol60":
        x = std(rets(c, k - 59, k))
        return x * math.sqrt(252) if x is not None and k >= 60 else None
    if name == "vol20":
        x = std(rets(c, k - 19, k))
        return x * math.sqrt(252) if x is not None and k >= 20 else None
    if name == "zdrop":   # 5日の下落率 ÷（60日の日々の標準偏差×√5）
        x = std(rets(c, k - 64, k - 5))
        return (c[k] / c[k - 5] - 1) / (x * math.sqrt(5)) if x and k >= 65 else None
    if name == "beta_sox":
        sx = C["sox_by"]
        a = [(c[i] / c[i - 1] - 1, sx[s["date"][i]] / sx[s["date"][i - 1]] - 1) for i in range(k - 59, k + 1)
             if i > 0 and s["date"][i] in sx and s["date"][i - 1] in sx]
        if len(a) < 40:
            return None
        mx, my = sum(q for _, q in a) / len(a), sum(p for p, _ in a) / len(a)
        var = sum((q - mx) ** 2 for _, q in a)
        return sum((q - mx) * (p - my) for p, q in a) / var if var else None
    if name == "sox5":
        sx = C["sox_by"]
        d5 = s["date"][k - 5] if k >= 5 else None
        return sx[d] / sx[d5] - 1 if d5 in sx and d in sx else None
    if name == "qqq5":
        q = C["qqq_by"]
        d5 = s["date"][k - 5] if k >= 5 else None
        return q[d] / q[d5] - 1 if d5 in q and d in q else None
    if name == "vr5":   # 下げの5日の平均出来高 ÷ その前の50日の平均
        if k < 56:
            return None
        a, b = sum(v[k - 4:k + 1]) / 5, sum(v[k - 54:k - 4]) / 50
        return a / b if b else None
    if name == "h52":
        return c[k] / max(h[max(0, k - 251):k + 1]) if k >= 1 else None
    if name == "r12_7":
        return c[k - 126] / c[k - 252] - 1 if k >= 252 and c[k - 252] else None
    if name == "r12":
        return c[k] / c[k - 252] - 1 if k >= 252 else None
    if name == "resid":   # QQQ で回帰した残差の 12〜1か月の合計 ÷ 残差の標準偏差
        q = C["qqq_by"]
        a = [(c[i] / c[i - 1] - 1, q[s["date"][i]] / q[s["date"][i - 1]] - 1) for i in range(k - 251, k - 20)
             if i > 0 and s["date"][i] in q and s["date"][i - 1] in q]
        if len(a) < 180:
            return None
        mx, my = sum(x for _, x in a) / len(a), sum(y for y, _ in a) / len(a)
        var = sum((x - mx) ** 2 for _, x in a)
        b = sum((x - mx) * (y - my) for y, x in a) / var if var else 0.0
        e = [y - b * x for y, x in a]
        sd_ = std(e)
        return sum(e) / sd_ if sd_ else None
    if name == "rev":   # 売上の前年同期比（合図の日までに提出された直近の四半期。120日より古ければなし）
        rs = rev_hist(sym)
        j = bisect.bisect_right([x[0] for x in rs], d)
        if not j or (dt.date.fromisoformat(d) - dt.date.fromisoformat(rs[j - 1][0])).days > 120:
            return None
        return rs[j - 1][1]
    if name == "vratio21":
        return (sum(v[k - 20:k + 1]) / 21) / (sum(v[k - 251:k + 1]) / 252) if k >= 252 and sum(v[k - 251:k + 1]) else None
    if name == "max1d21":
        return max(c[i] / c[i - 1] - 1 for i in range(k - 20, k + 1)) if k >= 21 else None
    if name == "fip":   # Frog in the Pan: 符号(12か月の上昇)×(下げた日の割合−上げた日の割合)。小さいほど少しずつ上げた
        if k < 252:
            return None
        r_ = rets(c, k - 251, k)
        pos_ = sum(1 for x in r_ if x > 0) / len(r_)
        neg_ = sum(1 for x in r_ if x < 0) / len(r_)
        return (1 if c[k] > c[k - 252] else -1) * (neg_ - pos_)
    if name == "ac20":   # 直近20日の日々の上昇率の1日ずれの自己相関（プラス＝同じ向きに続きやすい）
        r_ = rets(c, k - 20, k)
        if len(r_) < 15:
            return None
        a, b_ = r_[:-1], r_[1:]
        ma, mb = sum(a) / len(a), sum(b_) / len(b_)
        va, vb = sum((x - ma) ** 2 for x in a), sum((x - mb) ** 2 for x in b_)
        return sum((x - ma) * (y - mb) for x, y in zip(a, b_)) / math.sqrt(va * vb) if va and vb else None
    if name == "vr25":   # ボリュームレシオ（25日）%
        if k < 26:
            return None
        up_ = sum(v[i] for i in range(k - 24, k + 1) if c[i] > c[i - 1])
        dn_ = sum(v[i] for i in range(k - 24, k + 1) if c[i] < c[i - 1])
        eq_ = sum(v[i] for i in range(k - 24, k + 1) if c[i] == c[i - 1])
        return (up_ + eq_ / 2) / (dn_ + eq_ / 2) * 100 if (dn_ + eq_ / 2) else 999.0
    if name == "n50":   # 上抜けの前の条件（3つの真偽）
        if k < 5:
            return None
        no3 = not (c[k - 1] > c[k - 2] > c[k - 3] > c[k - 4])
        rg = [h[i] - l[i] for i in range(k - 4, k)]
        quiet = rg[-1] <= min(rg[:-1]) or c[k - 1] < o[k - 1]
        top = h[k] > l[k] and (c[k] - l[k]) / (h[k] - l[k]) >= 0.75
        return (no3, quiet, top)
    if name == "n49":   # 1・3・6か月のどれかで+30%以上、10日線と20日線の差が3%以内
        if k < 127:
            return None
        big = any(c[k] / c[k - n] - 1 >= 0.30 for n in (21, 63, 126))
        m10, m20 = sma(c, k, 10), sma(c, k, 20)
        return big and abs(m10 / m20 - 1) <= 0.03
    if name == "nbase":   # 上昇の始まり（終値が200日線を下から上に抜けた直近の日）からのミネルヴィニの合図の数（20取引日以内の合図は同じベース）
        if k < 220:
            return None
        start = None
        for i in range(k, 199, -1):
            m200 = sma(c, i, 200)
            if c[i] < m200:
                start = i
                break
        if start is None:
            start = 200
        sig = sorted(C["msig"].get(sym, ()))
        cnt, last = 0, -999
        for i in sig:
            if start <= i <= k:
                if i - last > 20:
                    cnt += 1
                last = i
        return cnt
    raise KeyError(name)


_REVH = {}


def rev_hist(sym):
    if sym not in _REVH:
        try:
            import onkabu_lib as ol
            import backtest_onkabu_fast as bfast
            _REVH[sym] = bfast.rev_series(ol.load_rev_rows(sym, C["cache"]))
        except Exception:
            _REVH[sym] = []
    return _REVH[sym]


# ---------- main: 新しい買いの合図 ----------
def main_signals(names, data, ctx, G, from_gen, STOP, cache, ok_out=None):
    import backtest_combo2 as cb
    out = []
    if "N5" in names:   # 急落の底: 「5日で−15%」の代わりに、5日の下落率が60日の日々の標準偏差×√5×2.5以上。RSI(2)≦10・強かった銘柄は今と同じ
        def E_n5(i, s):
            if i < 70:
                return None
            c = s["c"]
            sd_ = std([c[j] / c[j - 1] - 1 for j in range(i - 64, i - 4)])
            rr = c[i] / c[i - 5] - 1
            r2 = s["rsi2"][i]
            if sd_ and rr <= -2.5 * sd_ * math.sqrt(5) and r2 is not None and r2 <= 10 and cb.bcr.was_strong(i, s):
                return rr
            return None
        out += [{**t, "nflag": "n5"} for t in from_gen(G(E_n5, ctx["above5"], ctx["ok_rot"], STOP, 60), "C")]
        if ok_out:
            out += [{**t, "nflag": "n5", "x": "out"} for t in from_gen(G(E_n5, ctx["above5"], ok_out, STOP, 60), "C")]
    if "N48" in names or "N51" in names:
        earn = json.load(open(os.path.join(cache, "earnings.json"), encoding="utf-8"))
        eday = {k: {x[0] for x in v} for k, v in earn.items()}
    if "N48" in names:   # 決算の窓（エピソディック・ピボット）: 決算の日か翌日の寄りが+10%以上の窓・出来高が50日平均の2倍以上・直前30日の上げ+10%以下・売上の前年比+25%以上
        C.setdefault("cache", cache)

        def E_ep(i, s):
            ed = eday.get(s["sym"])
            if not ed or i < 40 or (s["date"][i] not in ed and s["date"][i - 1] not in ed):
                return None
            c, o, v = s["c"], s["o"], s["v"]
            gap = o[i] / c[i - 1] - 1
            v50 = sum(v[i - 50:i]) / 50
            if gap < 0.10 or not v50 or v[i] < 2 * v50 or c[i - 1] / c[i - 31] - 1 > 0.10:
                return None
            rs = rev_hist(s["sym"])
            j = bisect.bisect_right([x[0] for x in rs], s["date"][i])
            if not j or rs[j - 1][1] is None or rs[j - 1][1] < 0.25 or (dt.date.fromisoformat(s["date"][i]) - dt.date.fromisoformat(rs[j - 1][0])).days > 120:
                return None
            return -gap
        out += [{**t, "rule": "EP"} for t in from_gen(G(E_ep, lambda j, s, k, px: False, ctx["ok_rot"], STOP, 500), "EP")]
    if "N51" in names:   # 4%の上抜け（Stockbee）: 終値+4%以上・出来高が前日より多い・3日続けて上げていない・前日が値幅の狭い日か陰線・終値が値幅の上25%以内
        def E_sb(i, s):
            if i < 10:
                return None
            o, h, l, c, v = s["o"], s["h"], s["l"], s["c"], s["v"]
            if c[i] / c[i - 1] - 1 < 0.04 or v[i] <= v[i - 1] or v[i] < 100000:
                return None
            if c[i - 1] > c[i - 2] > c[i - 3] > c[i - 4]:
                return None
            rg = [h[j] - l[j] for j in range(i - 4, i)]
            if not (rg[-1] <= min(rg[:-1]) or c[i - 1] < o[i - 1]):
                return None
            if not (h[i] > l[i] and (c[i] - l[i]) / (h[i] - l[i]) >= 0.75):
                return None
            return -(s["rs"][i] or 0)
        out += [{**t, "rule": "SB"} for t in from_gen(G(E_sb, lambda j, s, k, px: k >= 5, ctx["ok_rot"], STOP, 10), "SB")]
    import sys
    print("N の新しい合図: " + "、".join(f"{r_} {sum(1 for t in out if (t.get('nflag') or t['rule']) == r_)}" for r_ in ("n5", "EP", "SB")), file=sys.stderr)
    return out


# ---------- stock_trades: 売りの形 ----------
def floor_stop(b, s, floor):
    """日中の逆指値: b の i0〜i1 の間に安値が floor 以下なら、その日に売る"""
    for j in range(b["i0"], b["i1"]):
        if s["l"][j] <= floor:
            return {**b, "i1": j, "xp": min(s["o"][j] if j > b["i0"] else b["px"], floor)}
    return b


def close_exit(b, s, j_from, cond, max_hold=500):
    """j_from 以降、cond(j) が出た日の翌日の寄り付きで売る（データの最終日はその日の終値）"""
    n = len(s["c"])
    for j in range(j_from, n):
        if j + 1 >= n:
            return {**b, "i1": j, "xp": s["c"][j]}
        if cond(j) or j - b["i0"] >= max_hold:
            return {**b, "i1": j + 1, "xp": s["o"][j + 1]}
    return b


def exit_hook(nx, b, s):
    """返り値: None（売買にしない）か (b, 自前の推移 path または None)"""
    STOP = C["STOP"]
    r, i0, px = b["rule"], b["i0"], b["px"]
    o, h, l, c, n = s["o"], s["h"], s["l"], s["c"], len(s["c"])
    if i0 >= n - 1:
        return (b, None)
    if r == "EP":   # 窓の日の安値か−15%で損切り、20日線割れで売る
        fl = max(px * (1 - STOP), l[i0 - 1])
        b2 = close_exit({**b}, s, i0, lambda j: s["bb_mid"][j] is not None and c[j] < s["bb_mid"][j])
        return (floor_stop(b2, s, fl), None)
    if r == "SB":   # 上抜けの日の安値で損切り、+8%で利確、5日目の引けの翌朝に売る
        fl = max(px * (1 - STOP), l[i0 - 1]) if l[i0 - 1] < px else px * (1 - STOP)
        for j in range(i0, min(i0 + 5, n)):
            if l[j] <= fl:
                return ({**b, "i1": j, "xp": min(o[j] if j > i0 else px, fl)}, None)
            if h[j] >= px * 1.08:
                return ({**b, "i1": j, "xp": max(o[j] if j > i0 else px, px * 1.08)}, None)
        j = min(i0 + 5, n - 1)
        return ({**b, "i1": j, "xp": o[j] if j < n - 1 else c[j]}, None)
    if not nx:
        return (b, None)
    if nx in ("n1", "n1b", "n1c") and r in ("M", "V"):   # 速く上げた順張りは、買ってから一定の日数は損切り以外で売らない
        up_, days_ = {"n1": (0.20, 40), "n1b": (0.15, 30), "n1c": (0.25, 50)}[nx]
        j15 = next((j for j in range(i0, min(i0 + 15, n)) if c[j] >= px * (1 + up_)), None)
        if j15 is None or b["i1"] <= j15 + 1:
            return (b, None)
        end_ = i0 + days_
        b2 = {**b, "quiet": (j15, end_)}
        if b["i1"] < end_ + 1:
            b2 = close_exit(b2, s, end_, lambda j: s["ma50"][j] is not None and c[j] < s["ma50"][j])
        return (b2, None)
    if nx in ("n7a", "n7b", "n7c", "n9") and r == "C":
        if nx == "n7a":   # 5日線の前でも +10% の指値で売る
            for j in range(i0 + 1, b["i1"]):
                if h[j] >= px * 1.10:
                    return ({**b, "i1": j, "xp": max(o[j], px * 1.10)}, None)
            return (b, None)
        if nx == "n7b":   # 5日線を上回っても、+10% か10日目まで持つ
            for j in range(i0 + 1, min(i0 + 11, n)):
                if h[j] >= px * 1.10:
                    return ({**b, "i1": j, "xp": max(o[j], px * 1.10)}, None)
            j = min(i0 + 10, n - 1)
            return ({**b, "i1": j, "xp": o[j] if j < n - 1 else c[j]}, None)
        if nx == "n7c":   # RSI(2)>70 の翌朝に売る（最長60日）
            r2 = s["rsi2"]
            return (close_exit(b, s, i0, lambda j: r2[j] is not None and r2[j] > 70, 60), None)
        # n9: 合図から5取引日以内に決算があれば、決算の反応の日（決算の日の翌日）の翌朝まで持つ
        e = next_earn(b["sym"], s["date"][i0 - 1], 5)
        if e is None:
            return (b, None)
        ke = kof(b["sym"], e)
        if ke is None or ke + 2 >= n:
            return (b, None)
        b2 = {**b, "quiet": (i0, ke + 2)}
        if b["i1"] < ke + 2:
            b2 = {**b2, "i1": ke + 2, "xp": o[ke + 2]}
        return (b2, None)
    if nx == "n19" and r in ("B", "M", "V"):   # 合図の日の引けで買う
        k0 = i0 - 1
        b2 = {**b, "i0": k0, "px": c[k0], "sd": s["date"][k0]}
        if r == "B":
            x_ = C["sim"].b3x({"sym": b["sym"], "in": s["date"][k0], "px": c[k0]})
            if not x_:
                return None
            b2 = {**b2, "i1": x_[0], "xp": x_[1]}
        return (b2, None)
    if nx == "n40" and r == "M":   # 上抜けから5日以内に終値がピボット（合図の前20日の高値）の3%下を割り、+5%に届いていなければ翌朝売る
        if i0 < 22:
            return (b, None)
        piv = max(h[i0 - 21:i0 - 1])
        for j in range(i0, min(i0 + 5, b["i1"] - 1, n - 1)):
            if c[j] < piv * 0.97 and max(h[i0:j + 1]) < px * 1.05:
                return ({**b, "i1": j + 1, "xp": o[j + 1]}, None)
        return (b, None)
    if nx == "n41" and r in ("M", "V"):   # 10日線の上を7週（35日）守った保有は、その後の10日線割れで売る
        if i0 + 35 >= b["i1"]:
            return (b, None)
        if any(sma(c, j, 10) is None or c[j] < sma(c, j, 10) for j in range(i0, i0 + 35)):
            return (b, None)
        for j in range(i0 + 35, b["i1"] - 1):
            if c[j] < sma(c, j, 10):
                return ({**b, "i1": j + 1, "xp": o[j + 1]}, None)
        return (b, None)
    if nx in ("n42", "n42h") and r in ("M", "V"):   # 買ってから最大の1日の下げを更新し、出来高が50日平均以上なら翌朝売る（n42h は半分）
        worst, hit = 0.0, None
        for j in range(i0 + 1, min(b["i1"] - 1, n - 1)):
            rj = c[j] / c[j - 1] - 1
            v50 = s["vol50"][j - 1] if s.get("vol50") else None
            if j >= i0 + 5 and rj < worst and v50 and s["v"][j] >= v50:
                hit = j
                break
            worst = min(worst, rj)
        if hit is None:
            return (b, None)
        if nx == "n42":
            return ({**b, "i1": hit + 1, "xp": o[hit + 1]}, None)
        b2 = floor_stop(b, s, px * (1 - STOP))
        if b2["i1"] <= hit + 1:
            return (b2, None)
        p = C["sim"](b2, half=C["xc"].c1, bear_rev=True)
        dh = s["date"][hit]
        if dh not in p:
            return (b2, p)
        sell = p[dh] * o[hit + 1] / c[hit] * (1 - C["COST"])
        return (b2, {d: (v if d <= dh else 0.5 * sell + 0.5 * v) for d, v in p.items()})
    if nx in ("n43a", "n43b") and r in ("M", "V"):   # 買って20日目に +5% に届いていない（n43a）・買値より下（n43b）なら翌朝売る
        j = i0 + 19
        if j + 1 >= b["i1"] or j + 1 >= n:
            return (b, None)
        bad = max(c[i0:j + 1]) < px * 1.05 if nx == "n43a" else c[j] < px
        return (({**b, "i1": j + 1, "xp": o[j + 1]} if bad else b), None)
    if nx == "n46" and r in ("M", "V"):   # 5EMA割れで1/3、10EMAで1/3、20EMAで残りを売る（翌朝の寄り付き）。損切りは−15%の逆指値
        e5, e10, e20 = ema(b["sym"], 5), ema(b["sym"], 10), ema(b["sym"], 20)
        cost = C["COST"]
        sh, cash, stage = (1 - cost) / px, 0.0, 0
        fl = px * (1 - STOP)
        path = {s["date"][i0]: sh * c[i0]}
        pend = 0
        j = i0
        while True:
            if pend:
                j += 1
                if j >= n:
                    break
                k_ = min(pend, 3 - stage)
                part = sh * k_ / (3 - stage)
                cash += part * o[j] * (1 - cost)
                sh -= part
                stage += k_
                pend = 0
                if stage >= 3:
                    path[s["date"][j]] = cash
                    return ({**b, "i1": j, "xp": o[j]}, path)
            else:
                j += 1
                if j >= n:
                    break
            if l[j] <= fl and sh > 0:
                cash += sh * min(o[j], fl) * (1 - cost)
                path[s["date"][j]] = cash
                return ({**b, "i1": j, "xp": min(o[j], fl)}, path)
            path[s["date"][j]] = cash + sh * c[j]
            if j + 1 >= n:
                break
            want = (1 if c[j] < e5[j] else 0) + (1 if c[j] < e10[j] else 0) + (1 if c[j] < e20[j] else 0)
            if c[j] < e20[j]:
                want = 3
            elif c[j] < e10[j]:
                want = max(want, 2)
            pend = max(0, want - stage)
            if j - i0 >= 500:
                pend = 3 - stage
        return ({**b, "i1": n - 1, "xp": c[n - 1]}, path)
    if nx in ("v1", "v2", "v2b", "v3", "v4") and r in ("B", "C", "M", "V"):
        return v_exit(nx, b, s)
    if nx == "n47" and r == "M":   # 損切りを最後の収縮の安値（買う前の10日の安値）の0.5ATR下に（−15%より深くしない）
        if i0 < 16:
            return (b, None)
        atr = sum(max(h[j], c[j - 1]) - min(l[j], c[j - 1]) for j in range(i0 - 14, i0)) / 14
        fl = max(px * (1 - STOP), min(l[i0 - 10:i0]) - 0.5 * atr)
        if fl >= px:
            fl = px * 0.99
        return (floor_stop(b, s, fl), None)
    return (b, None)


def earn_k(sym, s, lo, hi):
    """銘柄の日の番号 lo〜hi の間の決算の日（銘柄の日の番号）"""
    out = []
    for e in C["_earn"].get(sym, ()):
        if e >= len(C["days"]):
            continue
        k = kof(sym, C["days"][e])
        if k is not None and lo <= k <= hi:
            out.append(k)
    return out


def half_path(b, s, k_sell, at_close=True):
    """k_sell の日（引け、または翌朝の寄り）に半分を売った推移"""
    o, c = s["o"], s["c"]
    b2 = floor_stop(b, s, b["px"] * (1 - C["STOP"]))
    p = C["sim"](b2, half=C["xc"].c1, bear_rev=b2["rule"] not in ("G", "U", "K", "L", "EP", "SB"))
    dk = s["date"][k_sell]
    if dk not in p or b2["i1"] <= k_sell + (0 if at_close else 1):
        return (b2, p)
    sell = p[dk] * (1 - C["COST"]) if at_close else p[dk] * o[k_sell + 1] / c[k_sell] * (1 - C["COST"])
    cut = dk if at_close else s["date"][k_sell + 1]
    return (b2, {d: (v if d < cut else 0.5 * sell + 0.5 * v) if d != cut else (0.5 * sell + 0.5 * v) for d, v in p.items()})


def v_exit(nx, b, s):
    """V1〜V4（新分析ツールに当てる形）"""
    o, h, l, c, n = s["o"], s["h"], s["l"], s["c"], len(s["c"])
    i0, i1, px = b["i0"], b["i1"], b["px"]
    if nx == "v1":   # 決算の前日の引けで買値より下なら、その引けで売る（上なら持ったまま決算をまたぐ）
        for ke in earn_k(b["sym"], s, i0 + 2, i1):
            if c[ke - 1] < px:
                return ({**b, "i1": ke - 1, "xp": c[ke - 1]}, None)
        return (b, None)
    if nx in ("v2", "v2b"):   # 決算の反応の日（決算の日と翌日のうち値幅の大きい方）の安値を、その後の終値で割ったら翌朝売る
        for ke in earn_k(b["sym"], s, i0, i1 - 2):
            kr = max((ke, ke + 1), key=lambda k: (h[k] - l[k]) if k < n else -1)
            if kr + 1 >= n:
                continue
            if nx == "v2b":
                rg20 = sum(h[k] - l[k] for k in range(kr - 20, kr)) / 20
                if h[kr] - l[kr] < 2 * rg20:
                    continue
            for j in range(kr + 1, min(i1 - 1, n - 1)):
                if c[j] < l[kr]:
                    return ({**b, "i1": j + 1, "xp": o[j + 1]}, None)
        return (b, None)
    if nx == "v3":   # 買って20日以内に、QQQ が買った日より上なのに銘柄だけ買値の−5%以下なら翌朝売る
        q = C["qqq_by"]
        q0 = q.get(s["date"][i0])
        if not q0:
            return (b, None)
        for j in range(i0, min(i0 + 20, i1 - 1, n - 1)):
            qj = q.get(s["date"][j])
            if qj and qj > q0 and c[j] <= px * 0.95:
                return ({**b, "i1": j + 1, "xp": o[j + 1]}, None)
        return (b, None)
    if nx == "v4":   # 決算の前日の含み益÷過去4回の決算の反応の平均の値動き が1未満なら、決算の前日の引けで半分売る
        ks = earn_k(b["sym"], s, i0 + 2, i1)
        if not ks:
            return (b, None)
        ke = ks[0]
        past = earn_k(b["sym"], s, ke - 400, ke - 1)[-4:]
        mv = [max(abs(c[k] / c[k - 1] - 1), abs(c[k + 1] / c[k] - 1)) for k in past if k + 1 < n]
        if not mv:
            return (b, None)
        cush = c[ke - 1] / px - 1
        if cush / (sum(mv) / len(mv)) < 1:
            return half_path(b, s, ke - 1, at_close=True)
        return (b, None)
    return (b, None)


def next_earn(sym, d, n):
    """d の翌取引日から n 取引日以内の決算の日（days の日付）"""
    ks = C["_earn"].get(sym)
    k = C["di"].get(d)
    if not ks or k is None:
        return None
    j = bisect.bisect_right(ks, k)
    if j < len(ks) and ks[j] - k <= n:
        return C["days"][ks[j]]
    return None


def earn_in(sym, d, lo, hi):
    """d を0として lo〜hi 取引日の間に決算があるか"""
    ks = C["_earn"].get(sym)
    k = C["di"].get(d)
    if not ks or k is None:
        return False
    j = bisect.bisect_left(ks, k + lo)
    return j < len(ks) and ks[j] <= k + hi


# ---------- make: 見送り・買う順番・2倍ETF ----------
def permute(trs, rules, key):
    """同じ日に買う rules の候補どうしで、RS の値はそのまま、key の小さい順に並べ替える（ほかのルールとの順番は変えない）"""
    grp = {}
    for i, t in enumerate(trs):
        if t["rule"] in rules and not t.get("ghost"):
            grp.setdefault((t["in"], t.get("x") == "out"), []).append(i)
    out = list(trs)
    for ids in grp.values():
        if len(ids) < 2:
            continue
        rsv = sorted((trs[i]["rs"] for i in ids), reverse=True)
        order = sorted(ids, key=lambda i: key(trs[i]))
        for r_, i in zip(rsv, order):
            out[i] = {**trs[i], "rs": r_}
    return out


def nz(x, d=0.0):
    return d if x is None else x


def filt(nf, trs, sp):
    REV, TR = ("B", "C"), ("M", "V")
    for name in nf.split("+"):
        trs = _filt1(name, trs, sp, REV, TR)
    return trs


def _filt1(nm, trs, sp, REV, TR):
    if nm == "n2a":
        return [t for t in trs if t["rule"] != "C" or nz(feat(t, "qqq5"), 0) < 0]
    if nm == "n2b":
        def idio(t):
            r5, b, s5 = feat(t, "r5"), feat(t, "beta_sox"), feat(t, "sox5")
            return r5 is not None and b is not None and s5 is not None and r5 - b * s5 <= -0.10
        return [t for t in trs if t["rule"] != "C" or idio(t)]
    if nm == "n3a":
        return [t for t in trs if t["rule"] != "C" or (t.get("sd0") or t["sd"]) in C["CMANY"]]
    if nm == "n3b":
        return [t for t in trs if t["rule"] != "C" or (t.get("sd0") or t["sd"]) not in C["CTOO"]]
    if nm == "n4":
        return n4(trs, sp)
    if nm == "n6":
        return permute(trs, ("C",), lambda t: nz(feat(t, "r5"), 0))
    if nm == "n8a":
        return [t for t in trs if t["rule"] != "C" or nz(feat(t, "vr5"), 1) < 2.0]
    if nm == "n8b":
        return permute(trs, ("C",), lambda t: (nz(feat(t, "vr5"), 1) >= 1.0, -t["rs"]))
    if nm == "n10":
        return [t for t in trs if t["rule"] != "C" or not earn_in(t["sym"], t.get("sd0") or t["sd"], -5, 0)]
    if nm in ("n11", "n11b", "n12", "n13", "n14"):
        out = []
        for t in trs:
            if nm == "n11":
                k_ = nz(feat(t, "h52"), 0) * 100
            elif nm == "n11b":
                k_ = (t["rs"] // 5) * 1000 + nz(feat(t, "h52"), 0) * 100
            elif nm == "n12":
                k_ = nz(feat(t, "resid"), -99)
            elif nm == "n13":
                k_ = nz(feat(t, "r12_7"), -9) * 100
            else:
                k_ = t["rs"]
            out.append({**t, "rs": k_} if nm != "n14" else t)
        if nm == "n14":   # RS・残差・52週高値への近さ・売上の伸び の順位（全部の合図の中の百分位）の平均
            vals = {f_: sorted(x for x in (feat(t, f_) for t in trs) if x is not None) for f_ in ("resid", "h52", "rev")}
            rsv = sorted(t["rs"] for t in trs)
            def pr(v, arr):
                return bisect.bisect_left(arr, v) / max(1, len(arr))
            out = []
            for t in trs:
                ps = [pr(t["rs"], rsv)] + [pr(feat(t, f_), vals[f_]) for f_ in ("resid", "h52", "rev") if feat(t, f_) is not None]
                out.append({**t, "rs": 100 * sum(ps) / len(ps)})
        return out
    if nm == "n15a":
        return [{**t, "rs": t["rs"] - 1000} if t["rule"] in TR and feat(t, "rev") is not None and feat(t, "rev") < 0.10 else t for t in trs]
    if nm == "n15b":
        return permute(trs, TR, lambda t: -nz(feat(t, "rev"), -9))
    if nm == "n16":
        return permute(trs, TR, lambda t: -nz(feat(t, "vratio21"), 0))
    if nm == "n17":
        return [{**t, "rs": t["rs"] - 1000} if t["rule"] in TR and nz(feat(t, "max1d21"), 0) >= 0.15 else t for t in trs]
    if nm == "n18":
        return permute(trs, TR, lambda t: nz(feat(t, "fip"), 9))
    if nm in ("n20a", "n20b", "n20c"):
        f_, th = {"n20a": ("vol60", 0.6), "n20b": ("vol60", 0.8), "n20c": ("vol20", 0.8)}[nm]
        return [{**t, "no2x": True} if nz(feat(t, f_), 0) > th else t for t in trs]
    if nm in ("n22a", "n22b"):
        ms = (9,) if nm == "n22a" else (6, 7, 8, 9)
        return [{**t, "no2x": True} if int(t["in"][5:7]) in ms else t for t in trs]
    if nm in ("n23a", "n23b"):
        age = 182 if nm == "n23a" else 365
        out = []
        for t in trs:
            e = C["etf_of"].get(t["sym"])
            f0 = C["etf_first"].get(e) if e else None
            young = f0 and f0 <= t["in"] and (dt.date.fromisoformat(t["in"]) - dt.date.fromisoformat(f0)).days < age
            out.append({**t, "no2x": True} if young else t)
        return out
    if nm == "n24":
        nv = C["nvda_earn"]
        def near_nv(d):
            k = C["di"].get(d)
            if k is None:
                return False
            j = bisect.bisect_left(nv, k)
            return j < len(nv) and nv[j] - k <= 3
        return [{**t, "no2x": True} if near_nv(t["in"]) else t for t in trs]
    if nm == "p6a":   # 前回の優先6: 元の株の20日の自己相関がプラスのときだけ2倍ETF
        return [{**t, "no2x": True} if nz(feat(t, "ac20"), -1) <= 0 else t for t in trs]
    if nm == "p6sw":   # 前回の優先6: 2倍ETFで一定の日数を持ったら株に乗り換える（post で）
        return [{**t, "spath": t["path"]} for t in trs]
    if nm == "n21":   # 2倍ETFに替えた後で、決算の2日だけ株にする（post で）
        return [{**t, "spath": t["path"]} for t in trs]
    if nm in ("n44", "n44b", "n44c"):
        tgt, win = {"n44": (0.30, 126), "n44b": (0.40, 126), "n44c": (0.30, 63)}[nm]
        vv = C["soxvol"][win]
        return [{**t, "szm": t.get("szm", 1.0) * max(0.25, min(1.0, tgt / vv[t["sd"]])) if vv.get(t["sd"]) else t.get("szm", 1.0)} for t in trs]
    if nm == "n45a":
        return permute(trs, REV, lambda t: (nz(feat(t, "vr25"), 100) > 70, -t["rs"]))
    if nm == "n45b":
        return [t for t in trs if t["rule"] not in TR or nz(feat(t, "vr25"), 100) < 450]
    if nm == "n49":
        return [t for t in trs if t.get("x") != "out" or feat(t, "n49")]
    if nm == "n50":
        return [t for t in trs if t["rule"] not in TR or (feat(t, "n50") is not None and all(feat(t, "n50")))]
    if nm == "n50b":
        return [t for t in trs if t["rule"] not in TR or (feat(t, "n50") is not None and feat(t, "n50")[2])]
    if nm == "n52":
        return [t for t in trs if t["rule"] != "M" or (feat(t, "nbase") or 0) <= 2]
    if nm == "n53":
        out = []
        for t in trs:
            m = int(t["in"][5:7])
            if (m == 1 and t["rule"] in REV) or (m in (3, 6, 9, 12) and t["rule"] in TR):
                t = {**t, "rs": t["rs"] + 1000}
            out.append(t)
        return out
    if nm in ("ep", "sb"):   # N48・N51 の売買の並べ方（N51 は空き枠だけ: どの候補より後）
        if nm == "sb":
            return [{**t, "ai": False, "rs": -1e9, **({"x": "out"} if sp.get("outside") else {})} if t["rule"] == "SB" else t for t in trs]
        return trs
    raise KeyError(nm)


def n4(trs, sp):
    """寄りで−1%以上窓を開けた銘柄の割合が75日平均の2倍以上の日だけ、急落の底を2%下の指値で買う。ほかの日は合図の翌朝の寄り付きで買う"""
    st = C["stock_trades"]
    alt = st(sp["stop"], sp["rel8"], sp["xsell"], sp["close_stop"], sp["hotwait"], sp["c10"], sp["kx"], sp["tstop"], sp["pstop"], sp["m30"],
             sp["lim2"], sp["hadd"], sp["gem"], sp["stg"], sp["rr"], sp["bmid"], sp["c20"], delay=None, nx=sp.get("nx"))
    okx = lambda t: t["rule"] == "C" and (not t["x"] or (t["x"] == "out" and sp["outside"])) and not t.get("nflag")
    alt_by = {(t["sym"], t["sd0"]): t for t in alt if okx(t)}
    gd = C["GAPDAY"]
    out, seen = [], set()
    for t in trs:
        if t["rule"] != "C":
            out.append(t)
            continue
        key = (t["sym"], t.get("sd0"))
        a = alt_by.get(key)
        seen.add(key)
        if a is None or a["in"] in gd:
            out.append(t)
        else:
            out.append(a)
    for key, a in alt_by.items():
        if key not in seen and a["in"] not in gd:
            out.append(a)
    return out


def post(npost, trs, sp):
    if npost == "n21":   # 決算の日と翌日（反応の日）は2倍ETFをやめて株で持つ（前日の引けで替え、翌日の引けで戻す。片道0.1%を4回）
        drag, cost = C["drag"], C["COST"]
        out = []
        for t in trs:
            if t.get("L") != 2 or not t.get("spath"):
                out.append(t)
                continue
            sp_ = t["spath"]
            ks = C["_earn"].get(t["sym"], [])
            win = {C["days"][k] for k in ks if k < len(C["days"])} | {C["days"][k + 1] for k in ks if k + 1 < len(C["days"])}
            fee = drag[t["sym"]] / 252
            e, pr, pv, prev_in = 1 - cost, 1 - cost, {}, False
            for d in sorted(sp_):
                r_ = sp_[d] / pr - 1
                inw = d in win
                if inw != prev_in:
                    e *= (1 - cost) ** 2
                e = max(0.0, e * (1 + (1 if inw else 2) * r_) * (1 if inw else 1 - fee))
                pr, prev_in = sp_[d], inw
                pv[d] = e
            out.append({**t, "path": pv})
        return out
    if npost in ("v11d", "v11e", "v11f", "v11g"):   # 2026-12-09: 現実的な厳しめの点検（実際のETFの上げ・下げの倍率は1.97・2.01で、差は目減りに入っている）
        extra = {"v11d": 0.015, "v11e": 0.03, "v11f": 0.0, "v11g": 0.03}[npost]
        drag, cost = dict(C["drag"]), C["COST"]
        if npost in ("v11f", "v11g"):   # 目減りを、対応表（直近1年）と上場からの全期間の実測の悪い方に
            ud = json.load(open(os.path.join(os.path.expanduser("~/.cache/stock_backtest"), "results", "etf2x_updown.json")))
            for u_, r_ in ud.items():
                if u_ in drag:
                    drag[u_] = max(drag[u_], -r_["gap"])
        out = []
        for t in trs:
            if t.get("L") != 2 or not t.get("spath"):
                out.append(t)
                continue
            sp_ = t["spath"]
            fee = drag[t["sym"]] / 252 + extra / 252
            e, pr, pv = 1 - cost, 1 - cost, {}
            for d in sorted(sp_):
                r_ = sp_[d] / pr - 1
                e = max(0.0, e * (1 + 2 * r_) * (1 - fee))
                pr = sp_[d]
                pv[d] = e
            out.append({**t, "path": pv})
        return out
    if npost.startswith("v11"):   # 仮の2倍ETFに、上げの日×1.91・下げの日×2.12 の非対称と、年の費用（0・1.5・3%）を上乗せ
        extra = {"v11a": 0.0, "v11b": 0.015, "v11c": 0.03}[npost]
        drag, cost = C["drag"], C["COST"]
        out = []
        for t in trs:
            if t.get("L") != 2 or not t.get("spath"):
                out.append(t)
                continue
            sp_ = t["spath"]
            fee = drag[t["sym"]] / 252 + extra / 252
            e, pr, pv = 1 - cost, 1 - cost, {}
            for d in sorted(sp_):
                r_ = sp_[d] / pr - 1
                e = max(0.0, e * (1 + (1.91 if r_ > 0 else 2.12) * r_) * (1 - fee))
                pr = sp_[d]
                pv[d] = e
            out.append({**t, "path": pv})
        return out
    if npost.startswith("p6_"):   # 2倍ETFで n 取引日持ったら、その日の引けで株に乗り換える（片道0.1%を2回）
        nd, drag, cost = int(npost[3:]), C["drag"], C["COST"]
        out = []
        for t in trs:
            if t.get("L") != 2 or not t.get("spath"):
                out.append(t)
                continue
            sp_ = t["spath"]
            fee = drag[t["sym"]] / 252
            e, pr, pv = 1 - cost, 1 - cost, {}
            for q, d in enumerate(sorted(sp_)):
                r_ = sp_[d] / pr - 1
                lev_ = 2 if q <= nd else 1
                if q == nd + 1:
                    e *= (1 - cost) ** 2
                e = max(0.0, e * (1 + lev_ * r_) * (1 - fee if lev_ == 2 else 1))
                pr = sp_[d]
                pv[d] = e
            out.append({**t, "path": pv})
        return out
    raise KeyError(npost)


# ---------- 相場全体の日の集合 ----------
def build_daysets():
    days, di = C["days"], C["di"]
    sox, spx = series_on_days("^SOX"), series_on_days("^GSPC")
    sets = {}

    def ok(*xs):
        return all(x is not None for x in xs)
    # N25: SOX÷S&P500 が78週線（390日）より下
    ratio = [s / g if ok(s, g) else None for s, g in zip(sox, spx)]
    sets["n25"] = {days[k] for k in range(390, len(days)) if ok(*ratio[k - 389:k + 1]) and ratio[k] < sum(ratio[k - 389:k + 1]) / 390}
    # N26: SOX が200日線を50%以上上回る（その状態が10取引日続いた後）
    over = [k >= 199 and ok(*sox[k - 199:k + 1]) and sox[k] > 1.5 * sum(sox[k - 199:k + 1]) / 200 for k in range(len(days))]
    sets["n26"] = {days[k] for k in range(len(days)) if k >= 10 and all(over[k - 10:k + 1])}
    # N27: SOX の2年の上昇 − S&P500 の2年の上昇 が+100%以上（弱い版+50%）で、3か月前より大きい（加速）
    rel = [None] * len(days)
    for k in range(504, len(days)):
        if ok(sox[k], sox[k - 504], spx[k], spx[k - 504]):
            rel[k] = (sox[k] / sox[k - 504] - 1) - (spx[k] / spx[k - 504] - 1)
    for th, nm in ((1.0, "n27"), (0.5, "n27w")):
        sets[nm] = {days[k] for k in range(567, len(days)) if rel[k] is not None and rel[k - 63] is not None and rel[k] >= th and rel[k] > rel[k - 63]}
    # 2026-12-09: N27 の近い値（しきい値 +75%・+125%、加速を見る日数 21・126日、加速を見ない形）
    for th, lb, nm in ((0.75, 63, "n27m"), (1.25, 63, "n27h"), (0.4, 63, "n27v"), (0.6, 63, "n27x"), (1.0, 21, "n27a21"), (1.0, 126, "n27a126"), (1.0, 0, "n27n"), (0.5, 0, "n27wn")):
        sets[nm] = {days[k] for k in range(567, len(days)) if rel[k] is not None and (lb == 0 or rel[k - lb] is not None) and rel[k] >= th and (lb == 0 or rel[k] > rel[k - lb])}
    # N29: 上場から5年未満の監視銘柄の6か月の上昇（等金額平均）− 5年以上 が、2015〜2021年の上位20%以上
    syms = C["usyms"]
    first = C["first"]
    diff = {}
    for k in range(126, len(days), 5):
        d, d0 = days[k], days[k - 126]
        yg, od = [], []
        for sym in syms:
            a, b0 = kof(sym, d), kof(sym, d0)
            if a is None or b0 is None:
                continue
            r_ = C["data"][sym]["c"][a] / C["data"][sym]["c"][b0] - 1
            f0 = first.get(sym)
            if not f0:
                continue
            (yg if (dt.date.fromisoformat(d) - dt.date.fromisoformat(f0)).days < 5 * 365 else od).append(r_)
        if len(yg) >= 3 and len(od) >= 10:
            diff[k] = sum(yg) / len(yg) - sum(od) / len(od)
    th = pctile([v for k, v in diff.items() if "2015" <= days[k] <= "2021-12-31"], 0.8)
    sets["n29"] = set()
    last = None
    for k in range(len(days)):
        last = diff.get(k, last)
        if last is not None and th is not None and last >= th:
            sets["n29"].add(days[k])
    # N28: 監視銘柄のうち1年で発行株数が5%以上増えた会社の割合が、2015〜2021年の上位20%以上（SEC の株数がある銘柄だけ）
    share = {}
    for k in range(0, len(days), 21):
        d = days[k]
        n_, m_ = 0, 0
        for sym in syms:
            a, b0 = shares_at(sym, d), shares_at(sym, (dt.date.fromisoformat(d) - dt.timedelta(days=365)).isoformat())
            if a and b0:
                n_ += 1
                m_ += a / b0 - 1 >= 0.05
        if n_ >= 10:
            share[k] = m_ / n_
    th = pctile([v for k, v in share.items() if "2015" <= days[k] <= "2021-12-31"], 0.8)
    sets["n28"] = set()
    last = None
    for k in range(len(days)):
        last = share.get(k, last)
        if last is not None and th is not None and last >= th:
            sets["n28"].add(days[k])
    # N30: SOXL の売買代金（20日平均）が1年の最高を更新した日から20取引日（資金流入の記録の代わり）
    sv = json.load(open(L("SOXL_vol.json")))
    dv = {r[0]: r[1] * r[2] for r in sv}
    arr = [dv.get(d) for d in days]
    rec = set()
    for k in range(272, len(days)):
        w = [x for x in arr[k - 19:k + 1] if x]
        if len(w) < 15:
            continue
        a = sum(w) / len(w)
        prevs = []
        for j in range(k - 252, k):
            ww = [x for x in arr[j - 19:j + 1] if x]
            if len(ww) >= 15:
                prevs.append(sum(ww) / len(ww))
        if prevs and a > max(prevs):
            rec.add(k)
    sets["n30"] = {days[k + q] for k in rec for q in range(20) if k + q < len(days)}
    # 経済指標（発表の遅れを入れる）
    wsts = fred("WSTS_WW_3MMA", lambda m: add_month(m, 2, 8))      # 翌々月の8日ごろ（SIA の発表）
    ip = fred("IPG3344S", lambda m: add_month(m, 1, 17))           # 翌月の17日ごろ
    shp = fred("A34SVS", lambda m: add_month(m, 2, 5))              # 製造業の出荷・在庫（M3 の確報）: 翌々月の5日ごろ
    inv = {r[1]: r[2] for r in fred("A34STI", lambda m: add_month(m, 2, 5))}
    kor = fred("XTEXVA01KRM667S", lambda m: add_month(m, 1, 2))     # 韓国の輸出: 翌月1日
    phl = fred("NOCDFSA066MSFRBPHI", lambda m: add_month(m, 0, 20))  # フィラデルフィア連銀の新規受注（ISM の代わり）: その月の第3木曜ごろ

    def yoy_fall(hist, back=3):   # 最新の前年比が back か月前の前年比より低い
        y = yoy_list(hist)
        return len(y) > back and y[-1] is not None and y[-1 - back] is not None and y[-1] < y[-1 - back]
    sets["n31"] = dayset_from_monthly(wsts, lambda h: yoy_fall(h, 3))
    sets["n33"] = dayset_from_monthly(ip, lambda h: yoy_fall(h, 3))
    # N32: SOX の1年の上昇が3か月前より小さい（株が先に下げる）のに、世界の半導体売上の前年比はまだ3か月前より上
    wup = dayset_from_monthly(wsts, lambda h: not yoy_fall(h, 3) and len(h) > 15)
    sets["n32"] = {days[k] for k in range(315, len(days)) if days[k] in wup and ok(sox[k], sox[k - 252], sox[k - 63], sox[k - 315])
                   and sox[k] / sox[k - 252] < sox[k - 63] / sox[k - 315]}
    # N34: 出荷の前年比 − 在庫の前年比 がマイナス（電子・コンピューターの製造業。日本の統計の代わり）
    inv_y = {m: (inv[m] / inv[add_month(m, -12)] - 1) if inv.get(add_month(m, -12)) else None for m in inv}
    sh_d = {m: v for _, m, v in shp}
    shp_y = {m: (sh_d[m] / sh_d[add_month(m, -12)] - 1) if sh_d.get(add_month(m, -12)) else None for m in sh_d}
    rows34 = [(a, m, (shp_y[m] - inv_y[m]) if shp_y.get(m) is not None and inv_y.get(m) is not None else None) for a, m, _ in shp]
    sets["n34"] = dayset_from_monthly([r for r in rows34 if r[2] is not None], lambda h: h[-1] < 0)
    # N37: 韓国の輸出の前年比が3か月続けて下がった
    def k3(h):
        y = yoy_list(h)
        return len(y) > 4 and None not in y[-4:] and y[-1] < y[-2] < y[-3] < y[-4]
    sets["n37"] = dayset_from_monthly(kor, k3)
    # N39: 新規受注の3か月平均がマイナスで、その前の3か月平均より下
    sets["n39"] = dayset_from_monthly(phl, lambda h: len(h) >= 6 and sum(h[-3:]) / 3 < 0 and sum(h[-3:]) < sum(h[-6:-3]))
    # N36: 大手4社（MSFT・GOOGL・AMZN・META）の設備投資の合計が前の四半期より減った（4社の提出がそろった日から次の四半期まで）
    sets["n36"] = capex_set()
    return sets


def shares_at(sym, d):
    ex = extra(sym)
    rows = [r for r in ex.get("shares", []) if r[0] <= d]
    if not rows:
        return None
    dei = [r for r in rows if not r[1]]
    r = max(dei or rows, key=lambda r: (r[2], r[0]))
    if (dt.date.fromisoformat(d) - dt.date.fromisoformat(r[2])).days > 200:
        return None
    mult = 1.0
    for sd_, f in C["splits"].get(sym, {}).get("splits", []) if C["splits"].get(sym) else []:
        if r[2] < sd_ <= d:
            mult *= f
    return float(r[3]) * mult


_EX = {}


def extra(sym):
    if sym not in _EX:
        p = os.path.join(C["cache"], "onkabu_fund_extra", sym + ".json")
        _EX[sym] = json.load(open(p)) if os.path.exists(p) else {}
    return _EX[sym]


def quarterly(rows):
    """[(提出日, 始め, 終わり, 値)]（四半期と年初からの累計）→ {四半期の終わり: (提出日, 3か月の値)}"""
    by = {}
    for filed, start, end, val in rows:
        if not start:
            continue
        nd = (dt.date.fromisoformat(end) - dt.date.fromisoformat(start)).days
        by.setdefault((start, end), (filed, val, nd))
        if filed < by[(start, end)][0]:
            by[(start, end)] = (filed, val, nd)
    q = {}
    for (start, end), (filed, val, nd) in by.items():
        if 80 <= nd <= 100:
            q[end] = (filed, val)
    for (start, end), (filed, val, nd) in by.items():   # 累計から引く（年初〜6か月・9か月・12か月）
        if nd > 100 and end not in q:
            prev = [(e, v) for (s0, e), v in by.items() if s0 == start and e < end and (dt.date.fromisoformat(end) - dt.date.fromisoformat(e)).days < 100]
            if prev:
                e2, (f2, v2, _) = max(prev, key=lambda x: x[0])
                q[end] = (max(filed, f2), val - v2)
    return q


def capex_set():
    qs = {s: quarterly(extra(s).get("capex", [])) for s in ("MSFT", "GOOGL", "AMZN", "META")}
    # 四半期の終わりを暦の四半期にまとめる
    agg = {}
    for s, q in qs.items():
        for end, (filed, v) in q.items():
            e = dt.date.fromisoformat(end)
            if e.day < 20:   # 月の初めに終わる会計（52・53週）は前の月の終わりとみなす
                e = e - dt.timedelta(days=e.day + 1)
            key = (e.year, (e.month - 1) // 3)
            agg.setdefault(key, {})[s] = (filed, abs(v))
    rows = []
    for key in sorted(agg):
        a = agg[key]
        if len(a) == 4:
            rows.append((max(f for f, _ in a.values()), key, sum(v for _, v in a.values())))
    marks = []
    for i in range(1, len(rows)):
        y, q = rows[i][1]
        if rows[i - 1][1] == ((y, q - 1) if q else (y - 1, 3)):
            marks.append((rows[i][0], rows[i][2] <= rows[i - 1][2]))
    marks.sort()
    out, j, on = set(), 0, False
    for d in C["days"]:
        while j < len(marks) and marks[j][0] <= d:
            on = marks[j][1]
            j += 1
        if on:
            out.add(d)
    C["capex_rows"] = rows
    return out


# ---------- setup ----------
FORMS_HELP = {}


def setup(G_):
    C.update(G_)
    C["xc"] = G_["xc"]
    data, days = C["data"], C["days"]
    C["sox_by"] = closes("^SOX")
    C["qqq_by"] = closes("QQQ")
    # 監視銘柄（テーマの外でない合図の出た銘柄）
    C["usyms"] = sorted({b["sym"] for b in C["base"] if b.get("x") != "out" and b["rule"] in ("B", "C", "M", "V")})
    sp_ = json.load(open(os.path.join(C["cache"], "onkabu_fund_extra", "_splits.json")))
    C["splits"] = sp_
    C["first"] = {}
    for sym in C["usyms"]:
        f0 = (sp_.get(sym) or {}).get("first")
        d0 = data[sym]["date"][0]
        C["first"][sym] = f0 or (d0 if d0 > "2000-01-01" else "1990-01-01")
    # N3: 急落の底の合図の数（合図の日ごと）
    cnt = {}
    for b in C["base"]:
        if b["rule"] == "C" and not b.get("nflag"):
            d = data[b["sym"]]["date"][b["i0"] - 1]
            cnt[d] = cnt.get(d, 0) + 1
    arr = [cnt.get(d, 0) for d in days]
    C["CMANY"] = {days[k] for k in range(55, len(days)) if arr[k] and arr[k] >= 1.75 * max(1e-9, sum(arr[k - 55:k]) / 55)}
    C["CTOO"] = {days[k] for k in range(100, len(days)) if arr[k] and arr[k] >= 7 * max(1e-9, sum(arr[k - 100:k]) / 100)}
    # N4: 寄りで−1%以上窓を開けた銘柄の割合（監視銘柄の外も含む全部の銘柄）
    share = []
    for k, d in enumerate(days):
        n_, m_ = 0, 0
        for sym, s in data.items():
            j = pos(sym).get(d)
            if j is None or j < 1 or s["c"][j - 1] < 5:
                continue
            n_ += 1
            m_ += s["o"][j] / s["c"][j - 1] - 1 <= -0.01
        share.append(m_ / n_ if n_ >= 50 else None)
    C["GAPDAY"] = {days[k] for k in range(75, len(days)) if share[k] is not None and None not in share[k - 75:k]
                   and share[k] >= 2 * sum(share[k - 75:k]) / 75}
    # N24: NVIDIA の決算の日
    C["nvda_earn"] = C["_earn"].get("NVDA", [])
    # N23: 2倍ETFの上場日
    tab = json.load(open(os.path.join(os.path.dirname(C["OUTDIR"].rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    C["etf_of"] = {s: x["etf"] for s, x in tab.items() if isinstance(x, dict) and x.get("etf")}
    C["etf_first"] = json.load(open(L("etf2x_first.json")))
    # N44: SOX の実現の値動き（年率）
    sx = series_on_days("^SOX")
    C["soxvol"] = {}
    for win in (63, 126):
        vv = {}
        for k in range(win + 1, len(days)):
            r_ = [sx[j] / sx[j - 1] - 1 for j in range(k - win + 1, k + 1) if sx[j] and sx[j - 1]]
            x = std(r_)
            if x:
                vv[days[k]] = x * math.sqrt(252)
        C["soxvol"][win] = vv
    # N52: ミネルヴィニの合図の日（銘柄ごと）
    C["msig"] = {}
    for b in C["base"]:
        if b["rule"] == "M":
            C["msig"].setdefault(b["sym"], []).append(b["i0"] - 1)
    # 相場全体の日の集合 → SKIPSET・KD
    sets = build_daysets()
    import sys
    for k, v in sets.items():
        C["SKIPSET"]["N_" + k] = v
        C["KD"]["N_" + k] = v
        n15 = sum(1 for d in v if d >= "2015-01-01")
        print(f"N の守りの日 {k}: 2015年〜 {n15}日（{n15 / max(1, sum(1 for d in days if d >= '2015-01-01')):.0%}）", file=sys.stderr)
    print(f"N3 合図の多い日 {len(C['CMANY'])}・多すぎる日 {len(C['CTOO'])}、N4 窓の多い日 {len(C['GAPDAY'])}、大手4社の設備投資の四半期 {len(C.get('capex_rows', []))}", file=sys.stderr)

    F = {}
    def f(code, label, spec):
        F[f"{code} {label}"] = spec
    f("N1", "速く上げた順張り（15日以内に+20%）は買って40日は損切り以外で売らない", {"nx": "n1"})
    f("N1", "（近い値）+15%・30日", {"nx": "n1b"})
    f("N1", "（近い値）+25%・50日", {"nx": "n1c"})
    f("N2", "急落の底をQQQも5日で下げた日だけ買う", {"nf": "n2a"})
    f("N2", "急落の底を銘柄だけの下げ（5日−β×SOXの5日が−10%以下）だけ買う", {"nf": "n2b"})
    f("N3", "急落の底の合図の数が55日平均の1.75倍以上の日だけ買う", {"nf": "n3a"})
    f("N3", "急落の底の合図の数が100日平均の7倍以上の日は見送る", {"nf": "n3b"})
    f("N4", "寄りの窓の下げが多い日だけ2%下の指値・ほかの日は翌朝の寄り付きで買う", {"nf": "n4"})
    if os.environ.get("OPT_NIDEAS", "").find("N5") >= 0:
        f("N5", "急落の底の下げの基準を60日の標準偏差×√5×2.5に", {"n5": True})
    f("N6", "急落の底どうしは5日の下落率の大きい順", {"nf": "n6"})
    f("N7", "急落の底を5日線の前でも+10%の指値で売る", {"nx": "n7a"})
    f("N7", "急落の底を+10%か10日目まで持つ（5日線では売らない）", {"nx": "n7b"})
    f("N7", "急落の底をRSI(2)>70で売る（5日線の代わり）", {"nx": "n7c"})
    f("N8", "急落の底の下げの5日の出来高が50日平均の2倍以上なら見送る", {"nf": "n8a"})
    f("N8", "急落の底どうしは下げの5日の出来高が50日平均より少ない方を先に", {"nf": "n8b"})
    f("N9", "決算の5日前以内の急落の底は決算の反応の日の翌朝まで持つ", {"nx": "n9"})
    f("N10", "下げの5日の間に決算があった急落の底は見送る", {"nf": "n10"})
    f("N11", "同じ日の候補を52週高値への近さの順（RSの代わり）", {"nf": "n11"})
    f("N11", "RSが5の幅で同じなら52週高値への近さの順", {"nf": "n11b"})
    f("N12", "QQQで回帰した残差の勢いの順（RSの代わり）", {"nf": "n12"})
    f("N13", "12〜7か月前の上昇の順（RSの代わり）", {"nf": "n13"})
    f("N14", "RS・残差・52週高値への近さ・売上の伸びの順位の平均の順", {"nf": "n14"})
    f("N15", "売上の前年比+10%未満の順張りを後回し", {"nf": "n15a"})
    f("N15", "順張りどうしは売上の伸びの大きい順", {"nf": "n15b"})
    f("N16", "順張りどうしは21日の出来高÷1年の出来高の大きい順", {"nf": "n16"})
    f("N17", "21日の最大の1日の上げが+15%以上の順張りを後回し", {"nf": "n17"})
    f("N18", "順張りどうしはFIP（少しずつ上げた）の順", {"nf": "n18"})
    f("N19", "押し目・ミネルヴィニ・新高値V2を合図の日の引けで買う", {"nx": "n19"})
    f("N20", "60日の値動き（年率）60%超の銘柄は2倍ETFでなく株で買う", {"nf": "n20a"})
    f("N20", "60日の値動き（年率）80%超の銘柄は株で買う", {"nf": "n20b"})
    f("N20", "20日の値動き（年率）80%超の銘柄は株で買う", {"nf": "n20c"})
    f("N21", "決算の日と翌日は2倍ETFをやめて株で持つ", {"nf": "n21", "npost": "n21"})
    f("N22", "9月は2倍ETFを使わず株で買う", {"nf": "n22a"})
    f("N22", "6〜9月は2倍ETFを使わず株で買う", {"nf": "n22b"})
    f("N23", "上場から6か月未満の2倍ETFは使わず株で買う", {"nf": "n23a"})
    f("N23", "上場から12か月未満の2倍ETFは使わず株で買う", {"nf": "n23b"})
    f("N24", "NVIDIAの決算の3取引日前からは2倍ETFで新しく買わない", {"nf": "n24"})
    for k, lab in (("n25", "SOX÷S&P500が78週線より下の"), ("n26", "SOXが200日線を50%以上上回る"), ("n27", "SOXの2年の上昇がS&P500より+100%以上で加速している"),
                   ("n27w", "SOXの2年の上昇がS&P500より+50%以上で加速している"), ("n28", "監視銘柄のうち発行株数が1年で5%以上増えた会社の割合が多い"),
                   ("n29", "若い会社（上場5年未満）が古い会社より上がっている"), ("n30", "SOXLの売買代金が1年の最高を更新して20日以内の（資金流入の記録の代わり）"),
                   ("n31", "世界の半導体売上（WSTS）の前年比が3か月前より低い"), ("n32", "SOXの1年の上昇が鈍り、半導体売上の前年比はまだ上向きの"),
                   ("n33", "半導体の鉱工業生産の前年比が3か月前より低い"), ("n34", "電子・コンピューターの出荷の伸び−在庫の伸びがマイナスの"),
                   ("n36", "大手4社の設備投資が前の四半期より減った"), ("n37", "韓国の輸出の前年比が3か月続けて下がった"),
                   ("n39", "新規受注（フィラデルフィア連銀、ISMの代わり）の3か月平均がマイナスで下がっている")):
        code = "N" + "".join(ch for ch in k[1:] if ch.isdigit())
        f(code, f"{lab}日は2倍ETFを使わない", {"etf": "reg_not_N_" + k})
        f(code, f"{lab}日は保有2銘柄まで", {"half_in": "N_" + k})
        f(code, f"{lab}日はテーマを買わない", {"skip": ("N_" + k, "theme")})
    f("N25", "SOX÷S&P500が78週線より下の日は保有3銘柄まで", {"half_in": "N_n25", "half_n": 3})
    if "N27X" in os.environ.get("OPT_NIDEAS", ""):   # 2026-12-09: N27 の近い値（1つ目の一覧で良かったので確かめる）
        for k, lab in (("n27m", "（近い値）SOXの2年の上昇がS&P500より+75%以上で加速している"), ("n27h", "（近い値）+125%以上で加速している"),
                       ("n27v", "（近い値）+40%以上で加速している"), ("n27x", "（近い値）+60%以上で加速している"),
                       ("n27a21", "（近い値）+100%以上で1か月前より大きい"), ("n27a126", "（近い値）+100%以上で6か月前より大きい"),
                       ("n27n", "（近い値）+100%以上（加速は見ない）の"), ("n27wn", "（近い値）+50%以上（加速は見ない）の")):
            f("N27", f"{lab}日は2倍ETFを使わない", {"etf": "reg_not_N_" + k})
            f("N27", f"{lab}日は保有2銘柄まで", {"half_in": "N_" + k})
    f("V1", "決算の前日の引けで買値より下なら売る（上なら決算をまたぐ）", {"nx": "v1"})
    f("V2", "決算の反応の日の安値を終値で割ったら翌朝売る", {"nx": "v2"})
    f("V2", "同じ（反応の日の値幅が20日平均の2倍以上のときだけ）", {"nx": "v2b"})
    f("V3", "買って20日以内にQQQが上なのに銘柄だけ−5%以下なら売る", {"nx": "v3"})
    f("V4", "決算の前日の含み益÷過去の決算の平均の値動きが1未満なら半分売る", {"nx": "v4"})
    f("V11", "（点検）仮の2倍ETFに上げ×1.91・下げ×2.12の非対称を入れる", {"nf": "p6sw", "npost": "v11a"})
    f("V11", "（点検）同じ非対称に年1.5%の費用を足す", {"nf": "p6sw", "npost": "v11b"})
    f("V11", "（点検）同じ非対称に年3%の費用を足す", {"nf": "p6sw", "npost": "v11c"})
    f("V11", "（点検・比べる用）2倍ETFを使わない", {"etf": "none"})
    if "V11X" in os.environ.get("OPT_NIDEAS", ""):   # 2026-12-09: 現実的な厳しめの点検
        f("V11", "（点検）2倍ETFの費用を年1.5%足す（非対称なし）", {"nf": "p6sw", "npost": "v11d"})
        f("V11", "（点検）2倍ETFの費用を年3%足す（非対称なし）", {"nf": "p6sw", "npost": "v11e"})
        f("V11", "（点検）2倍ETFの目減りを直近1年と上場からの実測の悪い方に", {"nf": "p6sw", "npost": "v11f"})
        f("V11", "（点検）目減りを実測の悪い方にして年3%足す", {"nf": "p6sw", "npost": "v11g"})
    f("P6", "（前回の優先6）2倍ETFは元の株の20日の自己相関がプラスのときだけ", {"nf": "p6a"})
    for nd in (5, 10, 20):
        f("P6", f"（前回の優先6）2倍ETFで{nd}取引日持ったら株に乗り換える", {"nf": "p6sw", "npost": f"p6_{nd}"})
    f("N40", "ミネルヴィニで上抜けから5日以内にピボットの3%下を割り+5%に届いていなければ売る", {"nx": "n40"})
    f("N41", "10日線の上を7週守った順張りは10日線割れで売る", {"nx": "n41"})
    f("N42", "順張りで買ってからの最大の1日の下げを出来高を伴って更新したら売る", {"nx": "n42"})
    f("N42", "同じ（半分だけ売る）", {"nx": "n42h"})
    f("N43", "順張りで買って20日で+5%に届かなければ売る", {"nx": "n43a"})
    f("N43", "順張りで買って20日目に買値より下なら売る", {"nx": "n43b"})
    f("N44", "SOXの126日の値動きが年30%を超えたら1銘柄の金額を目標÷実際に（最小1/4）", {"nf": "n44"})
    f("N44", "（近い値）目標40%", {"nf": "n44b"})
    f("N44", "（近い値）63日・目標30%", {"nf": "n44c"})
    f("N45", "押し目・急落の底どうしはボリュームレシオ70%以下を先に", {"nf": "n45a"})
    f("N45", "ボリュームレシオ450%以上の順張りを見送る", {"nf": "n45b"})
    f("N46", "順張りを5EMA割れで1/3・10EMAで1/3・20EMAで残りを売る", {"nx": "n46"})
    f("N47", "ミネルヴィニの損切りを最後の収縮の安値の0.5ATR下に（−15%より深くしない）", {"nx": "n47"})
    if os.environ.get("OPT_NIDEAS", "").find("N48") >= 0:
        f("N48", "5つ目のルール: 決算の窓（+10%・出来高2倍・直前30日+10%以下・売上+25%以上）", {"rules": ("B", "C", "M", "V", "EP"), "nf": "ep"})
    if os.environ.get("OPT_OUTSIDE") == "1":
        f("N49", "テーマの外の候補を1・3・6か月で+30%以上・10日線と20日線の差3%以内に絞る", {"nf": "n49"})
    f("N50", "順張りの上抜けに、3日続けて上げていない・前日が狭い値幅か陰線・終値が値幅の上25%以内を足す", {"nf": "n50"})
    f("N50", "（一部）終値が値幅の上25%以内だけ", {"nf": "n50b"})
    if os.environ.get("OPT_NIDEAS", "").find("N51") >= 0:
        f("N51", "空き枠で4%の上抜けを買い、5日で売る（+8%で利確）", {"rules": ("B", "C", "M", "V", "SB"), "nf": "sb"})
    f("N52", "ミネルヴィニを上昇の始まりから1つ目・2つ目のベースに限る", {"nf": "n52"})
    f("N53", "1月は押し目・急落の底を、四半期末の月は順張りを先に買う", {"nf": "n53"})
    for k_ in list(F):
        if "＋" in k_ or ";" in k_:
            raise ValueError(k_)
    return F
