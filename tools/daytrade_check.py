#!/usr/bin/env python3
"""デイトレードの記事（低位株の「寄り付き前の値上がり上位」を買い、その日のうちに売る）の手法を、データで確かめる（2026-12-13）。

ユーザーの依頼「添付の内容で新分析ツールに取り組んだ方が良いか、それとも全く新しいツールを作成すれば良いか検証して」の検証用。
記事の手順: 寄り付き前（前日の引け後〜当日の寄り付き前）に値上がり率の上位10〜20銘柄（株価0.001〜15ドル）から、
板の買いが強い・ムームー証券のテクニカルが「強気」の銘柄を少しずつ買う。取引時間中は値上がりの勢いが一番強い銘柄に資金を移す。
5分足で「大きく2つ山を越えた辺り」で売る。毎日ノーポジションで終える。損が9,000円（元本8万円の約11%）を超えたらその日はやめる。

データ（どのセッションでも使えるよう ~/.cache/stock_backtest/daytrade/ に置く。あれば取り直さない。保存は backtest_cache.py save）:
  symbols/      米国の上場銘柄の一覧（nasdaqtrader.com の nasdaqlisted.txt・otherlisted.txt。取った日付をファイル名に付ける）
  daily/        各銘柄の日足（2015年〜。Yahooの値段は分割を調整済みなので、分割の情報も一緒に置き、当時の実際の株価に戻して使う）
  m5/<取得日>/  寄り付き前の値上がり上位の候補の5分足（寄り付き前・引け後を含む。Yahooは直近約60日分しか出さない）

使い方:
  python3 tools/daytrade_check.py universe            # 銘柄の一覧（普通株だけ）
  python3 tools/daytrade_check.py fetch-daily         # 日足を取る（ない銘柄だけ。約20〜40分）
  python3 tools/daytrade_check.py daily-test          # 日足で近似した検証（2015年〜。寄り付きで買い、引けで売る）
  python3 tools/daytrade_check.py fetch-m5            # 直近60日の候補の5分足を取る
  python3 tools/daytrade_check.py m5-test             # 5分足での検証（寄り付き前に買う・取引時間中に勢いのある銘柄へ乗り換える）
  python3 tools/daytrade_check.py m5-small            # 小さく利確する形（+1〜5%）を5分足で（等分・乗り換え・その日の損の上限）
  python3 tools/daytrade_check.py daily-small         # 小さく利確する形を2015年〜の日足で（損切りなしは正確、ありは幅）
  python3 tools/daytrade_check.py large-daily         # 案1: 窓を開けて上がった大型株（87銘柄・S&P500）を寄り付きで買う（日足、2015年〜）
  python3 tools/daytrade_check.py large-overlay       # 案1: 今のルールの空き枠でその日のうちに売買した場合の年率・最大下落率
  python3 tools/daytrade_check.py large-fetch-m5      # 案1: 87銘柄＋今のS&P500の5分足を取る（直近60日）
  python3 tools/daytrade_check.py large-m5            # 案1: 5分足で（寄り付き前に買う・寄り付きで買う）

限界（結果の読み方）:
  - 今も上場している銘柄だけ（上場をやめた低位株は入らない）。低位株は上場廃止が多いので、成績は良く出る向き。
  - 板の買い・売りの強さ、ムームー証券の「強気」の表示は、過去のデータがないので再現できない。
  - 日足の検証は、寄り付き前の値上がり率の代わりに「寄り付きの前日比」を使う。
"""
import argparse
import datetime as dt
import gzip
import json
import math
import os
import random
import re
import statistics as st
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import backtest_lib as bl

BASE = os.path.join(bl.DEFAULT_CACHE, "daytrade")
SYMDIR = os.path.join(BASE, "symbols")
DAILY = os.path.join(BASE, "daily")
M5 = os.path.join(BASE, "m5")
FROM = dt.datetime(2014, 12, 1)
UA = bl.UA
EXCL_NAME = re.compile(r"warrant|\bright|\bunit|preferred|\bnotes?\b|debenture|%|subordinated|depositary shares, each representing (a|one)[- ](fortieth|thousandth|hundredth)", re.I)


def curl(url, tries=5):
    for k in range(tries):
        r = subprocess.run(["curl", "-sS", "--compressed", "--max-time", "40", "-A", UA, "-w", "\n%{http_code}", url],
                           capture_output=True)
        out = r.stdout.decode("utf-8", errors="replace")
        body, _, code = out.rpartition("\n")
        if code == "200":
            return body
        if code == "404":
            return None
        time.sleep(2 + 3 * k + random.random() * 2)
    return None


# ---------- 銘柄の一覧 ----------

def latest_symbol_files():
    fs = sorted(os.listdir(SYMDIR))
    nas = [f for f in fs if f.startswith("nasdaqlisted_")][-1]
    oth = [f for f in fs if f.startswith("otherlisted_")][-1]
    return os.path.join(SYMDIR, nas), os.path.join(SYMDIR, oth)


def universe():
    nas, oth = latest_symbol_files()
    syms = {}
    for i, line in enumerate(open(nas, encoding="utf-8", errors="replace")):
        p = line.rstrip("\n").split("|")
        if i == 0 or len(p) < 8 or p[0].startswith("File Creation"):
            continue
        sym, name, test, etf = p[0], p[1], p[3], p[6]
        if test == "Y" or etf == "Y" or EXCL_NAME.search(name):
            continue
        syms[sym.replace(".", "-")] = name
    for i, line in enumerate(open(oth, encoding="utf-8", errors="replace")):
        p = line.rstrip("\n").split("|")
        if i == 0 or len(p) < 8 or p[0].startswith("File Creation"):
            continue
        sym, name, exch, etf, test = p[0], p[1], p[2], p[4], p[6]
        if test == "Y" or etf == "Y" or "$" in sym or EXCL_NAME.search(name):
            continue
        syms[sym.replace(".", "-")] = name
    return syms


def cmd_universe(a):
    u = universe()
    print(f"普通株など {len(u)} 銘柄（ETF・ワラント・ユニット・優先株・社債を除く）", latest_symbol_files())


# ---------- 日足 ----------

def daily_path(sym):
    return os.path.join(DAILY, f"{sym}.json.gz")


