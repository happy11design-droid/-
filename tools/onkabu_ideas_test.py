#!/usr/bin/env python3
"""恩株ツール: 株ブログ・投資記事からの改善策（O1〜O38）と、両方のツールの案のうち恩株ツールで確かめるもの（V1〜V18）の検証
（2026-12-09 ユーザーの指示「検証できてない案件は全て検証して」。案の一覧は reports/株ブログと投資記事からの改善策.md の付録A）

比べる相手はいつも今の採用ルール（4,500ドル・1銘柄・2倍で55.7%を売って恩株・−30%・189取引日・6か月の上昇が大きい順・
待っている現金はQQQ、QQQの税・手数料込み）。4つの期間（2015〜2020年／2021年〜／2015年〜NVDAを除く／2019年〜NVDAを除く）。
「採用の候補」は、4つの期間すべてで年率と最大下落率の両方が今のルールより良い形だけ（CLAUDE.md）。

使い方:
  python3 tools/onkabu_ideas_test.py base               # 今のルールが前と同じ数字になるか
  python3 tools/onkabu_ideas_test.py run [--only O1,O5] [--out ファイル]   # 案を全部（または一部）回して表にする
  python3 tools/onkabu_ideas_test.py check [--out ファイル]   # 点検の項目（V8・V9・V10・V13・V14・V15・V16・V18）
"""
import argparse
import bisect
import datetime as dt
import json
import math
import os
import statistics as st
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import backtest_onkabu_search as bs
import backtest_onkabu_fast as bfast
import onkabu_lib as ol
import onkabu_sim as sim
import onkabu_ledger_test as lt
import onkabu_next_test as nt
from backtest_lib import DEFAULT_CACHE, load_prices, load_members, is_member

G = nt.G
CACHE = DEFAULT_CACHE


# ---------- 準備: 特徴を足す ----------
def _sma(x, n):
    return ol.sma(np.asarray(x, float), n)


def _series(path_json):
    d = json.load(open(path_json))
    if isinstance(d, dict) and "date" in d:
        return dict(zip(d["date"], d["c"]))
    return {r[0]: r[1] for r in d}


def _fred(name):
    out = {}
    for line in open(os.path.join(CACHE, "long", "index", name + ".csv")):
        a = line.strip().split(",")
        if len(a) >= 2 and a[0][:2] in ("19", "20"):
            try:
                out[a[0]] = float(a[1])
            except ValueError:
                pass
    return out