def fetch_daily_one(sym):
    path = daily_path(sym)
    if os.path.exists(path):
        return "あり"
    p1, p2 = int(FROM.timestamp()), int(time.time())
    txt = curl(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?interval=1d&period1={p1}&period2={p2}&events=split")
    if not txt:
        return "なし"
    try:
        res = json.loads(txt)["chart"]["result"][0]
    except Exception:
        return "なし"
    ts = res.get("timestamp") or []
    q = (res.get("indicators", {}).get("quote") or [{}])[0]
    off = res.get("meta", {}).get("gmtoffset", -18000)
    rows = {"d": [], "o": [], "h": [], "l": [], "c": [], "v": []}
    for i, t in enumerate(ts):
        o, h, l, c, v = (q.get(k, [None] * len(ts))[i] for k in ("open", "high", "low", "close", "volume"))
        if None in (o, h, l, c):
            continue
        rows["d"].append(dt.datetime.utcfromtimestamp(t + off).strftime("%Y-%m-%d"))
        for k, x in zip("ohlcv", (o, h, l, c, v or 0)):
            rows[k].append(round(x, 6) if k != "v" else int(x))
    sp = []
    for e in (res.get("events", {}).get("splits") or {}).values():
        sp.append([dt.datetime.utcfromtimestamp(e["date"] + off).strftime("%Y-%m-%d"), e["numerator"], e["denominator"]])
    rows["splits"] = sorted(sp)
    rows["meta"] = {"exchange": res.get("meta", {}).get("exchangeName"), "type": res.get("meta", {}).get("instrumentType")}
    os.makedirs(DAILY, exist_ok=True)
    with gzip.open(path, "wt") as f:
        json.dump(rows, f, separators=(",", ":"))
    return "取得"


def cmd_fetch_daily(a):
    u = sorted(universe())
    if a.limit:
        u = u[:a.limit]
    t0 = time.time()
    cnt = {}
    with ThreadPoolExecutor(a.workers) as ex:
        for i, r in enumerate(ex.map(fetch_daily_one, u), 1):
            cnt[r] = cnt.get(r, 0) + 1
            if i % 250 == 0:
                print(f"{i}/{len(u)} {cnt} {time.time() - t0:.0f}秒", flush=True)
    print("終わり", cnt, f"{time.time() - t0:.0f}秒")


def load_daily(sym):
    """分割を戻した「当時の実際の株価」も付けて返す。adj: Yahooの値段（分割を調整済み）、raw係数 = その日より後の分割の積"""
    with gzip.open(daily_path(sym), "rt") as f:
        r = json.load(f)
    n = len(r["d"])
    if n == 0:
        return None
    fac = [1.0] * n
    # Yahooの値段は分割を調整済み: 分割日より前の値段は ×(den/num) されている。当時の値段 = 調整済み × (num/den)（その日より後の分割すべて）
    for d, num, den in r["splits"]:
        if not num or not den:
            continue
        m = num / den
        for i in range(n):
            if r["d"][i] < d:
                fac[i] *= m
    r["fac"] = fac
    return r


# ---------- 日足の検証 ----------

def gap_events(min_gap, lo, hi, since="2015-01-01", until="9999"):
    """寄り付きの前日比が min_gap 以上・前日の終値（当時の値段）が lo〜hi ドルの日を全部集める"""
    ev = {}
    files = sorted(os.listdir(DAILY))
    for fn in files:
        sym = fn[:-8]
        try:
            r = load_daily(sym)
        except Exception:
            continue
        if not r:
            continue
        d, o, h, l, c, v, fac = r["d"], r["o"], r["h"], r["l"], r["c"], r["v"], r["fac"]
        for i in range(1, len(d)):
            if d[i] < since or d[i] > until:
                continue
            pc = c[i - 1]
            if pc <= 0 or o[i] <= 0:
                continue
            raw_pc = pc * fac[i - 1]
            if not (lo <= raw_pc <= hi):
                continue
            # 値段の誤り（寄り付きが高値・安値の外など）と、取引がなかった日を除く
            if not (l[i] <= o[i] <= h[i] and l[i] <= c[i] <= h[i]) or v[i] <= 0 or v[i - 1] <= 0:
                continue
            gap = o[i] / pc - 1
            if gap < min_gap or gap > 20:   # 2,000%超は値段の誤りが多い
                continue
            ev.setdefault(d[i], []).append({
                "sym": sym, "gap": gap, "o": o[i], "h": h[i], "l": l[i], "c": c[i],
                "pc": pc, "raw_pc": raw_pc, "raw_o": o[i] * fac[i], "dv_prev": pc * v[i - 1],
                "nxt_o": o[i + 1] if i + 1 < len(d) else None,
            })
    return ev


def trade_ret(e, mode, sl=0.10, tp=0.10):
    o, h, l, c = e["o"], e["h"], e["l"], e["c"]
    if mode == "引け":
        return c / o - 1
    if mode == "損切り":
        return -sl if l <= o * (1 - sl) else c / o - 1
    if mode == "利確と損切り":   # 両方届いた日は損切りが先とする（厳しめ）
        if l <= o * (1 - sl):
            return -sl
        if h >= o * (1 + tp):
            return tp
        return c / o - 1
    if mode == "利確が先":   # 両方届いた日は利確が先とする（甘め）。本当の成績は「利確と損切り」との間
        if h >= o * (1 + tp):
            return tp
        if l <= o * (1 - sl):
            return -sl
        return c / o - 1
    if mode == "高値で売る（できない上限）":
        return h / o - 1
    raise ValueError(mode)


def equity_stats(days, daily_ret):
    """daily_ret: {日付: その日の資金全体の損益率}。年率・最大下落率（毎日の引けの資金）"""
    eq, peak, mdd = 1.0, 1.0, 0.0
    for d in days:
        eq *= 1 + daily_ret.get(d, 0.0)
        if eq <= 0:
            return -1.0, 1.0, 0.0
        peak = max(peak, eq)
        mdd = max(mdd, 1 - eq / peak)
    yrs = len(days) / 252
    cagr = eq ** (1 / yrs) - 1 if yrs > 0 else 0
    return cagr, mdd, eq


def trading_days(since, until="9999"):
    ds = bl.load_prices(bl.DEFAULT_CACHE, "SPY")["date"]
    return [d for d in ds if since <= d <= until]


def cmd_daily_test(a):
    out = []
    P = out.append
    since = a.since
    days = trading_days(since)
    P(f"# 日足で近似した検証（{since}〜{days[-1]}、{len(days)}取引日）\n")
    P("寄り付きの前日比（寄り付き前の値上がり率の代わり）で毎日の上位N銘柄を選び、寄り付きで同じ金額ずつ買って、その日のうちに売る。"
      "資金全体の1日の損益 = 買った銘柄の損益の平均（買う銘柄がない日は0）。往復の費用（売り買いの差・手数料）は1回の売買あたりの割合で引く。\n")
    P("**今も上場している銘柄だけ（上場をやめた低位株は入らない）なので、成績は良く出る向き。**\n")
    for lo, hi, lab in ((0.1, 15, "0.1〜15ドル"), (1.0, 15, "1〜15ドル")):
        ev = gap_events(0.10, lo, hi, since)
        P(f"\n## 前日の終値（当時の値段）{lab}・寄り付きの前日比+10%以上\n")
        nev = sum(len(v) for v in ev.values())
        P(f"対象の日: {nev:,}件（{len(ev):,}取引日）\n")
        # 1回ごとの成績
        P("### 1回ごとの成績（寄り付きで買う。費用を引く前）\n")
        P("| 選び方 | 件数 | 引けで売る 平均 | 中央値 | 勝率 | 損切り−10%（それ以外は引け） 平均 | 利確+10%・損切り−10% 平均（両方届いた日は損切りが先） | 同（利確が先） | 高値で売る（できない上限）平均 |")
        P("|---|---|---|---|---|---|---|---|---|")
        for topn, mg in ((10, 0.10), (20, 0.10), (10, 0.20), (5, 0.30)):
            rs = {m: [] for m in ("引け", "損切り", "利確と損切り", "利確が先", "高値で売る（できない上限）")}
            for d in days:
                cs = sorted([e for e in ev.get(d, []) if e["gap"] >= mg], key=lambda e: -e["gap"])[:topn]
                for e in cs:
                    for m in rs:
                        rs[m].append(trade_ret(e, m))
            x = rs["引け"]
            if not x:
                continue
            P(f"| 前日比+{mg:.0%}以上の上位{topn} | {len(x):,} | {st.mean(x):+.2%} | {st.median(x):+.2%} | {sum(1 for r in x if r > 0) / len(x):.0%} | "
              f"{st.mean(rs['損切り']):+.2%} | {st.mean(rs['利確と損切り']):+.2%} | {st.mean(rs['利確が先']):+.2%} | {st.mean(rs['高値で売る（できない上限）']):+.2%} |")
        # 資金全体
        P("\n### 資金全体の年率・最大下落率（毎日の上位の銘柄に資金を等分。費用は往復）\n")
        P("| 選び方 | 売り方 | 費用0% 年率 | 最大下落率 | 費用1% 年率 | 最大下落率 | 費用2% 年率 | 最大下落率 |")
        P("|---|---|---|---|---|---|---|---|")
        for topn, mg in ((10, 0.10), (20, 0.10), (5, 0.30)):
            for m in ("引け", "損切り", "利確と損切り", "利確が先"):
                cells = []
                for cost in (0.0, 0.01, 0.02):
                    dr = {}
                    for d in days:
                        cs = sorted([e for e in ev.get(d, []) if e["gap"] >= mg], key=lambda e: -e["gap"])[:topn]
                        if cs:
                            dr[d] = st.mean(trade_ret(e, m) for e in cs) - cost
                    cagr, mdd, _ = equity_stats(days, dr)
                    cells += [f"{cagr:+.1%}" if cagr > -1 else "資金が0", f"{mdd:.0%}"]
                P(f"| +{mg:.0%}以上の上位{topn} | {m} | " + " | ".join(cells) + " |")
        # 年ごと
        P("\n### 年ごと（+10%以上の上位10、引けで売る、費用0%）\n")
        P("| 年 | 件数 | 1回平均 | 勝率 | 資金全体の年間の損益 |")
        P("|---|---|---|---|---|")
        for y in sorted({d[:4] for d in days}):
            yd = [d for d in days if d[:4] == y]
            xs, dr = [], {}
            for d in yd:
                cs = sorted(ev.get(d, []), key=lambda e: -e["gap"])[:10]
                if cs:
                    rr = [trade_ret(e, "引け") for e in cs]
                    xs += rr
                    dr[d] = st.mean(rr)
            if xs:
                _, _, eq = equity_stats(yd, dr)
                P(f"| {y} | {len(xs):,} | {st.mean(xs):+.2%} | {sum(1 for r in xs if r > 0) / len(xs):.0%} | {eq - 1:+.0%} |")
        # 記事の損益のグラフの期間（2025-09-15〜10-23）と直近
        P("\n### 期間ごと（+10%以上の上位10、費用0%。資金全体のその期間の損益）\n")
        P("| 期間 | 件数 | 引けで売る 1回平均 | 勝率 | 引けで売る 期間の損益 | 損切り−10% 期間の損益 | 利確+10%・損切り−10% 期間の損益 |")
        P("|---|---|---|---|---|---|---|")
        for p0, p1, lab2 in (("2025-09-15", "2025-10-23", "記事の損益のグラフの期間 2025-09-15〜10-23"),
                             ("2025-12-20", "2026-12-11", "記事を買った日から今まで 2025-12-20〜2026-12-11"),
                             ("2026-09-18", "2026-12-11", "5分足の検証と同じ期間 2026-09-18〜12-11")):
            pd_ = [d for d in days if p0 <= d <= p1]
            xs, drs = [], {m: {} for m in ("引け", "損切り", "利確と損切り")}
            for d in pd_:
                cs = sorted(ev.get(d, []), key=lambda e: -e["gap"])[:10]
                if cs:
                    xs += [trade_ret(e, "引け") for e in cs]
                    for m in drs:
                        drs[m][d] = st.mean(trade_ret(e, m) for e in cs)
            if xs:
                eqs = [equity_stats(pd_, drs[m])[2] - 1 for m in ("引け", "損切り", "利確と損切り")]
                P(f"| {lab2} | {len(xs):,} | {st.mean(xs):+.2%} | {sum(1 for r in xs if r > 0) / len(xs):.0%} | {eqs[0]:+.0%} | {eqs[1]:+.0%} | {eqs[2]:+.0%} |")
        # 前日比の大きさごと
        P("\n### 寄り付きの前日比の大きさごと（全件、引けで売る、費用0%）\n")
        P("| 寄り付きの前日比 | 件数 | 1回平均 | 中央値 | 勝率 | 引けが寄り付きの−20%以下になった割合 |")
        P("|---|---|---|---|---|---|")
        allx = [e for v in ev.values() for e in v]
        for g0, g1 in ((0.10, 0.20), (0.20, 0.50), (0.50, 1.0), (1.0, 3.0), (3.0, 99)):
            xs = [trade_ret(e, "引け") for e in allx if g0 <= e["gap"] < g1]
            if xs:
                P(f"| +{g0:.0%}〜+{g1:.0%} | {len(xs):,} | {st.mean(xs):+.2%} | {st.median(xs):+.2%} | {sum(1 for r in xs if r > 0) / len(xs):.0%} | {sum(1 for r in xs if r <= -0.2) / len(xs):.0%} |")
    txt = "\n".join(out) + "\n"
    print(txt)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)


# ---------- 5分足 ----------

def m5_dir():
    return os.path.join(M5, dt.date.today().isoformat())


def fetch_m5_one(sym):
    os.makedirs(m5_dir(), exist_ok=True)
    path = os.path.join(m5_dir(), f"{sym}.json.gz")
    if os.path.exists(path):
        return "あり"
    txt = curl(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range=60d&interval=5m&includePrePost=true")
    if not txt:
        return "なし"
    try:
        res = json.loads(txt)["chart"]["result"][0]
        ts = res.get("timestamp") or []
        q = res["indicators"]["quote"][0]
    except Exception:
        return "なし"
    rows = {"t": [], "o": [], "h": [], "l": [], "c": [], "v": []}
    for i, t in enumerate(ts):
        o, h, l, c, v = q["open"][i], q["high"][i], q["low"][i], q["close"][i], q["volume"][i]
        if None in (o, h, l, c):
            continue
        rows["t"].append(t)
        for k, x in zip("ohlcv", (o, h, l, c, v or 0)):
            rows[k].append(round(x, 6) if k != "v" else int(x))
    rows["gmtoffset"] = res.get("meta", {}).get("gmtoffset")
    rows["tz"] = res.get("meta", {}).get("exchangeTimezoneName")
    with gzip.open(path, "wt") as f:
        json.dump(rows, f, separators=(",", ":"))
    return "取得"


def m5_candidates(since):
    """直近の期間で、寄り付きの前日比+5%以上・前日の終値0.1〜15ドルの銘柄（寄り付き前の値上がり上位を取りこぼさないよう、記事の+10〜20%より広く取る）"""
    ev = gap_events(0.05, 0.1, 15, since)
    syms = sorted({e["sym"] for v in ev.values() for e in v})
    return ev, syms


def cmd_fetch_m5(a):
    _, syms = m5_candidates(a.since)
    print(f"5分足を取る銘柄 {len(syms)}（{a.since}〜 に寄り付きの前日比+5%以上の日がある、前日の終値0.1〜15ドル）", flush=True)
    t0, cnt = time.time(), {}
    with ThreadPoolExecutor(a.workers) as ex:
        for i, r in enumerate(ex.map(fetch_m5_one, syms), 1):
            cnt[r] = cnt.get(r, 0) + 1
            if i % 200 == 0:
                print(f"{i}/{len(syms)} {cnt} {time.time() - t0:.0f}秒", flush=True)
    print("終わり", cnt, m5_dir())


def et_parts(t, off):
    x = dt.datetime.utcfromtimestamp(t + off)
    return x.strftime("%Y-%m-%d"), x.hour * 60 + x.minute


def load_m5_days(path):
    with gzip.open(path, "rt") as f:
        r = json.load(f)
    off = r.get("gmtoffset") or -18000
    days = {}
    # 夏時間をまたぐ（11/2 まで夏時間）。gmtoffset は今の値なので、Yahooの5分足の時刻を米東部の時刻に直すのに、日付ごとの夏時間を見る
    for i, t in enumerate(r["t"]):
        u = dt.datetime.utcfromtimestamp(t)
        o2 = -14400 if is_dst(u) else -18000
        d, m = et_parts(t, o2)
        days.setdefault(d, []).append((m, r["o"][i], r["h"][i], r["l"][i], r["c"][i], r["v"][i]))
    return days


def is_dst(u):
    """米国の夏時間（3月の第2日曜 2:00 〜 11月の第1日曜 2:00、UTCで近似）"""
    y = u.year
    mar = dt.datetime(y, 3, 8)
    mar += dt.timedelta(days=(6 - mar.weekday()) % 7)
    nov = dt.datetime(y, 11, 1)
    nov += dt.timedelta(days=(6 - nov.weekday()) % 7)
    return mar + dt.timedelta(hours=7) <= u < nov + dt.timedelta(hours=6)


def cmd_m5_test(a):
    d5 = os.path.join(M5, a.m5day) if a.m5day else sorted(os.path.join(M5, x) for x in os.listdir(M5))[-1]
    ev, _ = m5_candidates(a.since)
    data = {}
    for fn in os.listdir(d5):
        try:
            data[fn[:-8]] = load_m5_days(os.path.join(d5, fn))
        except Exception:
            pass
    # 日足の前日の終値（分割を調整済み。5分足もYahooが分割を調整済みなので、同じ基準）
    prevc = {}
    for d, v in ev.items():
        for e in v:
            prevc[(e["sym"], d)] = (e["pc"], e["raw_pc"], e["c"], e["o"])
    days = sorted({d for (s, d) in prevc if s in data and d in data[s]})
    days = [d for d in days if d >= a.since]
    out = []
    P = out.append
    P(f"# 5分足での検証（{days[0]}〜{days[-1]}、{len(days)}取引日、Yahooの5分足・寄り付き前と引け後を含む）\n")
    P("寄り付き前の値上がり率 = 米東部時間 9:00 までの最後の5分足の終値 ÷ 前日の終値 − 1。前日の終値0.1〜15ドル（当時の値段）。"
      "対象は寄り付きの前日比+5%以上の銘柄だけ（その外の、寄り付き前に上がっていたのに寄り付きで+5%未満に落ちた銘柄は入らない。成績は良く出る向き）。\n")
    trades = {k: [] for k in ("A", "B", "C", "D", "E", "F")}
    daily = {k: {} for k in trades}
    labels = {
        "A": "寄り付き前（9:25の5分足の終値）で買い、引け（15:55の5分足の終値）で売る",
        "B": "寄り付き前に買い、9:30以降の高値から−10%で売る（それ以外は引け）＝「2つ山を越えたら売る」の近似",
        "C": "寄り付き前に買い、取引開始の30分後（10:00）に売る",
        "D": "寄り付き前に買い、取引時間中に買値の−10%で損切り、+10%で利確（それ以外は引け）",
        "E": "10:00に、9:30〜10:00で一番上がった上位3銘柄（寄り付き前の上位20の中）を買い、高値から−10%で売る（それ以外は引け）＝勢いへの乗り換えの近似",
        "F": "寄り付きの成行（9:30の5分足の始値）で買い、引けで売る",
    }
    nsel, tops = [], {}
    for d in days:
        cands = []
        for s in data:
            if (s, d) not in prevc or d not in data[s]:
                continue
            pc = prevc[(s, d)][0]
            bars = data[s][d]
            pre = [b for b in bars if 240 <= b[0] < 570]   # 4:00〜9:30
            reg = [b for b in bars if 570 <= b[0] < 960]   # 9:30〜16:00
            if not pre or len(reg) < 30:
                continue
            at900 = [b for b in pre if b[0] <= 535]       # 8:55の足まで（9:00までの最後の値段）
            at925 = [b for b in pre if b[0] <= 565]
            if not at900 or not at925:
                continue
            pre_chg = at900[-1][4] / pc - 1
            # Yahooの5分足は寄り付き前の出来高が0になっているので、売買の多さは「9:00までに値段が付いた5分足の数」で見る
            pre_n = len(at900)
            cands.append({"s": s, "pre_chg": pre_chg, "pre_n": pre_n, "buy": at925[-1][4], "reg": reg})
        # 寄り付き前の値上がり上位（9:00までに値段の付いた5分足が6本以上。ほとんど売買のない銘柄は買えないため）
        cands = [c for c in cands if c["pre_n"] >= 6 and c["pre_chg"] >= 0.10]
        top = sorted(cands, key=lambda c: -c["pre_chg"])[:a.top]
        tops[d] = top
        nsel.append(len(top))
        for k in trades:
            rs = []
            for c in (top if k != "E" else []):
                b, reg = c["buy"], c["reg"]
                if k == "A":
                    r = reg[-1][4] / b - 1
                elif k == "F":
                    r = reg[-1][4] / reg[0][1] - 1
                elif k == "C":
                    x = [x for x in reg if x[0] <= 595]
                    r = x[-1][4] / b - 1
                elif k == "B":
                    hi, r = b, None
                    for x in reg:
                        hi = max(hi, x[2])
                        if x[3] <= hi * 0.9:
                            r = hi * 0.9 / b - 1
                            break
                    if r is None:
                        r = reg[-1][4] / b - 1
                elif k == "D":
                    r = None
                    for x in reg:
                        if x[3] <= b * 0.9:
                            r = -0.10
                            break
                        if x[2] >= b * 1.1:
                            r = 0.10
                            break
                    if r is None:
                        r = reg[-1][4] / b - 1
                rs.append(r)
            if k == "E":
                mov = []
                for c in top:
                    x = [x for x in c["reg"] if x[0] <= 595]
                    rest = [x for x in c["reg"] if x[0] > 595]
                    if x and rest:
                        mov.append((x[-1][4] / c["reg"][0][1] - 1, x[-1][4], rest))
                for m, b, rest in sorted(mov, key=lambda z: -z[0])[:3]:
                    hi, r = b, None
                    for x in rest:
                        hi = max(hi, x[2])
                        if x[3] <= hi * 0.9:
                            r = hi * 0.9 / b - 1
                            break
                    if r is None:
                        r = rest[-1][4] / b - 1
                    rs.append(r)
            trades[k] += rs
            if rs:
                daily[k][d] = st.mean(rs)
    P(f"1日の銘柄数（寄り付き前の値上がり+10%以上・9:00までに値段の付いた5分足が6本以上、の上位{a.top}）: 平均 {st.mean(nsel):.1f}\n")
    P("| 買い方・売り方 | 件数 | 1回平均 | 中央値 | 勝率 | 資金全体 費用0% の期間の損益 | 最大下落率 | 費用1% の期間の損益 | 費用2% の期間の損益 |")
    P("|---|---|---|---|---|---|---|---|---|")
    for k in trades:
        x = trades[k]
        if not x:
            continue
        cells = []
        for cost in (0.0, 0.01, 0.02):
            dr = {d: v - cost for d, v in daily[k].items()}
            _, mdd, eq = equity_stats(days, dr)
            cells.append((eq - 1, mdd))
        P(f"| {k}: {labels[k]} | {len(x):,} | {st.mean(x):+.2%} | {st.median(x):+.2%} | {sum(1 for r in x if r > 0) / len(x):.0%} | "
          f"{cells[0][0]:+.0%} | {cells[0][1]:.0%} | {cells[1][0]:+.0%} | {cells[2][0]:+.0%} |")
    # D（利確・損切り）の幅を変えた形（選びすぎに注意: 全部の形を載せる）
    P("\n### D の利確・損切りの幅を変えた形（寄り付き前の9:25に買う。どちらにも届かなければ引けで売る。全部の形を載せる）\n")
    P("| 利確 | 損切り | 件数 | 1回平均 | 勝率 | 費用0% の期間の損益 | 最大下落率 | 費用1% の期間の損益 | 費用2% の期間の損益 |")
    P("|---|---|---|---|---|---|---|---|---|")
    for tp in (0.05, 0.10, 0.20, 0.30):
        for sl in (0.05, 0.10, 0.20):
            xs, dr = [], {}
            for d in days:
                rs = []
                for c in tops.get(d, []):
                    b, r = c["buy"], None
                    for x in c["reg"]:
                        if x[3] <= b * (1 - sl):
                            r = -sl
                            break
                        if x[2] >= b * (1 + tp):
                            r = tp
                            break
                    rs.append(r if r is not None else c["reg"][-1][4] / b - 1)
                if rs:
                    xs += rs
                    dr[d] = st.mean(rs)
            cells = []
            for cost in (0.0, 0.01, 0.02):
                _, mdd, eq = equity_stats(days, {d: v - cost for d, v in dr.items()})
                cells.append((eq - 1, mdd))
            P(f"| +{tp:.0%} | −{sl:.0%} | {len(xs):,} | {st.mean(xs):+.2%} | {sum(1 for r in xs if r > 0) / len(xs):.0%} | "
              f"{cells[0][0]:+.0%} | {cells[0][1]:.0%} | {cells[1][0]:+.0%} | {cells[2][0]:+.0%} |")
    # 記事の前提「寄り付き前に動いた銘柄は、取引時間中も大きく動く」
    P("\n## 記事の前提「寄り付き前に大きく動いた銘柄は、取引時間中も大きく動く」の確かめ\n")
    P("| 寄り付き前（9:00）の値上がり率 | 件数 | 取引時間中の値幅（高値÷安値−1）の中央値 | 寄り付き前の値段（9:25）から引けまでの平均 | 中央値 | 引けで上がっていた割合 | 9:25の値段より上の高値を付けた割合 |")
    P("|---|---|---|---|---|---|---|")
    rows = []
    for d in days:
        for s in data:
            if (s, d) not in prevc or d not in data[s]:
                continue
            pc = prevc[(s, d)][0]
            bars = data[s][d]
            pre = [b for b in bars if 240 <= b[0] <= 535]
            p925 = [b for b in bars if 240 <= b[0] <= 565]
            reg = [b for b in bars if 570 <= b[0] < 960]
            if not pre or not p925 or len(reg) < 30:
                continue
            if len(pre) < 6:
                continue
            hi, lo = max(x[2] for x in reg), min(x[3] for x in reg)
            rows.append((pre[-1][4] / pc - 1, hi / lo - 1, reg[-1][4] / p925[-1][4] - 1, hi > p925[-1][4] * 1.0001))
    for g0, g1 in ((0.0, 0.10), (0.10, 0.20), (0.20, 0.50), (0.50, 1.0), (1.0, 99)):
        x = [r for r in rows if g0 <= r[0] < g1]
        if x:
            P(f"| +{g0:.0%}〜+{g1:.0%} | {len(x):,} | {st.median(r[1] for r in x):.0%} | {st.mean(r[2] for r in x):+.2%} | {st.median(r[2] for r in x):+.2%} | "
              f"{sum(1 for r in x if r[2] > 0) / len(x):.0%} | {sum(1 for r in x if r[3]) / len(x):.0%} |")
    txt = "\n".join(out) + "\n"
    print(txt)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)