def _splits_all():
    p = os.path.join(CACHE, "onkabu_fund_extra", "_splits.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def setup():
    spy, feats, qqq = nt.setup()
    t0 = time.time()
    spy_c = np.array(spy["c"], float)
    spy_pos = {d: k for k, d in enumerate(spy["date"])}
    G["spy_pos"] = spy_pos
    earn = json.load(open(os.path.join(CACHE, "earnings.json")))
    uni = json.load(open(os.path.join(CACHE, "universe.json")))
    uni.update({k: v for k, v in json.load(open(os.path.join(CACHE, "industry_extra.json"))).items() if k not in uni})
    members = load_members(CACHE)
    for s, f in feats.items():
        d = load_prices(CACHE, s)
        n = len(f["c"])
        f["h"] = np.array(d["h"][:n], float)
        f["v"] = np.array(d["v"][:n], float)
        c, h, l = f["c"], f["h"], f["l"]
        pc = np.insert(c[:-1], 0, c[0])
        tr = np.maximum(h - l, np.maximum(abs(h - pc), abs(l - pc)))
        f["atr42"] = _sma(tr, 42)
        f["tr"] = tr
        f["v50"] = _sma(f["v"], 50)
        f["ma25r"] = c / _sma(c, 25)
        f["ma50v"] = _sma(c, 50)
        r = np.full(n, np.nan)
        r[252:] = c[126:-126] / c[:-252] - 1
        f["r252_127"] = r                       # 12か月前〜6か月前の上昇
        with np.errstate(divide="ignore", invalid="ignore"):
            l12 = np.full(n, np.nan)
            l12[252:] = np.log(c[252:] / c[:-252])
            l6 = np.full(n, np.nan)
            l6[126:] = np.log(c[126:] / c[:-126])
            f["share6"] = np.where(l12 > 0, l6 / l12, np.nan)   # 12か月の上昇のうち直近6か月の割合
        # 2026-12-09（前回の優先7 上がり方）: 静かな月（直近21日の日々の値動き÷126日の日々の値動き）・直近21日の最大の1日の上げ・直近90日に+15%の日
        lr1 = np.full(n, np.nan)
        lr1[1:] = np.log(c[1:] / c[:-1])
        sd21 = np.full(n, np.nan)
        sd126 = np.full(n, np.nan)
        mx21 = np.full(n, np.nan)
        b15 = np.zeros(n, bool)
        for i in range(127, n):
            sd21[i] = np.std(lr1[i - 20:i + 1])
            sd126[i] = np.std(lr1[i - 125:i + 1])
            mx21[i] = np.exp(np.max(lr1[i - 20:i + 1])) - 1
            b15[i] = bool((np.exp(lr1[max(1, i - 89):i + 1]) - 1 >= 0.15).any())
        with np.errstate(divide="ignore", invalid="ignore"):
            f["quiet"] = sd21 / sd126
        f["max21"] = mx21
        f["big15"] = b15
        f["vr60_252"] = _sma(f["v"], 60) / _sma(f["v"], 252)
        v126 = _sma(f["v"], 126)
        prev252 = np.full(n, np.nan)
        prev252[126:] = _sma(f["v"], 252)[:-126]
        f["vr126p"] = v126 / prev252             # 直近6か月の出来高÷その前の1年
        # 前の52週高値の更新からの日数（今日を除く）
        gap = np.full(n, np.nan)
        last = -1
        for i in range(n):
            if last >= 0:
                gap[i] = i - last
            if f["nh"][i]:
                last = i
        f["nh_gap"] = gap
        # 決算の反応の日（決算日かその翌日のうち、寄り付きの窓が大きい方。時刻が分かれば時刻で）
        D = f["date"]
        pos = f["_pos"]
        rx = []
        for ed, tm in earn.get(s, []):
            i = pos.get(ed)
            if i is None:
                j = bisect.bisect_left(D, ed)
                if j >= n:
                    continue
                i = j
                rx.append(i)
                continue
            if tm == "time-pre-market":
                rx.append(i)
            elif tm == "time-after-hours":
                if i + 1 < n:
                    rx.append(i + 1)
            elif i >= 1:
                g0 = abs(f["o"][i] / c[i - 1] - 1)
                g1 = abs(f["o"][i + 1] / c[i] - 1) if i + 1 < n else 0
                rx.append(i if g0 >= g1 else i + 1)
        rx = sorted(set(x for x in rx if 2 <= x < n))
        f["rx"] = np.array(rx, int)
        # 直近の決算（窓が終わったもの）の市場を引いた3日の上昇（EAR）と、126日の上昇のうち決算の3日の割合
        ear = np.full(n, np.nan)
        esh = np.full(n, np.nan)
        lc = np.log(c)
        sc_ = np.array([spy_c[spy_pos[x]] if x in spy_pos else np.nan for x in D])
        for a_, b_ in zip(rx, list(rx[1:]) + [n + 1]):
            if a_ + 1 >= n or a_ - 2 < 0:
                continue
            v_ = (c[a_ + 1] / c[a_ - 2]) - (sc_[a_ + 1] / sc_[a_ - 2])
            ear[a_ + 1:min(b_ + 1, n)] = v_
        rxa = np.array(rx, int)
        for i in range(260, n):
            tot = lc[i] - lc[i - 126]
            if not tot > 0:
                continue
            m = rxa[(rxa - 2 >= i - 126) & (rxa + 1 <= i)]
            esh[i] = sum(lc[x + 1] - lc[x - 2] for x in m) / tot
        f["ear"] = ear
        f["esh"] = esh
        # 上場からの日数（株価の最初の日から。2013年より前から株価がある会社は10年以上とみなす）
        f["first"] = D[0]
        sp_ = _splits_all().get(s)
        if sp_ and sp_.get("first"):
            f["first"] = sp_["first"]   # Yahoo の最初の取引日（株価のキャッシュは2013年からなので）
        info = uni.get(s, {})
        f["sector"] = info.get("sector")
        f["industry"] = info.get("industry")
    # 業種（セクター・インダストリー）の等金額平均の指数（その日の構成銘柄だけ）
    dates = spy["date"]
    for key in ("sector", "industry"):
        groups = {}
        for s, f in feats.items():
            if f[key]:
                groups.setdefault(f[key], []).append(s)
        idx = {}
        for g, syms in groups.items():
            lv = np.ones(len(dates))
            cnt = np.zeros(len(dates))
            for k in range(1, len(dates)):
                rs = []
                d0, d1 = dates[k - 1], dates[k]
                for s in syms:
                    f = feats[s]
                    i1 = f["_pos"].get(d1)
                    if i1 is None or i1 < 1 or f["date"][i1 - 1] != d0 or not f["member"][i1]:
                        continue
                    rs.append(f["c"][i1] / f["c"][i1 - 1] - 1)
                lv[k] = lv[k - 1] * (1 + (sum(rs) / len(rs) if rs else 0.0))
                cnt[k] = len(rs)
            idx[g] = (lv, cnt)
        G[key + "_idx"] = idx
    # 金利（FF金利の誘導目標の上限）・SPYの下げ・底からの日数
    ff = _fred("DFEDTARU")
    ffl = {}
    last = None
    for d in dates:
        last = ff.get(d, last)
        ffl[d] = last
    G["ff"] = ffl
    hi = ol.roll_max(spy_c, 252)
    dd = spy_c / hi - 1
    bear, state = {}, False
    peak = spy_c[0]
    for k, d in enumerate(dates):
        if dd[k] <= -0.20:
            state = True
            peak = hi[k]
        if state and spy_c[k] >= peak:
            state = False
        bear[d] = state
    G["bear"] = bear   # 1年の高値から−20%以上下げてから、その高値を取り戻すまで
    # −20%以上の下げの底（底から+20%戻った日に「底だった」と分かる）から2年以内か
    post = {}
    low_k, in_dd, known = None, False, []
    run_hi = spy_c[0]
    for k, d in enumerate(dates):
        run_hi = max(run_hi, spy_c[k])
        if spy_c[k] / run_hi - 1 <= -0.20:
            in_dd = True
            if low_k is None or spy_c[k] < spy_c[low_k]:
                low_k = k
        if in_dd and low_k is not None and spy_c[k] >= spy_c[low_k] * 1.20:
            known.append((k, low_k))
            in_dd, run_hi = False, spy_c[k]
            low_k = None
        elif in_dd and low_k is not None and spy_c[k] < spy_c[low_k]:
            low_k = k
        ok = False
        for kk, lk in known:
            if kk <= k and (dt.date.fromisoformat(d) - dt.date.fromisoformat(dates[lk])).days <= 730:
                ok = True
        post[d] = ok
    G["post_bottom"] = post
    G["bottoms"] = [(dates[kk], dates[lk]) for kk, lk in known]
    irx = _series(os.path.join(CACHE, "long", "index", "^IRX_full.json"))
    G["irx"] = irx
    sox = load_prices(CACHE, "^SOX")
    G["sox"] = dict(zip(sox["date"], sox["c"]))
    G["spy_c"] = spy_c
    G["spy_ma50"] = ol.sma(spy_c, 50)
    G["spy_hi"] = hi
    print(f"特徴の準備 {time.time() - t0:.0f}秒", file=sys.stderr)
    return spy, feats, qqq


# ---------- 回す ----------
def run1(cond, kw=None, want_curve=False):
    days, sbd, fs = nt.period_inputs(cond)
    kw = dict(kw or {})
    cfg = {**lt.CFG, **{k: kw.pop(k) for k in list(kw) if k in lt.CFG}}
    r = sim.simulate(fs, days, sbd, cash_px=G["qqq"], seed=0, collect=True, qtax=True, **cfg, **kw)
    c, m = sim.metrics(r["curve"], days)
    out = {"cagr": c, "mdd": m, "log": r["log"], "n_onk": r["n_onk"]}
    if want_curve:
        out["curve"], out["days"] = r["curve"], days
    return out


def run4(kw=None, want_curve=False):
    return [run1(c, kw, want_curve) for c in bs.CONDS]


# ---------- 案の部品 ----------
def F(s):
    return G["feats"][s]


def kb(p, s):   # 買った日の特徴の番号
    return F(s)["_pos"][p["d0"]]


def spy_k(d):
    return G["spy_pos"].get(d)


def chain_exit(*fns):   # exit_fn をつなぐ（最初に売りを返したもの）
    def fn(s, d, k, p, t):
        for f_ in fns:
            r = f_(s, d, k, p, t)
            if r is not None:
                return r
        return None
    return fn


def chain_onk(*fns):
    def fn(s, d, k, info):
        for f_ in fns:
            r = f_(s, d, k, info)
            if r:
                return r
        return 0
    return fn


def finite(x):
    return x == x and x is not None and abs(x) != float("inf")


# 決算の反応の日
def next_rx(s, k):
    rx = F(s)["rx"]
    j = bisect.bisect_right(rx, k)
    return int(rx[j]) if j < len(rx) else None


def last_rx(s, k):
    rx = F(s)["rx"]
    j = bisect.bisect_right(rx, k) - 1
    return int(rx[j]) if j >= 0 else None


def avg_earn_move(s, k, n=8):
    f = F(s)
    rx = [r for r in f["rx"] if r <= k][-n:]
    mv = [abs(f["c"][r] / f["c"][r - 1] - 1) for r in rx if r >= 1]
    return st.mean(mv) if mv else None


# 売上（四半期の前年比）の連続・減速
_REV = {}


def rev_hist(s):
    if s not in _REV:
        _REV[s] = bfast.rev_series(ol.load_rev_rows(s))
    return _REV[s]


def rev_upto(s, d):
    rs = rev_hist(s)
    j = bisect.bisect_right([x[0] for x in rs], d)
    out = rs[:j]
    if out and (dt.date.fromisoformat(d) - dt.date.fromisoformat(out[-1][0])).days > 120:
        return []
    return out


# 業種の指数
def grp_ret(s, d, key, n):
    g = F(s)[key]
    i = spy_k(d)
    if not g or i is None or i < n:
        return None
    lv, cnt = G[key + "_idx"][g]
    if cnt[i] < 3:
        return None
    return lv[i] / lv[i - n] - 1


def spy_ret(d, n):
    i = spy_k(d)
    return None if i is None or i < n else G["spy_c"][i] / G["spy_c"][i - n] - 1


# SEC の追加データ（株数・総資産・CF）
_EX = {}


def extra(s):
    if s not in _EX:
        p = os.path.join(CACHE, "onkabu_fund_extra", s + ".json")
        _EX[s] = json.load(open(p)) if os.path.exists(p) else {}
    return _EX[s]


def shares_at(s, d, back_days=0):
    """d（から back_days 日前）までに提出された一番新しい発行済み株数（dei）。なければ希薄化後の平均株数"""
    ex = extra(s)
    day = (dt.date.fromisoformat(d) - dt.timedelta(days=back_days)).isoformat()
    rows = [r for r in ex.get("shares", []) if r[0] <= day]
    if not rows:
        return None
    dei = [r for r in rows if not r[1]]
    pool = dei if dei else rows
    r = max(pool, key=lambda r: (r[2], r[0]))
    if (dt.date.fromisoformat(day) - dt.date.fromisoformat(r[2])).days > 200:
        return None
    return float(r[3]) * split_after(s, r[2])


_SPL = {}


def split_after(s, day):
    """day より後の株式分割の倍率の積（株価は今の基準に調整済みなので、当時の株数に掛けて合わせる）"""
    if not _SPL:
        p = os.path.join(CACHE, "onkabu_fund_extra", "_splits.json")
        _SPL.update(json.load(open(p)) if os.path.exists(p) else {"_": None})
    v = _SPL.get(s)
    out = 1.0
    for d_, m_ in (v or {}).get("splits", []):
        if d_ > day:
            out *= m_
    return out


def annual_val(s, key, d, back=0):
    """d までに提出された通期（350〜380日）の値のうち、新しい方から back 番目の年"""
    rows = []
    for filed, start, end, val in extra(s).get(key, []):
        if filed > d or not start:
            continue
        n = (dt.date.fromisoformat(end) - dt.date.fromisoformat(start)).days
        if 350 <= n <= 380:
            rows.append((end, val))
    by = {}
    for end, val in rows:
        by[end] = val
    ends = sorted(by)
    if len(ends) <= back:
        return None
    e = ends[-1 - back]
    if back == 0 and (dt.date.fromisoformat(d) - dt.date.fromisoformat(e)).days > 470:
        return None
    return by[e]


def instant_val(s, key, d, back_days=0):
    day = (dt.date.fromisoformat(d) - dt.timedelta(days=back_days)).isoformat()
    rows = [r for r in extra(s).get(key, []) if r[0] <= day and not r[1]]
    if not rows:
        return None
    r = max(rows, key=lambda r: (r[2], r[0]))
    if (dt.date.fromisoformat(day) - dt.date.fromisoformat(r[2])).days > 200:
        return None
    return float(r[3])


def ttm_rev(s, d):
    """d までに提出された直近の通期の売上（四半期4つがそろえばその合計）"""
    rows = [r for r in ol.load_rev_rows(s) if r[0] <= d]
    q = {}
    y = {}
    for filed, start, end, val in rows:
        n = (dt.date.fromisoformat(end) - dt.date.fromisoformat(start)).days
        if 80 <= n <= 100:
            q[end] = max(q.get(end, 0), val)
        elif 350 <= n <= 380:
            y[end] = max(y.get(end, 0), val)
    qe = sorted(q)[-4:]
    if len(qe) == 4 and (dt.date.fromisoformat(qe[-1]) - dt.date.fromisoformat(qe[0])).days < 300 and \
            (dt.date.fromisoformat(d) - dt.date.fromisoformat(qe[-1])).days < 200:
        return sum(q[e] for e in qe)
    if y:
        e = sorted(y)[-1]
        if (dt.date.fromisoformat(d) - dt.date.fromisoformat(e)).days < 470:
            return y[e]
    return None


def mcap(s, d):
    sh = shares_at(s, d)
    k = F(s)["_pos"].get(d)
    if sh is None or k is None:
        return None
    return sh * F(s)["c"][k]


def ps_ratio(s, d):
    m, r = mcap(s, d), ttm_rev(s, d)
    return m / r if m and r and r > 0 else None


_RES = {}


def resid_mom(s, d):
    """36か月（21取引日ごと）の月の上昇を SPY と業種（セクター）の指数で回帰した残差の、直近6か月の合計÷残差の標準偏差"""
    key = (s, d)
    if key in _RES:
        return _RES[key]
    f = F(s)
    k = f["_pos"][d]
    i = spy_k(d)
    out = None
    g = f["sector"]
    if k >= 21 * 37 and i is not None and i >= 21 * 37 and g:
        lv = G["sector_idx"][g][0]
        ys, xs = [], []
        for m in range(36, 0, -1):
            a, b = k - 21 * m, k - 21 * (m - 1)
            ia, ib = i - 21 * m, i - 21 * (m - 1)
            ys.append(f["c"][b] / f["c"][a] - 1)
            xs.append((G["spy_c"][ib] / G["spy_c"][ia] - 1, lv[ib] / lv[ia] - 1))
        X = np.column_stack([np.ones(36), np.array(xs)])
        beta, *_ = np.linalg.lstsq(X, np.array(ys), rcond=None)
        e = np.array(ys) - X @ beta
        sd = e.std(ddof=1)
        out = float(e[-6:].sum() / sd) if sd > 0 else None
    _RES[key] = out
    return out


def size_half(cond):
    return lambda s, d: 0.5 if cond(s, d) else 1.0


def ff_rise(d):
    i = spy_k(d)
    if i is None or i < 252:
        return False
    a, b = G["ff"].get(G["spy"]["date"][i]), G["ff"].get(G["spy"]["date"][i - 252])
    return a is not None and b is not None and a - b >= 0.5


# ---------- 案（O1〜O38・V1〜V7） ----------
def ideas():
    S2X = sim.SELL_AT_2X
    out = []

    def add(code, name, **kw):
        out.append((code, name, kw))

    # O1 恩株を時間で売る
    for n in (252, 504, 756):
        add("O1", f"恩株になって{n // 252 * 12}か月で恩株を売る", onk_fn=lambda s, d, k, i, n=n: 1.0 if i["t"] - i["t0"] >= n else 0)

    def half23(s, d, k, i):
        el = i["t"] - i["t0"]
        if el >= 756:
            return 1.0
        if el >= 504 and not i["st"].get("h"):
            i["st"]["h"] = 1
            return 0.5
        return 0
    add("O1", "恩株を2年で半分・3年で残りを売る", onk_fn=half23)

    def ps_up(n):
        def fn(s, d, k, i):
            if i["t"] - i["t0"] < n:
                return 0
            st_ = i["st"]
            if "ps0" not in st_:
                # 恩株になる前の合図（買った日）の P/S は分からないので、恩株になった日の P/S を基準にする
                st_["ps0"] = ps_ratio(s, F(s)["date"][max(0, k - (i["t"] - i["t0"]))])
            now = ps_ratio(s, d)
            return 1.0 if st_["ps0"] and now and now > st_["ps0"] else 0
        return fn
    for n in (252, 504):
        add("O1", f"恩株になって{n // 252 * 12}か月で、P/S が恩株になった日より高ければ売る", onk_fn=ps_up(n))

    # O2 恩株の比重の上限
    def cap_fn(cap, band=False):
        def fn(s, d, k, i):
            t_ = i["t"]
            if not band and not (d[:7] != i["st"].get("m")):
                return 0
            i["st"]["m"] = d[:7]
            w = i["sh"] * F(s)["c"][k] / i["eq"]()
            lim = cap * 1.25 if band else cap
            return (w - cap) / w if w > lim else 0
        return fn
    for cap in (0.10, 0.15, 0.25, 0.40):
        add("O2", f"恩株1銘柄が資産の{cap * 100:.0f}%を超えたら超えた分を売る（月1回）", onk_fn=cap_fn(cap))
    add("O2", "恩株1銘柄が資産の25%の1.25倍（31.25%）を超えたら25%まで売る（5/25の帯、毎日）", onk_fn=cap_fn(0.25, True))

    # O3 強さ（クライマックス）で一部売る
    def climax(s, k, start):
        f = F(s)
        if k - start < 10:
            return False
        c = f["c"]
        up8 = sum(1 for j in range(k - 7, k + 1) if c[j] > c[j - 1])
        rets = c[start + 1:k + 1] / c[start:k] - 1
        big = rets[-1] >= rets[:-1].max() and rets[-1] > 0
        vol = f["v"][k] >= f["v"][start:k].max() and c[k] > c[k - 1]
        return up8 >= 7 or big or vol

    def o3_onk(th, fr, key="ma200r"):
        def fn(s, d, k, i):
            f = F(s)
            if f[key][k] < th or k - i["st"].get("last", -999) < 60:
                return 0
            start = k - (i["t"] - i["t0"])
            if key == "ma200r" and not climax(s, k, max(start, k - 250)):
                return 0
            i["st"]["last"] = k
            return (fr, "open")
        return fn

    def o3_act(th, fr, key="ma200r"):
        def fn(s, d, k, p, t):
            f = F(s)
            if f[key][k] < th or p.get("o3"):
                return None
            if key == "ma200r" and not climax(s, k, kb(p, s)):
                return None
            p["o3"] = 1
            return ("強さで一部売り", fr, "open")
        return fn
    for th in (1.7, 2.0):
        for fr in (1 / 3, 1 / 2):
            add("O3", f"恩株: 200日線+{(th - 1) * 100:.0f}%以上で上げの過熱が出たら翌朝{fr:.2f}を売る", onk_fn=o3_onk(th, fr))
    add("O3", "2倍前: 200日線+70%以上で上げの過熱が出たら翌朝1/3を売る", exit_fn=o3_act(1.7, 1 / 3))
    add("O3", "2倍前と恩株: 200日線+70%以上で上げの過熱が出たら翌朝1/3を売る", exit_fn=o3_act(1.7, 1 / 3), onk_fn=o3_onk(1.7, 1 / 3))
    add("O3", "恩株: 25日線+50%以上で翌朝1/3を売る", onk_fn=o3_onk(1.5, 1 / 3, "ma25r"))

    # O4 最大の1日の下げの更新（出来高が50日平均以上）
    def biggest_drop(s, k, start):
        f = F(s)
        if k - start < 10:
            return False
        c = f["c"]
        rets = c[start + 1:k + 1] / c[start:k] - 1
        return rets[-1] < 0 and rets[-1] <= rets[:-1].min() and f["v"][k] >= f["v50"][k - 1]
    add("O4", "2倍前: 買ってからの最大の1日の下げを更新・出来高50日平均以上で翌朝売る",
        exit_fn=lambda s, d, k, p, t: ("最大の下げ", 1.0, "open") if biggest_drop(s, k, kb(p, s)) else None)
    add("O4", "恩株: 恩株になってからの最大の1日の下げを更新・出来高50日平均以上で翌朝売る",
        onk_fn=lambda s, d, k, i: (1.0, "open") if biggest_drop(s, k, k - (i["t"] - i["t0"])) else 0)

    # O5 ATR(42) のトレーリング
    def atr_act(m):
        def fn(s, d, k, p, t):
            f = F(s)
            b = kb(p, s)
            pk = f["c"][b:k + 1].max()
            a = f["atr42"][k]
            return ("ATRの売り", 1.0, "open") if finite(a) and f["c"][k] < pk - m * a else None
        return fn

    def atr_onk(m):
        def fn(s, d, k, i):
            a = F(s)["atr42"][k]
            return (1.0, "open") if finite(a) and F(s)["c"][k] < i["peak"] - m * a else 0
        return fn
    for m in (5, 7, 10, 12):
        add("O5", f"恩株: 最高値−{m}×ATR(42)を割ったら翌朝売る", onk_fn=atr_onk(m))
    for m in (5, 7, 10):
        add("O5", f"2倍前: −30%・189日の代わりに最高値−{m}×ATR(42)（2倍か売りまで持つ）", exit_fn=atr_act(m), stop=None, T=10 ** 6)
        add("O5", f"2倍前と恩株: 最高値−{m}×ATR(42)（−30%・189日の代わり）", exit_fn=atr_act(m), onk_fn=atr_onk(m), stop=None, T=10 ** 6)
    # 前回の優先7 上がり方で合図を分ける（台帳 B・C・D で「静かな月」の向きがそろった。tools/onkabu_rise_check.py）
    q_ = lambda s, d, key: F(s)[key][F(s)["_pos"][d]]
    for th in (0.7, 0.8, 0.9):
        add("P7", f"静かな月（21日の値動き÷126日の値動きが{th}未満）の合図だけ" if th == 0.8 else f"（近い値）静かな月 {th}未満の合図だけ",
            filt_fn=lambda s, d, th=th: q_(s, d, "quiet") < th)
    add("P7", "静かな月の合図を先に（同じ日の候補の順番）", order_fn=lambda s, d: (not (q_(s, d, "quiet") < 0.8), -F(s)["r126"][F(s)["_pos"][d]]))
    add("P7", "直近21日の最大の1日の上げが+10%以上の合図を見送る（MAX）", filt_fn=lambda s, d: not (q_(s, d, "max21") >= 0.10))
    add("P7", "直近90日に1日+15%以上の日がある合図を見送る", filt_fn=lambda s, d: not q_(s, d, "big15"))
    for m in (8, 9, 11, 12):   # 2026-12-09: −10×ATR が年率3期間・最大下落率4期間で良かったので、近い値を確かめる
        add("O5", f"（近い値）2倍前: −30%・189日の代わりに最高値−{m}×ATR(42)（2倍か売りまで持つ）", exit_fn=atr_act(m), stop=None, T=10 ** 6)

    # O6 局面で幅を変える恩株のトレーリング（SPYの10週線＝50日線が上向きか）
    def regime_trail(dn):
        def fn(s, d, k, i):
            j = spy_k(d)
            up = j is not None and j >= 60 and G["spy_ma50"][j] > G["spy_ma50"][j - 5]
            x = 0.40 if up else dn
            return 1.0 if F(s)["c"][k] <= i["peak"] * (1 - x) else 0
        return fn
    for dn in (0.10, 0.15, 0.20):
        add("O6", f"恩株: SPYの10週線が上向きなら最高値−40%、下向きなら−{dn * 100:.0f}%で売る", onk_fn=regime_trail(dn))

    # O7 2倍で売る割合
    for fr in (1 / 3, 0.40, 0.70, 0.85):
        add("O7", f"2倍で{fr * 100:.0f}%を売る", x2_fn=lambda s, d, k, p, fr=fr: fr)

    def thirds(s, d, k, i):
        if not i["st"].get("x3") and F(s)["c"][k] >= 3 * i["px"]:
            i["st"]["x3"] = 1
            return 0.5
        return 0
    add("O7", "2倍で1/3・3倍で1/3を売る（残り1/3が恩株）", x2_fn=lambda s, d, k, p: 1 / 3, onk_fn=thirds)

    def dbl_half(s, d, k, i):
        lv = i["st"].get("lv", 1)
        if F(s)["c"][k] >= 2 ** (lv + 1) * i["px"]:
            i["st"]["lv"] = lv + 1
            return 0.5
        return 0
    add("O7", "恩株をさらに2倍（買値の4倍・8倍…）ごとに半分売る", onk_fn=dbl_half)

    # O8 恩株にする倍率
    for m in (1.5, 2.5, 3.0):
        add("O8", f"{m}倍で元本が戻る分（{1 / (m - sim.TAX * (m - 1)) * 100:.1f}%）を売って恩株にする", x2_mult=m)

    # O9 2倍の前に分けて売る
    def scale(levels):
        def fn(s, d, k, p, t):
            c = F(s)["c"][k]
            done = p.setdefault("sc", 0)
            if done < len(levels) and c >= p["px"] * (1 + levels[done][0]):
                p["sc"] = done + 1
                orig_left = 1 - sum(x[1] for x in levels[:done])
                return ("分けて売る", levels[done][1] / orig_left)
            return None
        return fn
    add("O9", "+40%で20%、+80%でさらに20%を売る", exit_fn=scale([(0.40, 0.20), (0.80, 0.20)]))
    add("O9", "+25%で1/4を売る", exit_fn=scale([(0.25, 0.25)]))
    add("O9", "+50%で1/3を売る", exit_fn=scale([(0.50, 1 / 3)]))
    add("O9", "+75%で1/2を売る", exit_fn=scale([(0.75, 0.50)]))

    # O10 2倍の日の値動きが大きければ全部売る
    for th in (0.60, 0.80, 1.00):
        add("O10", f"2倍の日の直近60日の値動き（年率）が{th * 100:.0f}%超なら全部売る",
            x2_fn=lambda s, d, k, p, th=th: 1.0 if F(s)["vol60"][k] > th else S2X)

    # O11 業績で恩株を売る
    add("O11", "恩株: 売上の前年比が10%未満になったら売る",
        onk_fn=lambda s, d, k, i: 1.0 if finite(F(s)["rev"][k]) and F(s)["rev"][k] < 0.10 else 0)

    def dec2(s, d, k, i):
        rs = rev_upto(s, d)
        return 1.0 if len(rs) >= 3 and rs[-1][1] < rs[-2][1] < rs[-3][1] else 0
    add("O11", "恩株: 売上の伸びが2四半期続けて下がったら売る", onk_fn=dec2)

    # O12 期限の延長
    def ext_up(s, p, d, k, t):
        if p.get("ext"):
            return True
        if F(s)["c"][k] > p["px"]:
            p["ext"] = True
            return True
        return False
    add("O12", "189日目に買値より上なら、2倍か−30%まで持つ", time_fn=ext_up)
    add("O12", "189日目に買値より上なら延長し、その後は50日線割れで売る", time_fn=ext_up,
        exit_fn=lambda s, d, k, p, t: ("延長後の50日線割れ", 1.0) if p.get("ext") and F(s)["ma50"][k] < 1.0 else None)

    def ext252(s, p, d, k, t):
        if "e2" not in p:
            p["e2"] = F(s)["hi52"][k] >= 0.90
        return p["e2"] and t - p["t"] < 252
    add("O12", "189日目に52週高値から−10%以内なら252日まで延ばす", time_fn=ext252)
    add("O12", "期限を3年（756日）に延ばす", T=756)

    # O13 速く上がった株だけ延ばす・損切りを止める
    def fast_mark(s, p, k):
        if "fast" not in p:
            p["fast"] = None
        if p["fast"] is None:
            b = kb(p, s)
            if k - b <= 15 and F(s)["c"][k] >= p["px"] * 1.20:
                p["fast"] = True
            elif k - b > 15:
                p["fast"] = False
        return p["fast"]

    def fast_exit(s, d, k, p, t):   # 毎日、速く上がったかを記録するだけ（売りは返さない）
        fast_mark(s, p, k)
        return None

    def fast_time(T2):
        return lambda s, p, d, k, t: bool(fast_mark(s, p, k)) and t - p["t"] < T2
    add("O13", "15日以内に+20%なら期限を252日に延ばす", time_fn=fast_time(252),
        exit_fn=fast_exit)
    add("O13", "15日以内に+20%なら期限をなくす（2倍か−30%まで）", time_fn=fast_time(10 ** 6),
        exit_fn=fast_exit)
    add("O13", "15日以内に+20%なら買ってから40日は−30%の損切りをしない",
        stop_ok=lambda s, p, d, k, t: not (fast_mark(s, p, k) and k - kb(p, s) < 40),
        exit_fn=fast_exit)

    # O14・O15 決算の前後の買い
    def before_earn(n, mode):
        def fn(s, d):
            k = F(s)["_pos"][d]
            r = next_rx(s, k)
            if r is None or r - k > n:
                return None
            if mode == "skip":
                return "skip"
            return F(s)["date"][r + 1] if r + 1 < len(F(s)["date"]) else "skip"
        return fn
    for n in (5, 6):
        add("O14", f"合図が決算の{n}取引日前以内なら決算の翌日（反応の次の日）の寄りまで待つ", wait_fn=before_earn(n, "wait"))
        add("O14", f"合図が決算の{n}取引日前以内なら見送る", wait_fn=before_earn(n, "skip"))

    def after_earn(s, d):
        k = F(s)["_pos"][d]
        r = last_rx(s, k)
        if r is None or not (0 <= k - r <= 4):
            return None
        return F(s)["date"][r + 6] if r + 6 < len(F(s)["date"]) else "skip"
    add("O15", "合図が決算の反応の日〜5取引日目なら、決算後6取引日目の寄りまで待つ", wait_fn=after_earn)

    # O16 期限が決算の直前なら決算まで延ばす
    def to_earn(s, p, d, k, t):
        if "ht" not in p:
            r = next_rx(s, k)
            p["ht"] = r if r is not None and 1 <= r - k <= 4 else -1
        return k < p["ht"]
    add("O16", "189日の売りが決算の4日前〜前日なら、決算の反応の日の引けまで延ばす", time_fn=to_earn)

    # O17 窓
    for g in (0.03, 0.05, 0.08):
        add("O17", f"翌朝の寄りが合図の日の終値の+{g * 100:.0f}%より高ければ買わない", gap_max=g)
    add("O17", "3日続けて終値が合図の日の終値以上なら翌朝買う", entry="hold3")

    # O18 合図の日の引けで買う・売りを翌朝に
    add("O18", "合図の日の引けで買う", entry="close")
    add("O18", "売り（2倍・損切り・時間）を翌朝の寄りで", sell_open=True)
    add("O18", "合図の日の引けで買い、売りは翌朝の寄りで", entry="close", sell_open=True)

    # O19 12〜7か月前の上昇
    add("O19", "12か月前〜6か月前の上昇がプラスの合図だけ", filt_fn=lambda s, d: F(s)["r252_127"][F(s)["_pos"][d]] > 0)
    add("O19", "12か月の上昇の90%以上が直近6か月なら後回し",
        order_fn=lambda s, d: (F(s)["share6"][F(s)["_pos"][d]] >= 0.9, -F(s)["r126"][F(s)["_pos"][d]]))
    add("O19", "12か月の上昇の90%以上が直近6か月なら見送る",
        filt_fn=lambda s, d: not (F(s)["share6"][F(s)["_pos"][d]] >= 0.9))
    for th in (0.80, 0.85, 0.95, 1.00):
        add("O19", f"（近い値）12か月の上昇の{th * 100:.0f}%以上が直近6か月なら見送る",
            filt_fn=lambda s, d, th=th: not (F(s)["share6"][F(s)["_pos"][d]] >= th))

    # O20 決算の反応（EAR）
    for th in (0.0, 0.05, 0.10):
        add("O20", f"直近の決算の前後3日の市場を引いた上昇が{th * 100:+.0f}%超の合図だけ",
            filt_fn=lambda s, d, th=th: F(s)["ear"][F(s)["_pos"][d]] > th)
    add("O20", "決算の前後3日の市場を引いた上昇が大きい順",
        order_fn=lambda s, d: -np.nan_to_num(F(s)["ear"][F(s)["_pos"][d]], nan=-9))

    # O21 決算の日の上昇の割合
    add("O21", "126日の上昇のうち決算の3日の割合が30%以上を先に",
        order_fn=lambda s, d: (not F(s)["esh"][F(s)["_pos"][d]] >= 0.3, -F(s)["r126"][F(s)["_pos"][d]]))
    add("O21", "126日の上昇のうち決算の3日の割合が30%以上だけ", filt_fn=lambda s, d: F(s)["esh"][F(s)["_pos"][d]] >= 0.3)

    # O22 売上の加速・連続
    add("O22", "売上の前年比が前の四半期より+10ポイント以上（加速）だけ", filt_fn=lambda s, d: F(s)["racc"][F(s)["_pos"][d]] >= 0.10)
    for n in (2, 3):
        add("O22", f"売上の前年比+10%以上が{n}四半期続く合図だけ",
            filt_fn=lambda s, d, n=n: len(rev_upto(s, d)) >= n and all(x[1] >= 0.10 for x in rev_upto(s, d)[-n:]))

    # O23 出来高の増え方
    add("O23", "直近6か月の出来高÷その前の1年が3倍以上なら見送る", filt_fn=lambda s, d: not F(s)["vr126p"][F(s)["_pos"][d]] >= 3)
    add("O23", "直近60日の出来高÷1年が大きい順に後回し", order_fn=lambda s, d: np.nan_to_num(F(s)["vr60_252"][F(s)["_pos"][d]], nan=9))
    add("O23", "直近60日の出来高÷1年が3倍以上なら見送る", filt_fn=lambda s, d: not F(s)["vr60_252"][F(s)["_pos"][d]] >= 3)

    # O24 合図の日の出来高
    add("O24", "合図の日の出来高が50日平均の1.5倍以上だけ",
        filt_fn=lambda s, d: F(s)["v"][F(s)["_pos"][d]] >= 1.5 * F(s)["v50"][F(s)["_pos"][d] - 1])

    # O25 業種
    add("O25", "業種（セクター）の6か月の上昇がプラスの合図だけ", filt_fn=lambda s, d: (grp_ret(s, d, "sector", 126) or -1) > 0)
    add("O25", "業種（セクター）の6か月の上昇が大きい順", order_fn=lambda s, d: -(grp_ret(s, d, "sector", 126) or -9))
    add("O25", "業種（インダストリー）の2年の上昇がS&P500より+100%以上なら見送る",
        filt_fn=lambda s, d: not ((grp_ret(s, d, "industry", 504) or 0) - (spy_ret(d, 504) or 0) >= 1.0))
    for th in (0.50, 0.75, 1.25, 1.50):
        add("O25", f"（近い値）業種（インダストリー）の2年の上昇がS&P500より+{th * 100:.0f}%以上なら見送る",
            filt_fn=lambda s, d, th=th: not ((grp_ret(s, d, "industry", 504) or 0) - (spy_ret(d, 504) or 0) >= th))
    add("O25", "業種（セクター）の3か月の上昇がプラスの合図だけ", filt_fn=lambda s, d: (grp_ret(s, d, "sector", 63) or -1) > 0)

    # O26〜O29 SEC のデータ
    add("O26", "P/S が30倍以上なら見送る", filt_fn=lambda s, d: not ((ps_ratio(s, d) or 0) >= 30))
    add("O26", "P/S の低い順", order_fn=lambda s, d: ps_ratio(s, d) or 999)

    def sh_yoy(s, d):
        a, b = shares_at(s, d), shares_at(s, d, 365)
        return a / b - 1 if a and b else None
    add("O27", "1年で発行株数が5%以上増えた合図を見送る", filt_fn=lambda s, d: not ((sh_yoy(s, d) or 0) >= 0.05))

    def ebitda(s, d, back):
        o, a = annual_val(s, "opinc", d, back), annual_val(s, "da", d, back)
        return o + a if o is not None and a is not None else None

    def asset_vs_ebitda(s, d):
        a0, a1 = instant_val(s, "assets", d), instant_val(s, "assets", d, 365)
        e0, e1 = ebitda(s, d, 0), ebitda(s, d, 1)
        if not (a0 and a1 and e0 is not None and e1):
            return None
        return (a0 / a1 - 1) > (e0 / e1 - 1 if e1 > 0 else -9)
    add("O28", "総資産の前年比＞EBITDAの前年比なら見送る", filt_fn=lambda s, d: not asset_vs_ebitda(s, d))
    add("O28", "総資産の伸びが小さい順",
        order_fn=lambda s, d: (instant_val(s, "assets", d) or 0) / (instant_val(s, "assets", d, 365) or 1e-9) if instant_val(s, "assets", d, 365) else 9)

    def fcf_yield(s, d):
        o, c = annual_val(s, "ocf", d), annual_val(s, "capex", d)
        m = mcap(s, d)
        return (o - (c or 0)) / m if o is not None and m else None
    add("O29", "直近の通期のFCF÷時価総額がプラスの合図だけ", filt_fn=lambda s, d: (fcf_yield(s, d) or -1) > 0)

    def ocf_up(s, d):
        a, b = annual_val(s, "ocf", d), annual_val(s, "ocf", d, 1)
        return a is not None and b is not None and a > b
    for th in (-0.02, -0.01, 0.01, 0.02):
        add("O29", f"（近い値）直近の通期のFCF÷時価総額が{th * 100:+.0f}%超の合図だけ", filt_fn=lambda s, d, th=th: (fcf_yield(s, d) or -1) > th)
    add("O29", "営業CFの前年比がプラスの合図だけ", filt_fn=ocf_up)

    # O30 上場からの年数
    young = lambda s, d: (dt.date.fromisoformat(d) - dt.date.fromisoformat(F(s)["first"])).days < 3650
    add("O30", "上場から10年未満の合図だけ", filt_fn=young)
    add("O30", "上場から10年以上の合図だけ", filt_fn=lambda s, d: not young(s, d))

    # O31〜O33 金利・市場の下げ
    add("O31", "FF金利が12か月で+0.5ポイント以上上がっている間は半分", size_fn=size_half(lambda s, d: ff_rise(d)))
    add("O32", "S&P500が1年の高値から−20%以上下げた後、高値を取り戻すまでは見送る", filt_fn=lambda s, d: not G["bear"].get(d))
    add("O32", "同じ期間は半分", size_fn=size_half(lambda s, d: G["bear"].get(d)))
    add("O33", "−20%以上の下げの底から2年以内は満額、それ以外は半分", size_fn=size_half(lambda s, d: not G["post_bottom"].get(d)))

    # O34 残差の勢い
    add("O34", "残差の勢い（SPY・業種で回帰）がプラスの合図だけ", filt_fn=lambda s, d: (resid_mom(s, d) or -1) > 0)
    add("O34", "残差の勢いの大きい順", order_fn=lambda s, d: -(resid_mom(s, d) if resid_mom(s, d) is not None else -99))

    # O35 毎月付け替える損切り
    def month_stop(x):
        def fn(s, d, k, p, t):
            f = F(s)
            b = kb(p, s)
            j = k
            while j > b and f["date"][j - 1][:7] == d[:7]:
                j -= 1
            base = p["px"] if j <= b else f["c"][j]
            return ("月初からの損切り", 1.0) if f["c"][k] <= base * (1 - x) else None
        return fn
    for x in (0.10, 0.15, 0.20):
        add("O35", f"毎月初めの終値から−{x * 100:.0f}%で売る（2倍前）", exit_fn=month_stop(x))

    # O37 52週高値の更新の新しさ
    add("O37", "前の52週高値の更新が新しい順", order_fn=lambda s, d: np.nan_to_num(F(s)["nh_gap"][F(s)["_pos"][d]], nan=999))
    add("O37", "（比べる用）前の52週高値の更新が古い順", order_fn=lambda s, d: -np.nan_to_num(F(s)["nh_gap"][F(s)["_pos"][d]], nan=0))

    # O38 カバードコール（近似）
    add("O38", "恩株の半分に1か月先+10%のコールを売る（近似: 変動率は実現の値動き）", cc=(0.10, 0.5, 1.0), irx=G["irx"])
    add("O38", "同じ（変動率は実現の値動き×1.2）", cc=(0.10, 0.5, 1.2), irx=G["irx"])
    for c_ in ((0.10, 0.5, 1.1), (0.10, 0.5, 1.3), (0.05, 0.5, 1.2), (0.15, 0.5, 1.2), (0.10, 0.25, 1.2), (0.10, 1.0, 1.2)):
        add("O38", f"（近い値）恩株の{c_[1] * 100:.0f}%に+{c_[0] * 100:.0f}%のコール（変動率×{c_[2]}）", cc=c_, irx=G["irx"])

    # ---- 両方のツールの案のうち恩株ツールで確かめるもの ----
    def v1(s, d, k, p, t):
        r = next_rx(s, k)
        return ("決算の前に含み損で売る", 1.0) if r == k + 1 and F(s)["c"][k] < p["px"] else None
    add("V1", "決算の前日の引けで買値より下なら売る（上なら持つ）", exit_fn=v1)

    def v2(wide):
        def fn(s, d, k, p, t):
            f = F(s)
            r = last_rx(s, k)
            if r is None or r < kb(p, s):
                return None
            if wide:
                rng = (f["h"][r] - f["l"][r])
                avg = (f["h"][r - 20:r] - f["l"][r - 20:r]).mean()
                if rng < 2 * avg:
                    return None
            return ("決算の日の安値割れ", 1.0, "open") if k > r and f["c"][k] < f["l"][r] else None
        return fn
    add("V2", "決算の反応の日の安値を終値で割ったら翌朝売る", exit_fn=v2(False))
    add("V2", "同じ（決算の日の値幅が20日平均の2倍以上のときだけ）", exit_fn=v2(True))

    def v3(s, d, k, p, t):
        if t - p["t"] > 20:
            return None
        q0, q1 = G["qqq"].get(p["d0"]), G["qqq"].get(d)
        return ("QQQより弱い", 1.0) if q0 and q1 and q1 > q0 and F(s)["c"][k] <= p["px"] * 0.95 else None
    add("V3", "買って20日以内に、QQQが上がっているのに−5%以下なら売る", exit_fn=v3)

    def v4(s, d, k, p, t):
        r = next_rx(s, k)
        if r != k + 1 or p.get("v4") == r:
            return None
        m = avg_earn_move(s, k)
        if not m:
            return None
        p["v4"] = r
        return ("決算の前に半分", 0.5) if (F(s)["c"][k] / p["px"] - 1) / m < 1 else None
    add("V4", "含み益÷過去の決算の平均の値動きが1未満なら決算の前日に半分売る", exit_fn=v4)

    irx = G["irx"]
    add("V5", "待機資金のQQQを10〜5月だけ持ち、6〜9月は短期国債", q_want=lambda d: d[5:7] not in ("06", "07", "08", "09"), cash_rate=irx)

    def v6(d):
        sx = G["sox"]
        i = spy_k(d)
        if i is None or i < 252:
            return True
        ds = G["spy"]["date"][i - 59:i + 1]
        vals = [sx[x] for x in ds if x in sx]
        sox_dn = len(vals) > 40 and sx.get(d) is not None and sx[d] <= max(vals) * 0.90
        spy_hi = G["spy_c"][i] >= G["spy_hi"][i] * 0.98
        return not (sox_dn and spy_hi)
    add("V6", "SOXが60日の高値から−10%以下でS&P500が1年の高値の2%以内の間は、待機資金を短期国債へ", q_want=v6, cash_rate=irx)
    add("V7", "（測り方）特定口座のように年の損益を通算し、損は3年繰り越す", tax_mode="tokutei")
    add("V7", "（測り方）同じ＋12月の最後の日に含み損を売って買い直す（損出し）", tax_mode="tokutei", harvest=True)
    return out


def _daily(r):
    cv = r["curve"]
    return [cv[k] / cv[k - 1] - 1 for k in range(1, len(cv))]


def cmd_run(a):
    base = run4()
    eqd = {}
    if a.eq:
        b2 = run1(bs.CONDS[2], None, want_curve=True)
        eqd["今のルール"] = _daily(b2)
    only = set(a.only.split(",")) if a.only else None
    rows = []
    t0 = time.time()
    for code, name, kw in ideas():
        if only and code not in only:
            continue
        try:
            res = run4(kw)
        except Exception as e:   # 1つの案の誤りで全体を止めない
            import traceback
            traceback.print_exc()
            rows.append((code, name, None, str(e)))
            continue
        rows.append((code, name, res, None))
        nc, nm = nt.better(res, base)
        print(f"{code} {name}: {nt.cells(res)} 年率{nc}/4 最大下落率{nm}/4", file=sys.stderr)
        if a.eq:   # 2026-12-09: 試した回数で割り引くDSR（tools/dsr_check.py）のために、2015年〜NVDAを除く期間の日々の上昇率を書き出す
            eqd[f"{code} {name}"] = _daily(run1(bs.CONDS[2], kw, want_curve=True))
    L = [f"# 恩株ツール: 株ブログ・投資記事の案の検証（{dt.date.today()}、{len(rows)}通り、{time.time() - t0:.0f}秒）", "",
         "今のルール: " + nt.cells(base), ""]
    h = nt.head()
    L += ["| 案 | " + h[0][2:], "|---" + h[1]]
    for code, name, res, err in rows:
        if res is None:
            L.append(f"| {code} | {name}（誤り: {err}） |" + " |" * 6)
            continue
        nc, nm = nt.better(res, base)
        mark = " **（4期間とも両方良い）**" if nc == 4 and nm == 4 else ""
        L.append(f"| {code} | {name}{mark} | {nt.cells(res)} | {nc}/4 | {nm}/4 |")
    txt = "\n".join(L)
    print(txt)
    if a.out:
        open(a.out, "w").write(txt + "\n")
    if a.eq:
        json.dump({"days": b2["days"][1:], "forms": eqd, "ref": "今のルール"}, open(a.eq, "w"), ensure_ascii=False)
    json.dump([(c, n, [(r["cagr"], r["mdd"]) for r in res] if res else None) for c, n, res, e in rows] +
              [("base", "今のルール", [(r["cagr"], r["mdd"]) for r in base])],
              open(os.path.join(CACHE, "results", f"onkabu_ideas_{dt.date.today()}.json"), "w"), ensure_ascii=False)


def _ideas_by_name():
    return {name: (code, kw) for code, name, kw in ideas()}


def cmd_near(a):
    """惜しかった案（4期間のうち年率か最大下落率のどちらかが全部良い、か、両方が3期間以上良い）を、
    (1) 資金の制約なしの台帳（2015年以降の合図）で残す合図と除く合図に分け、(2) 少ない売買の判定手順（onkabu_next_test.robust）に当てる"""
    L = []
    w = L.append
    byname = _ideas_by_name()
    rows = lt.ledger(G["feats"])
    filters = [n for n in a.names.split(";")] if a.names else []
    w(f"# 恩株ツール: 惜しかった案の追加の検証（{dt.date.today()}）\n")
    w("## 1. 資金の制約なしの台帳（2015年以降の今のルールの合図、1件＝翌朝買い、2倍・−30%・189日まで）\n")
    w("| 案 | 残す合図: 件数 | 2倍 | 損切り | 平均 | 中央値 | 除く合図: 件数 | 2倍 | 損切り | 平均 | 中央値 | 除く合図（2倍になったもの） |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for n in filters:
        code, kw = byname[n]
        fn = kw.get("filt_fn")
        if fn is None:
            continue
        keep = [r for r in rows if fn(r["sym"], r["date"])]
        drop = [r for r in rows if not fn(r["sym"], r["date"])]
        x2 = "、".join(f"{r['sym']} {r['date'][:7]}" for r in drop if r["how"] == "2倍") or "—"
        w(f"| {code} {n} | {lt.summ(keep)} | {lt.summ(drop)} | {x2} |")
        # 年ごと
        yrs = sorted({r["date"][:4] for r in rows})
        cells_ = []
        for y in yrs:
            k_ = [r["ret"] for r in keep if r["date"][:4] == y]
            d_ = [r["ret"] for r in drop if r["date"][:4] == y]
            if d_:
                cells_.append(f"{y}: 残す{st.mean(k_) * 100:+.0f}%（{len(k_)}）／除く{st.mean(d_) * 100:+.0f}%（{len(d_)}）" if k_ else f"{y}: 除く{st.mean(d_) * 100:+.0f}%（{len(d_)}）")
        w("")
        w(f"- {code} の年ごとの平均（件数）: " + "、".join(cells_))
        w("")
    print("\n".join(L), flush=True)
    w("\n## 2. 少ない売買の判定手順\n")
    for n in (a.robust.split(";") if a.robust else []):
        code, kw = byname[n]
        nbs = []
        for nb in (a.neighbors or "").split(";"):
            if nb and nb in byname and nb != n:
                nbs.append((nb, None, None, byname[nb][1]))
        nt.robust(w, f"{code} {n}", neighbors=[(n, None, None, kw)] + nbs if nbs else (), kw=kw)
    txt = "\n".join(L)
    if a.out:
        open(a.out, "w").write(txt + "\n")
    print(txt)


def cmd_check(a):
    """点検の項目（ルールは変えない）: V8・V9・V10・V13・V14・V15・V16・V18"""
    L = []
    w = L.append
    feats = G["feats"]
    spy = G["spy"]
    spy_c = G["spy_c"]
    w(f"# 恩株ツール: 点検の項目（V8・V9・V10・V13・V14・V15・V16・V18、{dt.date.today()}、株価の最終日 {spy['date'][-1]}）\n")
    base = run4(want_curve=True)
    # V8 恩株ごとの下げと戻るまでの日数
    w("## V8 恩株ごとの最大の下げと、高値を取り戻すまでの日数（今のルールの4期間の売買。恩株になった日から期間の終わりまで）\n")
    w("目安（CXO Advisory）: 最良の10年を送った株でも、その間の最大の下げは平均−32.5%、高値を取り戻すのに平均約10か月。\n")
    w("| 期間 | 銘柄 | 恩株になった日 | 恩株になってからの最大の下げ | 一番長い「高値から戻るまで」（取引日） | 期間の終わりに戻っていない下げ |")
    w("|---|---|---|---|---|---|")
    seen = set()
    for cond, r in zip(bs.CONDS, base):
        for s, d0, d1, mult, why in r["log"]:
            if why != "2倍" or (s, d1) in seen:
                continue
            seen.add((s, d1))
            f = feats[s]
            k0 = f["_pos"][d1]
            end = cond[2] if cond[2] != "9999" else f["date"][-1]
            ks = [k for k in range(k0, len(f["date"])) if f["date"][k] <= end]
            c = f["c"][ks]
            pk = np.maximum.accumulate(c)
            dd = (c / pk - 1).min()
            longest, cur, start = 0, 0, None
            for i in range(len(c)):
                if c[i] >= pk[i]:
                    start = i
                    cur = 0
                else:
                    cur = i - start
                    longest = max(longest, cur)
            open_ = c[-1] < pk[-1]
            w(f"| {cond[0]} | {s} | {d1} | {dd * 100:.0f}% | {longest}（約{longest / 21:.0f}か月） | {'あり（' + f'{(c[-1] / pk[-1] - 1) * 100:.0f}%）' if open_ else 'なし'} |")
    # 台帳
    rows = lt.ledger(feats)
    w(f"\n## V9 台帳の合図のうち、2年以内に買値から−40%に達した割合（{len(rows)}件、2015年以降の今のルールの合図）\n")
    w("目安（Greenwood ほか）: 業種が2年で市場比+100%上げた後、2年以内に−40%に達した割合は54%（業種の値）。ここでは銘柄の値で、売った後も株価を追う。\n")
    hit, tot, by = 0, 0, {}
    for r in rows:
        f = feats[r["sym"]]
        k = f["_pos"][r["buy"]]
        if k + 504 >= len(f["c"]):
            continue
        px = f["o"][k]
        h = bool((f["c"][k:k + 505] <= px * 0.6).any())
        tot += 1
        hit += h
        b = by.setdefault(r["date"][:4], [0, 0])
        b[0] += h
        b[1] += 1
    w(f"2年後まで株価のある合図 {tot}件のうち {hit}件（{hit / max(tot, 1) * 100:.0f}%）。年ごと: " +
      "、".join(f"{y}: {v[0]}/{v[1]}" for y, v in sorted(by.items())))
    # V10 売った後の値上がり
    w("\n## V10 今の売り（−30%の損切り・189日）で降りた株が、その後どれだけ上げたか（台帳）\n")
    w("| 売り方 | 件数 | 売った後1年の最高値が売値の2倍以上 | 1年後に売値より上 | 売った後1年で買値の2倍に届いた | 売った後1年の最高値の中央値（売値比） |")
    w("|---|---|---|---|---|---|")
    for how in ("損切り", "期限"):
        rs = [r for r in rows if r["how"] == how]
        n2 = n_up = n_buy2 = 0
        mx = []
        cnt = 0
        for r in rs:
            f = feats[r["sym"]]
            k = f["_pos"].get(r["end"])
            if k is None or k + 252 >= len(f["c"]):
                continue
            cnt += 1
            sell = f["c"][k]
            hi = f["c"][k + 1:k + 253].max()
            px = f["o"][f["_pos"][r["buy"]]]
            n2 += hi >= 2 * sell
            n_up += f["c"][k + 252] > sell
            n_buy2 += hi >= 2 * px
            mx.append(hi / sell)
        if cnt:
            w(f"| {how} | {cnt} | {n2}（{n2 / cnt * 100:.0f}%） | {n_up}（{n_up / cnt * 100:.0f}%） | {n_buy2}（{n_buy2 / cnt * 100:.0f}%） | {st.median(mx):.2f}倍 |")
    # V13 市場を引いた超過と年ごとの符号
    w("\n## V13 合図の市場を引いた超過（台帳。同じ持ち期間のS&P500（SPY）の上昇を引く）と年ごとの符号\n")
    w("| 年 | 件数 | 1件平均 | SPYの同じ期間の平均 | 超過の平均 | 超過がプラスの割合 |")
    w("|---|---|---|---|---|---|")
    yrs = {}
    for r in rows:
        i0, i1 = spy_k(r["buy"]), spy_k(r["end"])
        if i0 is None or i1 is None:
            continue
        m = spy_c[i1] / G["spy"]["o"][i0] - 1 if "o" in G["spy"] else spy_c[i1] / spy_c[i0 - 1] - 1
        yrs.setdefault(r["date"][:4], []).append((r["ret"], m))
    for y, v in sorted(yrs.items()):
        ex = [a - b for a, b in v]
        w(f"| {y} | {len(v)} | {st.mean(a for a, b in v) * 100:+.1f}% | {st.mean(b for a, b in v) * 100:+.1f}% | {st.mean(ex) * 100:+.1f}% | {sum(1 for x in ex if x > 0) / len(ex) * 100:.0f}% |")
    # V14 連敗の目安
    w("\n## V14 普通に起きる連敗の目安（今のルールの4期間の売買。勝ち＝売った値が買値より上）\n")
    w("| 期間 | 売買の数 | 勝率 | 実際の最長の連敗 | 同じ勝率・回数で乱数1万回: 最長の連敗の中央値 | 上から5% | 上から1% |")
    w("|---|---|---|---|---|---|---|")
    rnd = np.random.default_rng(3)
    for cond, r in zip(bs.CONDS, base):
        tr = [x for x in r["log"] if x[4] in ("2倍", "損切り", "時間", "上場廃止")]
        wins = [x[3] > 1.0 for x in tr]
        n = len(wins)
        p = sum(wins) / n if n else 0
        cur = mx = 0
        for wv in wins:
            cur = 0 if wv else cur + 1
            mx = max(mx, cur)
        sims = []
        for _ in range(10000):
            ww = rnd.random(n) < p
            c_ = m_ = 0
            for wv in ww:
                c_ = 0 if wv else c_ + 1
                m_ = max(m_, c_)
            sims.append(m_)
        w(f"| {cond[0]} | {n} | {p * 100:.0f}% | {mx} | {np.percentile(sims, 50):.0f} | {np.percentile(sims, 95):.0f} | {np.percentile(sims, 99):.0f} |")
    # V15 数え方
    w("\n## V15 合図の数え方の点検\n")
    rep = {}
    for r in rows:
        rep.setdefault((r["sym"], r["date"][:4]), []).append(r)
    dup = sum(len(v) - 1 for v in rep.values() if len(v) > 1)
    once = [v[0] for v in rep.values()]
    w(f"- 同じ銘柄・同じ年の2回目以降の合図: {dup}件（台帳{len(rows)}件のうち）。1年1回に限ると: {lt.summ(once)}（件数・2倍・損切り・平均・中央値）。全部: {lt.summ(rows)}")
    low = [r for r in rows if feats[r["sym"]]["c"][feats[r["sym"]]["_pos"][r["date"]]] < 5]
    w(f"- 合図の日の株価が5ドル未満（今の株価の基準）: {len(low)}件")
    mem = load_members(CACHE)
    miss = [x.strip() for x in open(os.path.join(CACHE, "missing.txt")) if x.strip()]
    gone = [s for s, sp in mem.items() if any(e and e >= "2015-01-01" for _, e in sp)]
    w(f"- 2015年以降にS&P500から外れた銘柄 {len(gone)}社のうち、株価がない（上場廃止などで取れない）銘柄: {len(set(miss) & set(gone))}社（missing.txt）。"
      "株価がない銘柄は合図も損切りも数えられない（生き残りの偏り）。恩株ツールは売上の記録（SEC）のある銘柄だけを対象にするので、その分の偏りも残る")
    # V16 最大下落率と調整後株価
    w("\n## V16 最大下落率の計算と調整後株価の点検\n")
    for cond, r in zip(bs.CONDS, base):
        c = np.array(r["curve"])
        pk = np.maximum.accumulate(c)
        i = int(np.argmin(c / pk))
        j = int(np.argmax(c[:i + 1]))
        w(f"- {cond[0]}: 最大下落率 {(1 - c[i] / pk[i]) * 100:.1f}%（{r['days'][j]} の高値 → {r['days'][i]} の底。終値の資産で毎日計算。日中の安値・含み損は終値で入る）")
    odd = []
    traded = {x[0] for r in base for x in r["log"] if x[0] != "QQQ"}
    for s in sorted(traded):
        f = feats[s]
        dr = f["c"][1:] / f["c"][:-1] - 1
        for i in np.nonzero(np.abs(dr) >= 0.4)[0]:
            d = f["date"][i + 1]
            if d >= "2014-06-01":
                ratio = f["c"][i] / f["c"][i + 1]
                odd.append(f"{s} {d}（{dr[i] * 100:+.0f}%、前日÷当日 {ratio:.2f}）")
    w(f"- 売買した{len(traded)}銘柄で、1日に±40%以上動いた日（分割の調整漏れの疑い）: " + ("、".join(odd) if odd else "なし"))
    # V18 合図を確かめる日のずれ
    w("\n## V18 合図を確かめる日（買う日）を1〜4日ずらしたときのばらつき\n")
    w("| 買う日 | " + " | ".join(f"{c[0]} 年率（最大下落率）" for c in bs.CONDS) + " |")
    w("|---|" + "---|" * len(bs.CONDS))
    res_ = {}
    for n in (1, 2, 3, 4, 5):
        rr = run4({"entry": f"delay{n}"} if n > 1 else None)
        res_[n] = rr
        w(f"| 合図の{n}取引日後の寄り付き{'（今のルール）' if n == 1 else ''} | {nt.cells(rr)} |")
    for j, cond in enumerate(bs.CONDS):
        cs = [res_[n][j]["cagr"] for n in res_]
        ms = [res_[n][j]["mdd"] for n in res_]
        w(f"- {cond[0]}: 年率 {min(cs) * 100:.1f}〜{max(cs) * 100:.1f}%（幅 {(max(cs) - min(cs)) * 100:.1f}pt）、最大下落率 {min(ms) * 100:.0f}〜{max(ms) * 100:.0f}%")
    txt = "\n".join(L)
    if a.out:
        open(a.out, "w").write(txt + "\n")
    print(txt)


def cmd_base(a):
    t0 = time.time()
    res = run4()
    print(nt.cells(res), f"{time.time() - t0:.0f}秒")
    print("前の数字: 39.0%（54%） | 7.6%（67%） | 24.9%（44%） | 42.0%（44%）")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["base", "run", "check", "near"])
    ap.add_argument("--names", help="near: 台帳で分ける案の名前（; 区切り）")
    ap.add_argument("--robust", help="near: 判定手順に当てる案の名前（; 区切り）")
    ap.add_argument("--neighbors", help="near: (c) 近い値に使う案の名前（; 区切り）")
    ap.add_argument("--only")
    ap.add_argument("--out")
    ap.add_argument("--eq", help="run: 2015年〜NVDAを除く期間の形ごとの日々の上昇率を書き出す json（dsr_check.py 用）")
    a = ap.parse_args()
    setup()
    {"base": cmd_base, "run": cmd_run, "near": cmd_near, "check": cmd_check}[a.cmd](a)


if __name__ == "__main__":
    main()