# ---------- 小さく利確する形（2026-12-13 ユーザーの指示「小さく利確する形で確かめ直して」） ----------
# 記事の「欲張らずに総額5〜15ドル程度でもプラスで終える」（元本8万円≒530ドルの約1〜3%）を、+1〜5%で利確する形として確かめる。
# 約定: 利確の指値・損切りの逆指値は、その値段に届いた5分足でちょうど約定（寄り付き・足の始値がすでに越えていれば始値）。
#       同じ5分足で両方に届いたときは損切りが先（厳しめ）。どちらにも届かなければ引け（15:55の5分足の終値）で売る（マイルール④）。

SMALL_TP = (0.01, 0.02, 0.03, 0.05)
SMALL_SL = (None, 0.05, 0.10, 0.20)
COSTS4 = (0.0, 0.005, 0.01, 0.02)


def m5_day_lists(since, m5day=None, top=20):
    """日ごとの「寄り付き前の値上がり上位」（9:00で+10%以上、9:00までに値段の付いた5分足が6本以上）の一覧"""
    d5 = os.path.join(M5, m5day) if m5day else sorted(os.path.join(M5, x) for x in os.listdir(M5))[-1]
    ev, _ = m5_candidates(since)
    data = {}
    for fn in os.listdir(d5):
        try:
            data[fn[:-8]] = load_m5_days(os.path.join(d5, fn))
        except Exception:
            pass
    prevc = {(e["sym"], d): e["pc"] for d, v in ev.items() for e in v}
    days = sorted({d for (s, d) in prevc if s in data and d in data[s] and d >= since})
    tops = {}
    for d in days:
        cands = []
        for s in data:
            pc = prevc.get((s, d))
            if pc is None or d not in data[s]:
                continue
            bars = data[s][d]
            reg = [b for b in bars if 570 <= b[0] < 960]
            at900 = [b for b in bars if 240 <= b[0] <= 535]
            at925 = [b for b in bars if 240 <= b[0] <= 565]
            if len(reg) < 30 or len(at900) < 6 or not at925:
                continue
            chg = at900[-1][4] / pc - 1
            if chg < 0.10:
                continue
            cands.append({"s": s, "pc": pc, "pre_chg": chg, "p925": at925[-1][4], "reg": reg})
        tops[d] = sorted(cands, key=lambda c: -c["pre_chg"])[:top]
    return days, tops


def exit_scan(b, bars, tp, sl):
    """b で買った後の5分足 bars を順に見て、(損益率, 売った足の番号) を返す"""
    t_up = b * (1 + tp)
    t_dn = b * (1 - sl) if sl else None
    for i, x in enumerate(bars):
        o, h, l = x[1], x[2], x[3]
        # 足の始値がすでに越えていれば始値で約定（寄り付き前に買った形で、寄り付きが損切りの値段より下に開いた場合など）
        if t_dn is not None and l <= t_dn:
            return min(o, t_dn) / b - 1, i
        if h >= t_up:
            return max(o, t_up) / b - 1, i
    return bars[-1][4] / b - 1, len(bars) - 1


def small_equal(days, tops, buy, tp, sl, n):
    """寄り付き前の上位 n 銘柄に資金を等分して買い、1銘柄1回だけ（売ったらその日は終わり）"""
    tr, daily = [], {}
    for d in days:
        rs = []
        for c in tops[d][:n]:
            reg = c["reg"]
            b = c["p925"] if buy == "pre" else reg[0][1]
            r, _ = exit_scan(b, reg, tp, sl)
            rs.append(r)
        if rs:
            tr += rs
            daily[d] = rs
    return tr, daily


def small_rotate(days, tops, tp, sl, k, cost, day_stop=0.1125):
    """記事に近い形: 寄り付き前の上位 k 銘柄を9:25に資金を k 等分して買う。売ったら、その足の終わりに、
    上位20の中で直前30分の上がり方が一番大きい銘柄（その日に売った銘柄と保有中を除く、30分で+0%より上）に乗り換える。15:30以降は新しく買わない。
    その日の資金全体（時価）が −11.25%（元本8万円で9,000円）になったら全部売ってその日はやめる（マイルール⑤）。"""
    tr, daily = [], {}
    for d in days:
        cs = tops[d]
        if not cs:
            continue
        # 足の時刻 → 値段 の表（9:30〜15:55）
        tl = sorted({x[0] for c in cs for x in c["reg"]})
        px = [{x[0]: x for x in c["reg"]} for c in cs]
        slots = []   # [銘柄の番号 or None, 買値, その枠の資金]
        used = set()
        for j in range(min(k, len(cs))):
            slots.append([j, cs[j]["p925"], 1.0])
            used.add(j)
        while len(slots) < k:
            slots.append([None, None, 1.0])
        last = {}
        stopped = False
        for ti, t in enumerate(tl):
            # 保有中の判定
            for sl_ in slots:
                j = sl_[0]
                if j is None or t not in px[j]:
                    continue
                x = px[j][t]
                last[j] = x[4]
                b = sl_[1]
                r = None
                if sl and x[3] <= b * (1 - sl):
                    r = min(x[1], b * (1 - sl)) / b - 1
                elif x[2] >= b * (1 + tp):
                    r = max(x[1], b * (1 + tp)) / b - 1
                if r is not None:
                    tr.append(r)
                    sl_[2] *= 1 + r - cost
                    sl_[0], sl_[1] = None, None
            # その日の損の上限（時価）
            val = 0.0
            for sl_ in slots:
                j = sl_[0]
                if j is None:
                    val += sl_[2]
                else:
                    p = last.get(j, sl_[1])
                    val += sl_[2] * (1 + p / sl_[1] - 1 - cost)
            if val / k <= 1 - day_stop:
                for sl_ in slots:
                    j = sl_[0]
                    if j is not None:
                        r = last.get(j, sl_[1]) / sl_[1] - 1
                        tr.append(r)
                        sl_[2] *= 1 + r - cost
                        sl_[0] = None
                stopped = True
                break
            # 空いた枠を、勢いの一番強い銘柄で埋める
            if t >= 930:
                continue
            free = [sl_ for sl_ in slots if sl_[0] is None]
            if not free:
                continue
            held = {sl_[0] for sl_ in slots if sl_[0] is not None}
            mom = []
            for j, c in enumerate(cs):
                if j in used or j in held or t not in px[j]:
                    continue
                prev = [px[j][u] for u in tl[max(0, ti - 6):ti] if u in px[j]]
                if not prev:
                    continue
                m = px[j][t][4] / prev[0][4] - 1
                if m > 0:
                    mom.append((m, j))
            for sl_, (m, j) in zip(free, sorted(mom, reverse=True)):
                sl_[0], sl_[1] = j, px[j][t][4]
                used.add(j)
        if not stopped:
            for sl_ in slots:
                j = sl_[0]
                if j is not None:
                    r = cs[j]["reg"][-1][4] / sl_[1] - 1
                    tr.append(r)
                    sl_[2] *= 1 + r - cost
        daily[d] = sum(sl_[2] for sl_ in slots) / k - 1
    return tr, daily


def fmt_eq(days, dr):
    _, mdd, eq = equity_stats(days, dr)
    return f"{eq - 1:+.0%}", f"{mdd:.0%}"


def cmd_m5_small(a):
    days, tops = m5_day_lists(a.since, a.m5day, 20)
    out = []
    P = out.append
    P(f"# 小さく利確する形（5分足、{days[0]}〜{days[-1]}、{len(days)}取引日）\n")
    P("寄り付き前の値上がり上位（米東部9:00で前日の終値から+10%以上、9:00までに値段の付いた5分足が6本以上）。"
      "利確の指値・損切りの逆指値は届いた5分足でちょうど約定（足の始値がすでに越えていれば始値）、同じ足で両方に届いたら損切りが先、どちらにも届かなければ引けで売る。"
      "費用は1回の売買（往復）ごとに引く。\n")
    P(f"1日の候補の数: 平均 {st.mean(len(tops[d]) for d in days):.1f}（上位20まで）\n")
    for n in (20, 10):
        for buy, blab in (("pre", "寄り付き前の9:25の値段で買う"), ("open", "寄り付き（9:30の始値）で買う")):
            P(f"\n## 上位{n}に資金を等分、{blab}（1銘柄1回、売ったらその日は終わり）\n")
            P("| 利確 | 損切り | 件数 | 1回平均 | 中央値 | 勝率 | 利確に届いた割合 | 60日の損益 費用0% | 最大下落率 | 費用0.5% | 費用1% | 費用2% |")
            P("|---|---|---|---|---|---|---|---|---|---|---|---|")
            for tp in SMALL_TP:
                for sl in SMALL_SL:
                    tr, daily = small_equal(days, tops, buy, tp, sl, n)
                    cells = []
                    for cost in COSTS4:
                        dr = {d: st.mean(r - cost for r in v) for d, v in daily.items()}
                        cells.append(fmt_eq(days, dr))
                    hit = sum(1 for r in tr if r >= tp - 1e-9) / len(tr)
                    P(f"| +{tp:.0%} | {'なし' if not sl else f'−{sl:.0%}'} | {len(tr):,} | {st.mean(tr):+.2%} | {st.median(tr):+.2%} | "
                      f"{sum(1 for r in tr if r > 0) / len(tr):.0%} | {hit:.0%} | {cells[0][0]} | {cells[0][1]} | {cells[1][0]} | {cells[2][0]} | {cells[3][0]} |")
    for k in (3, 5):
        P(f"\n## 記事に近い形: 寄り付き前の上位{k}を9:25に買い、利確・損切りしたら勢いの一番強い銘柄に乗り換える（その日の損が11.25%でやめる）\n")
        P("乗り換え先は、その日の寄り付き前の上位20の中で、直前30分の上がり方が一番大きい銘柄（その日に売った銘柄と保有中を除く）。15:30以降は新しく買わない。\n")
        P("| 利確 | 損切り | 売買の回数 | 1日あたり | 1回平均（費用前） | 勝率 | 60日の損益 費用0% | 最大下落率 | 費用0.5% | 最大下落率 | 費用1% | 費用2% |")
        P("|---|---|---|---|---|---|---|---|---|---|---|---|")
        for tp in SMALL_TP:
            for sl in SMALL_SL:
                cells, base = [], None
                for cost in COSTS4:
                    tr, daily = small_rotate(days, tops, tp, sl, k, cost)
                    if base is None:
                        base = tr
                    cells.append(fmt_eq(days, daily))
                P(f"| +{tp:.0%} | {'なし' if not sl else f'−{sl:.0%}'} | {len(base):,} | {len(base) / len(days):.1f} | {st.mean(base):+.2%} | "
                  f"{sum(1 for r in base if r > 0) / len(base):.0%} | {cells[0][0]} | {cells[0][1]} | {cells[1][0]} | {cells[1][1]} | {cells[2][0]} | {cells[3][0]} |")
    txt = "\n".join(out) + "\n"
    print(txt)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)


def cmd_daily_small(a):
    """2015年〜の日足で、寄り付きで買って +1〜5% で利確する形。損切りなしは日足でも順番の問題がなく正確に出る。
    損切りありは、同じ日に両方届いたときの順番が日足では分からないので、損切りが先（厳しめ）〜利確が先（甘め）の幅で出す。"""
    since = a.since
    days = trading_days(since)
    out = []
    P = out.append
    P(f"# 小さく利確する形（日足で近似、{since}〜{days[-1]}、{len(days)}取引日）\n")
    P("前日の終値（当時の値段）0.1〜15ドル、寄り付きの前日比+10%以上の上位10を、寄り付きで資金を等分して買う。"
      "利確はその値段にちょうど約定、どちらにも届かなければ引けで売る。今も上場している銘柄だけ（成績は良く出る向き）。\n")
    ev = gap_events(0.10, 0.1, 15, since)
    pick = {d: sorted(ev.get(d, []), key=lambda e: -e["gap"])[:10] for d in days}

    def ret(e, tp, sl, tp_first):
        o, h, l, c = e["o"], e["h"], e["l"], e["c"]
        up = h >= o * (1 + tp)
        dn = sl is not None and l <= o * (1 - sl)
        if up and dn:
            return tp if tp_first else -sl
        if dn:
            return -sl
        if up:
            return tp
        return c / o - 1

    P("| 利確 | 損切り | 件数 | 1回平均（厳しめ〜甘め） | 勝率 | 利確に届いた割合 | 年率 費用0%（厳しめ〜甘め） | 最大下落率 | 年率 費用0.5% | 年率 費用1% |")
    P("|---|---|---|---|---|---|---|---|---|---|")
    for tp in SMALL_TP:
        for sl in SMALL_SL:
            res = {}
            for tf in (False, True):
                xs, dr = [], {}
                for d in days:
                    if pick[d]:
                        rr = [ret(e, tp, sl, tf) for e in pick[d]]
                        xs += rr
                        dr[d] = rr
                res[tf] = (xs, dr)
            xs0 = res[False][0]
            hit = sum(1 for e in (e for d in days for e in pick[d]) if e["h"] >= e["o"] * (1 + tp)) / len(xs0)

            def cg(tf, cost):
                cagr, mdd, _ = equity_stats(days, {d: st.mean(r - cost for r in v) for d, v in res[tf][1].items()})
                return cagr, mdd
            c0s, c0t = cg(False, 0), cg(True, 0)
            c05s, c05t = cg(False, 0.005), cg(True, 0.005)
            c1s, c1t = cg(False, 0.01), cg(True, 0.01)
            same = sl is None
            m = lambda xs: f"{st.mean(xs):+.2%}"
            rng = lambda s_, t_: (f"{s_:+.1%}" if same else f"{s_:+.1%}〜{t_:+.1%}")
            P(f"| +{tp:.0%} | {'なし' if not sl else f'−{sl:.0%}'} | {len(xs0):,} | {m(xs0) if same else m(xs0) + '〜' + m(res[True][0])} | "
              f"{sum(1 for r in xs0 if r > 0) / len(xs0):.0%} | {hit:.0%} | {rng(c0s[0], c0t[0])} | {c0s[1]:.0%} | {rng(c05s[0], c05t[0])} | {rng(c1s[0], c1t[0])} |")
    # 損切りなしの年ごと
    P("\n## 損切りなし・+2%で利確の年ごと（費用0%、正確）\n")
    P("| 年 | 件数 | 1回平均 | 勝率 | 利確に届いた割合 | 届かなかった売買の平均（引けで売った損益） | 資金全体の年間の損益 |")
    P("|---|---|---|---|---|---|---|")
    for y in sorted({d[:4] for d in days}):
        yd = [d for d in days if d[:4] == y]
        xs, miss, dr = [], [], {}
        for d in yd:
            if pick[d]:
                rr = [ret(e, 0.02, None, False) for e in pick[d]]
                xs += rr
                miss += [r for r in rr if r < 0.02 - 1e-9]
                dr[d] = st.mean(rr)
        if xs:
            _, _, eq = equity_stats(yd, dr)
            P(f"| {y} | {len(xs):,} | {st.mean(xs):+.2%} | {sum(1 for r in xs if r > 0) / len(xs):.0%} | {1 - len(miss) / len(xs):.0%} | {st.mean(miss):+.2%} | {eq - 1:+.0%} |")
    txt = "\n".join(out) + "\n"
    print(txt)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)


# ---------- 案1: 同じ考え方を新分析ツールの銘柄（大型株）で確かめる（2026-12-13 ユーザーの指示「案1を検証して」） ----------
# 寄り付き前（＝寄り付きの窓）に大きく上がった 87銘柄・S&P500（その日の構成銘柄）を、当日の寄り付き（または寄り付き前）で買う。
# 売り方: その日のうちに（引け・+1〜5%で利確・損切り）、または数日持つ（損切りは今のルールと同じ買値の15%下）。
# 今のルールの空き枠に入れた場合: 今のルールの毎日の資金（OPT_EQDUMP、乱数10通りの売買の記録）から、その日に空いている枠の数を数え、
#   空いた枠（1枠＝資金の25%）でその日のうちに売る形を行ったとして、その日の損益を足す（その日のうちに売るので、今のルールの売買とはぶつからない）。

LG_COSTS = (0.0, 0.001, 0.002)   # 往復。大型株は売りと買いの気配の差が小さい（backtest_lib の片道0.05〜0.1%に合わせる）
LG_GAPS = (0.02, 0.03, 0.05)
LG_TP = (0.01, 0.02, 0.03, 0.05)
LG_SL = (None, 0.02, 0.03, 0.05)
EQDUMP = {"87銘柄": ("OPT_EQDUMP_V60d10e20_87銘柄_2026-12-07.json",
                    "買う順番: RSの高い順＋遅らせて買う 急落の底 合図の日の終値の2%下の指値（3日間）＋テーマの外の強い銘柄で空き枠を埋める（OPT_OUTSIDE=1、毎朝のツールと同じ）"),
          "全業種": ("OPT_EQDUMP_V60d10e20_全業種_2026-12-07.json",
                    "買う順番: RSの高い順＋遅らせて買う 急落の底 合図の日の終値の2%下の指値（3日間）")}


def watch87():
    """今の87銘柄（backtest_retest.py の --watch87 と同じ読み方。指数・ETFの行は入らない）"""
    md = open(os.path.join(os.path.dirname(HERE), "新分析ツール", "テーマ監視銘柄.md"), encoding="utf-8").read()
    return sorted({m.group(1) for m in re.finditer(r"(?m)^\| ([A-Z][A-Z0-9.\-]*) \|", md) if m.group(1) != "ティッカー"})


def large_events(univ, min_gap=0.02, since="2015-01-01"):
    """{日付: [窓の日]}。univ = "87銘柄"（今の87銘柄、後知恵あり）／"S&P500"（その日の構成銘柄、後知恵なし）"""
    if univ == "87銘柄":
        syms, mem = watch87(), None
    else:
        mem = bl.load_members(bl.DEFAULT_CACHE)
        syms = sorted(mem)
    ev = {}
    for s in syms:
        p = bl.load_prices(bl.DEFAULT_CACHE, s)
        if not p:
            continue
        d, o, h, l, c, v = p["date"], p["o"], p["h"], p["l"], p["c"], p["v"]
        n = len(d)
        for i in range(20, n):
            if d[i] < since:
                continue
            if mem is not None and not bl.is_member(mem[s], d[i]):
                continue
            if c[i - 1] <= 0 or not (l[i] <= o[i] <= h[i]):
                continue
            # 値段の誤り・売買のほとんどない日を除く（出来高0の日、直前20日の平均の売買代金が125万ドル未満。今のツールのバックテストと同じ水準）
            if v[i] <= 0 or v[i - 1] <= 0 or sum(c[k] * v[k] for k in range(i - 20, i)) / 20 < 1_250_000:
                continue
            g = o[i] / c[i - 1] - 1
            if g < min_gap or g > 1.0:
                continue
            # 数日持つ形のために、その後10日の値段も持つ
            fut = [(o[j], h[j], l[j], c[j]) for j in range(i, min(n, i + 10))]
            ev.setdefault(d[i], []).append({"sym": s, "gap": g, "o": o[i], "h": h[i], "l": l[i], "c": c[i], "fut": fut})
    return ev


def lg_intraday(e, tp, sl, tp_first=False):
    o, h, l, c = e["o"], e["h"], e["l"], e["c"]
    up = tp is not None and h >= o * (1 + tp)
    dn = sl is not None and l <= o * (1 - sl)
    if up and dn:
        return tp if tp_first else -sl
    if dn:
        return -sl
    if up:
        return tp
    return c / o - 1


def lg_hold(e, ndays, stop=0.15):
    """寄り付きで買い、ndays 日目の引けで売る（1＝その日の引け）。安値が買値の15%下に届いたらそこで売る"""
    b = e["o"]
    fut = e["fut"][:ndays]
    for (o, h, l, c) in fut:
        if l <= b * (1 - stop):
            return min(o, b * (1 - stop)) / b - 1
    return fut[-1][3] / b - 1


def lg_picks(ev, days, gap, top):
    return {d: sorted([e for e in ev.get(d, []) if e["gap"] >= gap], key=lambda e: -e["gap"])[:top] for d in days}


def cmd_large_daily(a):
    days = trading_days(a.since)
    out = []
    P = out.append
    P(f"# 案1: 寄り付きで窓を開けて上がった大型株を寄り付きで買う（日足、{a.since}〜{days[-1]}、{len(days)}取引日）\n")
    P("87銘柄＝今の監視銘柄（後知恵あり）。S&P500＝その日の構成銘柄（後知恵なし。株価の取れない122銘柄は入らない）。"
      "出来高0の日・直前20日の平均の売買代金125万ドル未満の日は除く。窓＝寄り付き÷前日の終値−1（寄り付き前の値上がり率の代わり）。利確・損切りはその値段にちょうど約定。"
      "日足では同じ日に利確と損切りの両方に届いたときの順番が分からないので、損切りありの形は「損切りが先（厳しめ）〜利確が先（甘め）」の幅で出す。損切りなしの形は正確。\n")
    for univ in ("87銘柄", "S&P500"):
        ev = large_events(univ, min(LG_GAPS), a.since)
        P(f"\n## {univ}\n")
        P("窓の日の数: " + "、".join(f"+{g:.0%}以上 {sum(1 for v in ev.values() for e in v if e['gap'] >= g):,}件" for g in LG_GAPS) + "\n")
        P("### その日のうちに売る形（窓の日は全部買う。1回ごと、費用を引く前）\n")
        P("| 窓 | 利確 | 損切り | 件数 | 1回平均（厳しめ〜甘め） | 勝率 | 利確に届いた割合 |")
        P("|---|---|---|---|---|---|---|")
        for g in LG_GAPS:
            es = [e for v in ev.values() for e in v if e["gap"] >= g]
            if not es:
                continue
            xs = [e["c"] / e["o"] - 1 for e in es]
            P(f"| +{g:.0%} | なし（引けで売る） | なし | {len(es):,} | {st.mean(xs):+.2%} | {sum(1 for r in xs if r > 0) / len(xs):.0%} | ― |")
            for tp in LG_TP:
                for sl in LG_SL:
                    a0 = [lg_intraday(e, tp, sl, False) for e in es]
                    a1 = [lg_intraday(e, tp, sl, True) for e in es]
                    hit = sum(1 for e in es if e["h"] >= e["o"] * (1 + tp)) / len(es)
                    m = f"{st.mean(a0):+.2%}" if sl is None else f"{st.mean(a0):+.2%}〜{st.mean(a1):+.2%}"
                    P(f"| +{g:.0%} | +{tp:.0%} | {'なし' if sl is None else f'−{sl:.0%}'} | {len(es):,} | {m} | {sum(1 for r in a0 if r > 0) / len(a0):.0%} | {hit:.0%} |")
        P("\n### 数日持つ形（寄り付きで買い、N日目の引けで売る。損切りは買値の15%下。1回ごと、費用を引く前）\n")
        P("| 窓 | 持つ日数 | 件数 | 1回平均 | 中央値 | 勝率 | 2015〜2021年 1回平均 | 2022年〜 1回平均 |")
        P("|---|---|---|---|---|---|---|---|")
        for g in LG_GAPS:
            es = [(d, e) for d, v in ev.items() for e in v if e["gap"] >= g]
            for nd in (1, 2, 3, 5, 10):
                xs = [(d, lg_hold(e, nd)) for d, e in es if len(e["fut"]) >= nd]
                if not xs:
                    continue
                r = [x for _, x in xs]
                r1 = [x for d, x in xs if d < "2022"]
                r2 = [x for d, x in xs if d >= "2022"]
                P(f"| +{g:.0%} | {nd}日 | {len(r):,} | {st.mean(r):+.2%} | {st.median(r):+.2%} | {sum(1 for x in r if x > 0) / len(r):.0%} | "
                  f"{st.mean(r1) if r1 else 0:+.2%} | {st.mean(r2) if r2 else 0:+.2%} |")
        # 年ごと（窓+3%、引けで売る／+2%利確・損切りなし）
        P("\n### 年ごと（窓+3%以上、全部買う。費用を引く前）\n")
        P("| 年 | 件数 | 引けで売る 1回平均 | +2%利確・損切りなし 1回平均 | +2%利確に届いた割合 | 5日持つ 1回平均 |")
        P("|---|---|---|---|---|---|")
        for y in sorted({d[:4] for d in days}):
            es = [e for d, v in ev.items() if d[:4] == y for e in v if e["gap"] >= 0.03]
            if not es:
                continue
            x1 = [e["c"] / e["o"] - 1 for e in es]
            x2 = [lg_intraday(e, 0.02, None) for e in es]
            x3 = [lg_hold(e, 5) for e in es if len(e["fut"]) >= 5]
            hit = sum(1 for e in es if e["h"] >= e["o"] * 1.02) / len(es)
            P(f"| {y} | {len(es):,} | {st.mean(x1):+.2%} | {st.mean(x2):+.2%} | {hit:.0%} | {st.mean(x3) if x3 else 0:+.2%} |")
    txt = "\n".join(out) + "\n"
    print(txt)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)


def held_counts(trades, days):
    idx = {d: i for i, d in enumerate(days)}
    diff = [0] * (len(days) + 1)
    for r in trades:
        b, s = r[0], r[1] or days[-1]
        if b not in idx:
            continue
        i0 = idx[b]
        i1 = idx.get(s, len(days) - 1)
        diff[i0] += 1
        diff[i1 + 1] -= 1
    out, run = [], 0
    for i in range(len(days)):
        run += diff[i]
        out.append(run)
    return out


def eq_stats(eq, days, lo=None, hi=None):
    xs = [(d, v) for d, v in zip(days, eq) if (lo is None or d >= lo) and (hi is None or d <= hi) and v is not None]
    if len(xs) < 2:
        return None, None
    e0 = xs[0][1]
    peak, mdd = e0, 0.0
    for _, v in xs:
        peak = max(peak, v)
        mdd = max(mdd, 1 - v / peak)
    yrs = (len(xs) - 1) / 252
    return (xs[-1][1] / e0) ** (1 / yrs) - 1, mdd


def cmd_large_overlay(a):
    out = []
    P = out.append
    P("# 案1: 今のルールの空き枠で、窓を開けて上がった大型株をその日のうちに売買した場合（今のルールの資金に足す）\n")
    P("今のルールの毎日の資金（`OPT_EQDUMP_V60d10e20_*_2026-12-07.json`、株価12/04まで、売買の記録のある乱数10通り）から、"
      "その日に持っている銘柄の数を数え（買った日〜売った日を保有中とする。売った日の枠は使わない＝厳しめ）、空いた枠（1枠＝資金の25%）で、"
      "その日の窓の大きい順に1枠1銘柄ずつ寄り付きで買い、その日のうちに売ったとする。その日の資金全体の損益 = 今のルールの損益 + Σ(25% × その売買の損益 − 費用)。"
      "損切りありの形は日足では順番が分からないので、損切りが先（厳しめ）と利確が先（甘め）の両方を出す。乱数10通りの中央値。\n")
    forms = [("引けで売る", None, None)] + [(f"+{tp:.0%}で利確・損切りなし", tp, None) for tp in LG_TP] + \
            [("+2%で利確・−2%で損切り", 0.02, 0.02), ("+3%で利確・−3%で損切り", 0.03, 0.03), ("+5%で利確・−5%で損切り", 0.05, 0.05)]
    for base, (fn, key) in EQDUMP.items():
        j = json.load(open(os.path.join(bl.DEFAULT_CACHE, "results", fn)))[key]
        days = j["days"]
        univ = "87銘柄" if base == "87銘柄" else "S&P500"
        ev = large_events(univ, min(LG_GAPS), days[0])
        helds = [held_counts(tr, days) for tr in j["trades"]]
        eqs = j["eq"][:len(helds)]
        P(f"\n## {base}（今のルール。買う銘柄: {univ}）\n")
        free_share = st.mean(sum(max(0, 4 - h) for h in hc) / (4 * len(days)) for hc in helds)
        P(f"空いている枠の割合（平均）: {free_share:.0%}\n")
        P("| 窓 | 売り方 | 費用（往復） | 1年あたりの売買 | 年率（2015年〜） | 最大下落率 | 2015〜2021年 年率 | 2022年〜 年率 |")
        P("|---|---|---|---|---|---|---|---|")
        b = [eq_stats(e, days) for e in eqs]
        b1 = [eq_stats(e, days, hi="2021-12-31")[0] for e in eqs]
        b2 = [eq_stats(e, days, lo="2022-01-01")[0] for e in eqs]
        P(f"| ― | 今のルールだけ | ― | ― | {st.median(x[0] for x in b):.1%} | {st.median(x[1] for x in b):.1%} | {st.median(b1):.1%} | {st.median(b2):.1%} |")
        for g in LG_GAPS:
            picks = lg_picks(ev, days, g, 4)
            for name, tp, sl in forms:
                for tf in ((False,) if sl is None else (False, True)):
                    for cost in LG_COSTS:
                        res, n_tr = [], []
                        for e0, hc in zip(eqs, helds):
                            ne, cnt = [e0[0]], 0
                            for i in range(1, len(days)):
                                if e0[i] is None or e0[i - 1] is None:
                                    ne.append(ne[-1])
                                    continue
                                rb = e0[i] / e0[i - 1] - 1
                                free = max(0, 4 - hc[i])
                                ps = picks[days[i]][:free]
                                add = sum(0.25 * ((lg_intraday(p, tp, sl, tf) if tp else p["c"] / p["o"] - 1) - cost) for p in ps)
                                cnt += len(ps)
                                ne.append(ne[-1] * (1 + rb + add))
                            res.append((eq_stats(ne, days), eq_stats(ne, days, hi="2021-12-31")[0], eq_stats(ne, days, lo="2022-01-01")[0]))
                            n_tr.append(cnt)
                        lab = name if sl is None else name + ("（利確が先・甘め）" if tf else "（損切りが先・厳しめ）")
                        P(f"| +{g:.0%} | {lab} | {cost:.1%} | {st.mean(n_tr) / (len(days) / 252):.0f} | {st.median(r[0][0] for r in res):.1%} | "
                          f"{st.median(r[0][1] for r in res):.1%} | {st.median(r[1] for r in res):.1%} | {st.median(r[2] for r in res):.1%} |")
    txt = "\n".join(out) + "\n"
    print(txt)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)


def cmd_large_fetch_m5(a):
    mem = bl.load_members(bl.DEFAULT_CACHE)
    syms = sorted(set(watch87()) | {t for t, sp in mem.items() if any(e >= "9999" for s, e in sp)})
    syms = [s.replace(".", "-") for s in syms]
    print(f"5分足を取る銘柄 {len(syms)}（87銘柄＋今のS&P500）", flush=True)
    t0, cnt = time.time(), {}
    with ThreadPoolExecutor(a.workers) as ex:
        for i, r in enumerate(ex.map(fetch_m5_one, syms), 1):
            cnt[r] = cnt.get(r, 0) + 1
            if i % 100 == 0:
                print(f"{i}/{len(syms)} {cnt} {time.time() - t0:.0f}秒", flush=True)
    print("終わり", cnt, m5_dir())


def cmd_large_m5(a):
    d5 = os.path.join(M5, a.m5day) if a.m5day else sorted(os.path.join(M5, x) for x in os.listdir(M5))[-1]
    mem = bl.load_members(bl.DEFAULT_CACHE)
    w87 = set(watch87())
    sp_now = {t for t, sp in mem.items() if any(e >= "9999" for s, e in sp)}
    out = []
    P = out.append
    for univ, syms in (("87銘柄", sorted(w87)), ("S&P500（今の構成銘柄）", sorted(sp_now))):
        data = {}
        for s in syms:
            fp = os.path.join(d5, s.replace(".", "-") + ".json.gz")
            if os.path.exists(fp):
                data[s] = load_m5_days(fp)
        # 前日の終値は5分足の前日の取引時間の最後の足の終値（分割の調整がそろう）
        rows = []
        for s, dd in data.items():
            ks = sorted(dd)
            for k0, k1 in zip(ks, ks[1:]):
                if k1 < a.since:
                    continue
                prev = [b for b in dd[k0] if 570 <= b[0] < 960]
                bars = dd[k1]
                reg = [b for b in bars if 570 <= b[0] < 960]
                at900 = [b for b in bars if 240 <= b[0] <= 535]
                at925 = [b for b in bars if 240 <= b[0] <= 565]
                if len(prev) < 60 or len(reg) < 60 or not at900 or not at925:
                    continue
                pc = prev[-1][4]
                rows.append({"d": k1, "s": s, "pre": at900[-1][4] / pc - 1, "p925": at925[-1][4], "reg": reg, "gap": reg[0][1] / pc - 1})
        ds = sorted({r["d"] for r in rows})
        P(f"\n# 案1（5分足）: {univ}、{ds[0]}〜{ds[-1]}、{len(ds)}取引日\n")
        P("寄り付き前の値上がり率 = 米東部9:00までの最後の値段 ÷ 前日の引け − 1。利確・損切りは届いた5分足でちょうど約定（足の始値が越えていれば始値）、"
          "同じ足で両方に届いたら損切りが先、どちらにも届かなければ引けで売る。窓の日は全部買う（1回ごと）。\n")
        P("| 寄り付き前の値上がり | 買う値段 | 利確 | 損切り | 件数 | 1回平均 費用0% | 勝率 | 費用0.1% | 費用0.2% |")
        P("|---|---|---|---|---|---|---|---|---|")
        for g in LG_GAPS:
            sel = [r for r in rows if r["pre"] >= g]
            if not sel:
                continue
            for buy in ("pre", "open"):
                xs = [r["reg"][-1][4] / (r["p925"] if buy == "pre" else r["reg"][0][1]) - 1 for r in sel]
                bl_ = "9:25（寄り付き前）" if buy == "pre" else "寄り付き"
                P(f"| +{g:.0%} | {bl_} | なし（引け） | なし | {len(xs)} | {st.mean(xs):+.2%} | {sum(1 for x in xs if x > 0) / len(xs):.0%} | {st.mean(xs) - 0.001:+.2%} | {st.mean(xs) - 0.002:+.2%} |")
                for tp in LG_TP:
                    for sl in LG_SL:
                        xs = [exit_scan(r["p925"] if buy == "pre" else r["reg"][0][1], r["reg"], tp, sl)[0] for r in sel]
                        P(f"| +{g:.0%} | {bl_} | +{tp:.0%} | {'なし' if sl is None else f'−{sl:.0%}'} | {len(xs)} | {st.mean(xs):+.2%} | "
                          f"{sum(1 for x in xs if x > 0) / len(xs):.0%} | {st.mean(xs) - 0.001:+.2%} | {st.mean(xs) - 0.002:+.2%} |")
    txt = "\n".join(out) + "\n"
    print(txt)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(txt)


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("universe").set_defaults(fn=cmd_universe)
    p = sp.add_parser("fetch-daily")
    p.add_argument("--workers", type=int, default=6)
    p.add_argument("--limit", type=int, default=0)
    p.set_defaults(fn=cmd_fetch_daily)
    p = sp.add_parser("daily-test")
    p.add_argument("--since", default="2015-01-01")
    p.add_argument("--out")
    p.set_defaults(fn=cmd_daily_test)
    p = sp.add_parser("fetch-m5")
    p.add_argument("--since", default=(dt.date.today() - dt.timedelta(days=84)).isoformat())
    p.add_argument("--workers", type=int, default=6)
    p.set_defaults(fn=cmd_fetch_m5)
    p = sp.add_parser("m5-test")
    p.add_argument("--since", default=(dt.date.today() - dt.timedelta(days=84)).isoformat())
    p.add_argument("--m5day")
    p.add_argument("--top", type=int, default=20)
    p.add_argument("--out")
    p.set_defaults(fn=cmd_m5_test)
    p = sp.add_parser("m5-small")
    p.add_argument("--since", default=(dt.date.today() - dt.timedelta(days=84)).isoformat())
    p.add_argument("--m5day")
    p.add_argument("--out")
    p.set_defaults(fn=cmd_m5_small)
    p = sp.add_parser("daily-small")
    p.add_argument("--since", default="2015-01-01")
    p.add_argument("--out")
    p.set_defaults(fn=cmd_daily_small)
    p = sp.add_parser("large-daily")
    p.add_argument("--since", default="2015-01-01")
    p.add_argument("--out")
    p.set_defaults(fn=cmd_large_daily)
    p = sp.add_parser("large-overlay")
    p.add_argument("--out")
    p.set_defaults(fn=cmd_large_overlay)
    p = sp.add_parser("large-fetch-m5")
    p.add_argument("--workers", type=int, default=6)
    p.set_defaults(fn=cmd_large_fetch_m5)
    p = sp.add_parser("large-m5")
    p.add_argument("--since", default="2026-09-18")
    p.add_argument("--m5day")
    p.add_argument("--out")
    p.set_defaults(fn=cmd_large_m5)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
