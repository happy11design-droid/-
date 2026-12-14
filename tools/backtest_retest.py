#!/usr/bin/env python3
"""売り・買いの合図を、今の測り方（売ったら枠を空ける・乱数を3通り）で全部やり直すバックテスト

使い方:
  tools/backtest_retest.py run --stage {sell,combo,half,filter,rule,all} [--out FILE]

今の採用ルール（4つのルール、4銘柄・1銘柄25%、損切り15%、急落の底RSI(2)≦10、同じ業種2銘柄まで、押し目は前日の上部バンドに指値で売る、
順張りは反転の合図で半分売り・かぶせ線で全部売る〔2026-10-01 採用〕、押し目・急落の底は出来高2倍の大陰線で全部売る〔2026-10-02 採用〕）を土台に:
  sell  : 売りの合図（これまでの約30種類＋まだ試していない酒田五法・ボリンジャー・その他の指標・週足）を1つずつ足す。
          合図の翌日の寄り付きで全部売り、空いた枠で次の合図を買う。対象は順張り（ミネルヴィニ・新高値V2）／逆張り（押し目・急落の底）
  combo : sell で良かった合図を2つ組み合わせる（どちらかが出たら売る）
  half  : 半分売り（反転のローソク足＋出来高＋RSI70）とかぶせ線の役割分担
  filter: 買いの合図に条件を重ねる（9/30〜10/1に試した日足・週足の28条件＋まだ試していない条件）。条件を満たさない合図は買わない
  rule  : まだ試していない買いのルールを、空き枠を埋める候補として足す（今の4つのルールの候補が優先）
判定: 乱数20通りで全部をふるいにかけ、設計期間（2015〜2021年）・確認期間（2022年〜）の両方で今のルールを上回った形を、
別の乱数50通り×2組で確かめる。3組とも両方の期間で上回った形だけを「確か」とする。片道0.1%。
"""
import argparse
import bisect
import csv
import datetime as dt
import json
import itertools
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backtest_combo2 as cb
import backtest_lib as bl
import backtest_entry_filter_search as ef
import backtest_exit_combo as xc
import backtest_exit_signals as xs
import backtest_minervini2 as bm2
import backtest_rebuy as rb
import backtest_signal_search as ss
import backtest_swing as bs
from backtest_lib import COSTS, DEFAULT_CACHE, gen_trades, pct, sma
from backtest_market_signal import ema

COST = COSTS[2]
SLOTS = 4
STOP = float(os.environ.get("BT_STOP", "0.15"))   # 損切りの幅。BT_STOP で変えると、全部のルールの売買をその幅で作り直す（2026-10-17、15%より広い幅の確かめ）
SCREEN, CONF1, CONF2 = (1000, 20), (5000, 50), (7300, 50)
OUTDIR = "新分析ツール/バックテスト結果/"


# ---------- まだ試していない売りの合図 ----------
def _up(s, j):
    return xs.after_up(s, j)


def tweezer_top(s, j):         # 毛抜き天井
    h, o, c = s["h"], s["o"], s["c"]
    return _up(s, j - 1) and abs(h[j] - h[j - 1]) <= 0.002 * h[j] and c[j - 1] > o[j - 1] and c[j] < o[j]


def bear_harami(s, j):         # 陰のはらみ線
    o, c, a = s["o"], s["c"], s["atr14"][j - 1]
    return (a is not None and _up(s, j - 1) and c[j - 1] - o[j - 1] >= a and c[j] < o[j]
            and o[j] < c[j - 1] and c[j] > o[j - 1])


def doji_top(s, j):            # 天井の十字線（翌日の下げで確定）
    o, h, l, c = s["o"], s["h"], s["l"], s["c"]
    k = j - 1
    return _up(s, k) and h[k] > l[k] and abs(c[k] - o[k]) <= 0.1 * (h[k] - l[k]) and c[j] < min(o[k], c[k])


def bear_marubozu(s, j):       # 陰の大引け坊主（上昇の後の大きな陰線、ひげが短い）
    o, h, l, c, a = s["o"], s["h"], s["l"], s["c"], s["atr14"][j - 1]
    return (a is not None and _up(s, j - 1) and o[j] - c[j] >= 1.2 * a and h[j] > l[j]
            and (o[j] - c[j]) >= 0.85 * (h[j] - l[j]))


def advance_block(s, j):       # 行き詰まり線（三兵の先詰まり）
    o, c, h = s["o"], s["c"], s["h"]
    if not _up(s, j - 3) or not all(c[k] > o[k] for k in (j - 2, j - 1, j)):
        return False
    b = [c[k] - o[k] for k in (j - 2, j - 1, j)]
    up = [h[k] - c[k] for k in (j - 2, j - 1, j)]
    return c[j - 2] < c[j - 1] < c[j] and b[0] > b[1] > b[2] and up[2] > b[2]


def two_crows(s, j):           # 上放れ二羽烏
    o, c = s["o"], s["c"]
    return (_up(s, j - 2) and c[j - 2] > o[j - 2] and c[j - 1] < o[j - 1] and min(o[j - 1], c[j - 1]) > c[j - 2]
            and c[j] < o[j] and o[j] > o[j - 1] and c[j] < c[j - 1] and c[j] > c[j - 2])


def gap_down(s, j):            # 窓を開けて下げる（2%以上、出来高1.5倍）
    v50 = s["vol50"][j - 1]
    return s["h"][j] < s["l"][j - 1] * 0.98 and bool(v50) and s["v"][j] >= 1.5 * v50


def pb_exit08(s, j):           # ボリンジャー: 上のバンドの外（%b≧1）の後、10日以内に%bが0.8を下に抜ける
    pb = s["pctb"]
    if pb[j] is None or pb[j - 1] is None or not (pb[j] < 0.8 <= pb[j - 1]):
        return False
    return any(x is not None and x >= 1 for x in pb[max(0, j - 10):j])


def pb_div(s, j):              # ボリンジャー: %bの弱気ダイバージェンス（終値は20日の高値、%bは前の高値の時より低い・0.8未満）
    c, pb = s["c"], s["pctb"]
    if j < 25 or pb[j] is None or c[j] < max(c[j - 20:j + 1]):
        return False
    k = max(range(j - 20, j - 3), key=lambda x: c[x])
    return pb[k] is not None and pb[k] >= 1 and pb[j] < 0.8


def bw_peak(s, j):             # ボリンジャー: バンド幅が直前の最大から縮み始め、終値が20日線割れ（トレンドの終わり）
    up, dn, mid = s["bb_up"], s["bb_dn"], s["bb_mid"]
    if j < 25 or None in (up[j], dn[j], mid[j], up[j - 1], dn[j - 1]):
        return False
    bw = lambda k: (up[k] - dn[k]) / mid[k] if None not in (up[k], dn[k], mid[k]) else 0
    return bw(j) < bw(j - 1) and bw(j - 1) >= max(bw(k) for k in range(j - 20, j)) * 0.95 and s["c"][j] < mid[j]


def chandelier(s, j):          # シャンデリア・エグジット（直近22日の高値−ATR×3を引けで割る）
    a = s["atr14"][j]
    return a is not None and s["c"][j] < max(s["h"][j - 21:j + 1]) - 3 * a


def willr_down(s, j):          # ウィリアムズ%R が −20 を下に抜ける
    h, l, c = s["h"], s["l"], s["c"]
    def wr(k):
        hh, ll = max(h[k - 13:k + 1]), min(l[k - 13:k + 1])
        return -50 if hh == ll else -100 * (hh - c[k]) / (hh - ll)
    return j >= 15 and wr(j) < -20 <= wr(j - 1)


def cci_down(s, j):            # CCI(20) が +100 を下に抜ける
    return s["cci"][j] is not None and s["cci"][j - 1] is not None and s["cci"][j] < 100 <= s["cci"][j - 1]


def mfi_div(s, j):             # MFI(14)の弱気ダイバージェンス（終値は20日の高値、MFIは前の高値の時より10以上低い）
    c, m = s["c"], s["mfi14"]
    if j < 25 or m[j] is None or c[j] < max(c[j - 20:j + 1]):
        return False
    k = max(range(j - 20, j - 3), key=lambda x: c[x])
    return m[k] is not None and m[k] >= 70 and m[j] <= m[k] - 10


def obv_div(s, j):             # OBVの弱気ダイバージェンス（終値は20日の高値、OBVは20日の高値に届かない）
    c, ob = s["c"], s["obv"]
    return j >= 25 and c[j] >= max(c[j - 20:j + 1]) and ob[j] < max(ob[j - 20:j])


def chikou_down(s, j):         # 一目: 遅行スパンが価格を下に抜ける（終値が26日前を下回る）
    c = s["c"]
    return j >= 27 and c[j] < c[j - 26] and c[j - 1] >= c[j - 27]


def adx_turn(s, j):            # ADXが40以上から下向きに（トレンドの勢いの頂点）
    a = s["adx"]
    return a[j] is not None and a[j - 1] is not None and a[j - 1] >= 40 and a[j] < a[j - 1] and (a[j - 2] or 0) <= a[j - 1]


def ha_bear(s, j):             # 平均足が陽線から陰線に変わる
    return s["ha_bull"][j - 1] and not s["ha_bull"][j]


def below10(s, j):             # 10日線割れ
    m = s["ma10x"]
    return m[j] is not None and m[j - 1] is not None and s["c"][j] < m[j] and s["c"][j - 1] >= m[j - 1]


def lower_lows3(s, j):         # 3日続けて安値を切り下げる
    l = s["l"]
    return l[j] < l[j - 1] < l[j - 2] < l[j - 3]


def weekly(name):
    return lambda s, j: s["wsig"][name][j]


NEW_SELLS = [("毛抜き天井", tweezer_top), ("陰のはらみ線", bear_harami), ("天井の十字線（翌日の下げで確定）", doji_top),
             ("陰の大引け坊主", bear_marubozu), ("行き詰まり線（三兵の先詰まり）", advance_block), ("上放れ二羽烏", two_crows),
             ("窓を開けて下げる（2%・出来高1.5倍）", gap_down),
             ("ボリンジャー: 上のバンドの外の後、%bが0.8割れ", pb_exit08), ("ボリンジャー: %bの弱気ダイバージェンス（Mトップ）", pb_div),
             ("ボリンジャー: バンド幅の頂点から縮み20日線割れ", bw_peak),
             ("シャンデリア・エグジット（22日高値−ATR×3）", chandelier), ("ウィリアムズ%Rが−20割れ", willr_down), ("CCIが+100割れ", cci_down),
             ("MFIの弱気ダイバージェンス", mfi_div), ("OBVの弱気ダイバージェンス", obv_div), ("一目: 遅行スパンが価格を下に抜ける", chikou_down),
             ("ADXが40以上から下向き", adx_turn), ("平均足が陰線に変わる", ha_bear), ("10日線割れ", below10), ("3日続けて安値を切り下げる", lower_lows3)]
WEEKLY = [("週足: かぶせ線", xs.dark_cloud), ("週足: 弱気の包み足", xs.bear_engulf), ("週足: 流れ星", xs.shooting_star),
          ("週足: 宵の明星", xs.evening_star), ("週足: 三羽烏", xs.three_crows), ("週足: 終値が10週線割れ", None),
          ("週足: MACDのデッドクロス", "macd")]
OLD_SELLS = [x for x in ss.SELLS if x[0] != "かぶせ線"]


# ---------- まだ試していない買いの条件 ----------
NEW_FILTERS = [
    ("一目: 三役好転（転換線＞基準線・終値が雲の上・遅行スパンが上）",
     lambda s, i: s["ten"][i] is not None and s["kij"][i] is not None and s["ten"][i] > s["kij"][i]
     and s["cloud_hi"][i] is not None and s["c"][i] > s["cloud_hi"][i] and s["c"][i] > s["c"][i - 26]),
    ("OBVが20日前より上", lambda s, i: s["obv"][i] > s["obv"][i - 20]),
    ("平均足が陽線", lambda s, i: s["ha_bull"][i]),
    ("CCI(20)＞100", lambda s, i: s["cci"][i] is not None and s["cci"][i] > 100),
    ("CCI(20)＜−100", lambda s, i: s["cci"][i] is not None and s["cci"][i] < -100),
    ("MFI(14)≦20", lambda s, i: s["mfi14"][i] is not None and s["mfi14"][i] <= 20),
    ("ADX≧40", lambda s, i: s["adx"][i] is not None and s["adx"][i] >= 40),
    ("ボリンジャー: バンド幅が6か月で一番狭い近く（下位20%）", lambda s, i: s["bw_rank"][i] is not None and s["bw_rank"][i] <= 0.2),
    ("ボリンジャー: %b≦0（下のバンドの外）", lambda s, i: s["pctb"][i] is not None and s["pctb"][i] <= 0),
    ("酒田: 下げ三法・切り込み線・たくり線・包み足・明けの明星のどれか（3日以内）",
     lambda s, i: any(ef.ss_safe(f, s, j) for f in (ss.bull_engulf, ss.hammer, ss.morning_star, ss.piercing) for j in range(i - 2, i + 1))),
    ("酒田: 窓を開けて上げる（1%以上）", lambda s, i: s["l"][i] > s["h"][i - 1] * 1.01),
]


# ---------- まだ試していない買いのルール（空き枠を埋める） ----------
def E_sanyaku(i, s):           # 一目の三役好転が今日そろった
    t, k, ch, c = s["ten"], s["kij"], s["cloud_hi"], s["c"]
    def ok(x):
        return None not in (t[x], k[x], ch[x]) and t[x] > k[x] and c[x] > ch[x] and c[x] > c[x - 26]
    return -s["rs"][i] if i > 30 and ok(i) and not ok(i - 1) else None


def E_gc50_200(i, s):          # 50日線と200日線のゴールデンクロス
    a, b = s["ma50"], s["ma200"]
    return -s["rs"][i] if None not in (a[i], b[i], a[i - 1], b[i - 1]) and a[i] > b[i] and a[i - 1] <= b[i - 1] else None


def E_three_white_up(i, s):    # 50日線の上で赤三兵
    return -s["rs"][i] if s["ma50"][i] is not None and s["c"][i] > s["ma50"][i] and ef.ss_safe(ss.three_white, s, i) else None


def E_bb_candle(i, s):         # 下のバンドの近く（%b≦0.1、直近3日）で強気の包み足・たくり線・明けの明星・切り込み線（酒田×ボリンジャー）
    pb = s["pctb"]
    if not any(x is not None and x <= 0.1 for x in pb[i - 2:i + 1]):
        return None
    return pb[i] if any(ef.ss_safe(f, s, i) for f in (ss.bull_engulf, ss.hammer, ss.morning_star, ss.piercing)) else None


def E_macd_zero(i, s):         # 200日線の上で、MACDが0を上に抜ける
    m, b = s["macd"], s["ma200"]
    return -s["rs"][i] if b[i] is not None and s["c"][i] > b[i] and m[i] > 0 >= m[i - 1] else None


def E_donchian55(i, s):        # タートルの55日ブレイク
    c = s["c"]
    return -s["rs"][i] if i > 56 and c[i] > max(s["h"][i - 55:i]) else None


def E_squeeze(i, s):           # ボリンジャー メソッドI（スクイーズの上抜け）
    r = bs.O_squeeze(i, s)
    return r["rank"] if r else None


def E_holy(i, s):              # ラシュキの聖杯を、翌日の寄り付きで買う形に近似（ADX≧30・上昇中・20日EMAまで押す）
    a, a1, e = s["adx14"][i], s["adx14"][i - 1], s["ema20"][i]
    return -a if None not in (a, a1, e) and a >= 30 and a > a1 and s["l"][i] <= e < s["c"][i] else None


def E_ha_turn(i, s):           # 50日線の上で平均足が陰線から陽線に変わる
    return -s["rs"][i] if s["ma50"][i] is not None and s["c"][i] > s["ma50"][i] and s["ha_bull"][i] and not s["ha_bull"][i - 1] else None


def E_nr7(i, s):               # NR7（直近7日で一番小さい値幅）の翌日、上に抜けたら（寄り付きで買う形に近似: 当日の終値が前日の高値を上抜け）
    h, l = s["h"], s["l"]
    rng = [h[k] - l[k] for k in range(i - 7, i)]
    return -s["rs"][i] if i > 8 and rng[-1] == min(rng) and s["c"][i] > h[i - 1] else None


BELOW50 = lambda j, s, k, px: s["ma50"][j] is not None and s["c"][j] < s["ma50"][j]
UPPER = lambda j, s, k, px: s["pctb"][j] is not None and s["pctb"][j] >= 1.0
RULES = [("一目の三役好転（50日線割れで手じまい）", E_sanyaku, BELOW50, 500), ("50日線と200日線のゴールデンクロス（50日線割れ）", E_gc50_200, BELOW50, 500),
         ("50日線の上で赤三兵（50日線割れ）", E_three_white_up, BELOW50, 500),
         ("下のバンドの近くで強気のローソク足（酒田×ボリンジャー、上のバンドで手じまい）", E_bb_candle, UPPER, 60),
         ("200日線の上でMACDが0を上抜け（50日線割れ）", E_macd_zero, BELOW50, 500), ("タートルの55日ブレイク（50日線割れ）", E_donchian55, BELOW50, 500),
         ("ボリンジャー メソッドI＝スクイーズの上抜け（50日線割れ）", E_squeeze, BELOW50, 500),
         ("ラシュキの聖杯に近い押し目（上のバンドで手じまい）", E_holy, UPPER, 60), ("50日線の上で平均足が陽線に変わる（50日線割れ）", E_ha_turn, BELOW50, 500),
         ("NR7の上抜け（50日線割れ）", E_nr7, BELOW50, 500)]


def prep_more(s):
    o, h, l, c, v, n = s["o"], s["h"], s["l"], s["c"], s["v"], len(s["c"])
    xs.prep(s)
    rb.prep2(s)
    s["adx"] = ef.adx_of(s)
    def mid(p, i):
        return (max(h[i - p + 1:i + 1]) + min(l[i - p + 1:i + 1])) / 2 if i >= p - 1 else None
    ten, kij = s["ten"], s["kij"]
    sa = [None if ten[i] is None or kij[i] is None else (ten[i] + kij[i]) / 2 for i in range(n)]
    sb = [mid(52, i) for i in range(n)]
    s["cloud_hi"] = [None] * 26 + [None if sa[i] is None or sb[i] is None else max(sa[i], sb[i]) for i in range(n - 26)]
    ef.prep_weekly(s)
    # OBV・CCI・MFI・平均足・バンド幅の順位
    ob = [0.0] * n
    for i in range(1, n):
        ob[i] = ob[i - 1] + (v[i] if c[i] > c[i - 1] else -v[i] if c[i] < c[i - 1] else 0)
    s["obv"] = ob
    tp = [(h[i] + l[i] + c[i]) / 3 for i in range(n)]
    cci = [None] * n
    for i in range(19, n):
        w = tp[i - 19:i + 1]
        m = sum(w) / 20
        md = sum(abs(x - m) for x in w) / 20
        cci[i] = 0.0 if md == 0 else (tp[i] - m) / (0.015 * md)
    s["cci"] = cci
    mfi = [None] * n
    for i in range(15, n):
        pos_ = sum(tp[k] * v[k] for k in range(i - 13, i + 1) if tp[k] > tp[k - 1])
        neg_ = sum(tp[k] * v[k] for k in range(i - 13, i + 1) if tp[k] < tp[k - 1])
        mfi[i] = 100.0 if neg_ == 0 else 100 - 100 / (1 + pos_ / neg_)
    s["mfi14"] = mfi
    hc, ho = [0.0] * n, [0.0] * n
    hc[0], ho[0] = (o[0] + h[0] + l[0] + c[0]) / 4, (o[0] + c[0]) / 2
    for i in range(1, n):
        hc[i] = (o[i] + h[i] + l[i] + c[i]) / 4
        ho[i] = (ho[i - 1] + hc[i - 1]) / 2
    s["ha_bull"] = [hc[i] > ho[i] for i in range(n)]
    up, dn, md_ = s["bb_up"], s["bb_dn"], s["bb_mid"]
    bw = [None if None in (up[i], dn[i], md_[i]) else (up[i] - dn[i]) / md_[i] for i in range(n)]
    s["bw_rank"] = [None] * n
    for i in range(130, n):
        win = [x for x in bw[i - 125:i + 1] if x is not None]
        if bw[i] is not None and win:
            s["bw_rank"][i] = sum(1 for x in win if x < bw[i]) / len(win)
    if "adx14" not in s or "ema20" not in s:
        s["adx14"] = s["adx"]
        s["ema20"] = ema(c, 20)
    # 週足の合図（週の最後の取引日に判定）
    ends = [k for k in range(n) if k + 1 == n or dt.date.fromisoformat(s["date"][k + 1]).isocalendar()[1] != dt.date.fromisoformat(s["date"][k]).isocalendar()[1]]
    starts = [0] + [e + 1 for e in ends[:-1]]
    ws = {"o": [o[a] for a in starts], "h": [max(h[a:b + 1]) for a, b in zip(starts, ends)], "l": [min(l[a:b + 1]) for a, b in zip(starts, ends)],
          "c": [c[b] for b in ends], "v": [sum(v[a:b + 1]) for a, b in zip(starts, ends)], "date": [s["date"][b] for b in ends]}
    xs.prep(ws)
    wm10 = sma(ws["c"], 10)
    s["wsig"] = {}
    for nm, f in WEEKLY:
        arr = [False] * n
        for w_, e in enumerate(ends):
            if w_ < 30:
                continue
            if f is None:
                val = wm10[w_] is not None and wm10[w_ - 1] is not None and ws["c"][w_] < wm10[w_] and ws["c"][w_ - 1] >= wm10[w_ - 1]
            elif f == "macd":
                val = xs.cross_below(ws["macd"], ws["macd_sig"], w_)
            else:
                val = ef.ss_safe(f, ws, w_)
            arr[e] = bool(val)
        s["wsig"][nm] = arr


def resv_trades(data, members, ctx, end, idx, b3_exit, rec, b_max=2):
    """毎朝のツールの予約（パターンB）が約定した売買（2026-10-25 ユーザーの指示「予約の約定を入れたバックテスト」）。条件と注文の値段は theme_scan.py と同じ:
      押し目: 引けで %b が0.05以上0.2未満・21日II%>0 → 翌日に、その日のバンドで %b=0.05 になる価格の指値。安値が届けば min(始値, 指値) で買う。手じまいは押し目と同じ（b3_exit）
      ミネルヴィニ: ベースの高値（ピボット）の−5%以内で引け（ベース15日以上・調整幅35%以内・トレンドテンプレート）→ 翌日にピボットの逆指値（上限+3%）。
        寄り付きが+3%を超えたら買わない。高値が届けば max(始値, ピボット)。本の「上抜けの日の出来高2倍」は見ない（毎朝のツールと同じ）
      新高値V2: RS上位10（監視銘柄）・RS≧90・トレンドテンプレート・上げ下げの出来高比≧1.3 で、直前20日の最高値（終値）と直前2年の最高値（高値）の高い方の−3%以内で引け
        → 翌日にその値の逆指値。高値が届けば max(始値, その値)
      順張りの手じまいは、終値が50日線を割った翌日の寄り付き（損切り15%・半分売り・かぶせ線は opt の計算がほかの売買と同じく当てる）。
    毎朝のツールと同じく、各ルールで合図の日ごとにRSの高い順で b_max 件まで（2026-10-25〜 B_MAX=2）。x="resv" を付ける"""
    import theme_scan as ts_
    okr, ok10 = ctx["ok_rot"], ctx["ok10"]
    tt = cb.bt.trend_template
    cand = {}
    for sym, s_ in data.items():
        o, h, l, c = s_["o"], s_["h"], s_["l"], s_["c"]
        n = len(c)
        sp = members.get(sym, [])
        for i in range(200, n - 1):
            d = s_["date"][i]
            if d < cb.START or d > end:
                continue
            j = i + 1
            rk = s_["rs"][i] or 0
            pb, ii = s_["pctb"][i], s_["ii21"][i]
            if pb is not None and ii is not None and ii > 0 and 0.05 <= pb < 0.2 and okr(s_, i, sp):
                lvl = s_["bb_dn"][i] + 0.05 * (s_["bb_up"][i] - s_["bb_dn"][i])
                if l[j] <= lvl:
                    px = min(o[j], lvl)
                    x = b3_exit({"sym": sym, "in": s_["date"][j], "px": px})
                    if x:
                        cand.setdefault((d, "B"), []).append((rk, rec(sym, j, x[0], px, x[1], "B")))
            kh = s_["piv_i"][i]
            if kh is not None and i - kh >= 15 and okr(s_, i, sp) and tt(s_, i):
                piv = h[kh]
                depth = (piv - min(l[kh:i + 1])) / piv
                if depth <= 0.35 and piv * 0.95 <= c[i] <= piv and o[j] <= piv * 1.03 and h[j] >= piv:
                    x = trend_exit(s_, j)
                    if x:
                        cand.setdefault((d, "M"), []).append((rk, rec(sym, j, x[0], max(o[j], piv), x[1], "M")))
            if ok10(s_, i, sp):
                h20, h2y, uv = s_["hi20c"][i], ts_.hi2y(s_, i), s_["udvr"][i]
                if h20 and h2y and uv and uv >= 1.3 and rk >= 90 and tt(s_, i):
                    trig = max(h20, h2y)
                    if trig * 0.97 <= c[i] < trig and h[j] >= trig:
                        x = trend_exit(s_, j)
                        if x:
                            cand.setdefault((d, "V"), []).append((rk, rec(sym, j, x[0], max(o[j], trig), x[1], "V")))
    out = []
    for k, v in cand.items():
        for rk, t in sorted(v, key=lambda z: -z[0])[:b_max]:
            out.append({**t, "x": "resv"})
    print("予約の約定: " + "、".join(f"{r_} {sum(1 for t in out if t['rule'] == r_)}" for r_ in "BMV"), file=sys.stderr)
    return out


def trend_exit(s_, j, max_hold=500):
    """順張りの手じまい: 買った日の引けから、終値が50日線を割った翌日の寄り付き（gen_trades の below50 と同じ）。データの最終日は直した数え方なら最終日の終値"""
    c, n = s_["c"], len(s_["c"])
    if j >= n - 1:
        return None
    for k in range(j, n):
        if k + 1 >= n:
            return (k, c[k]) if bl.KEEP_OPEN else None
        if (s_["ma50"][k] is not None and c[k] < s_["ma50"][k]) or k - j >= max_hold:
            return k + 1, s_["o"][k + 1]
    return None


def E_pet(i, s):
    """ペトラリア氏の買い方（P。backtest_style.py の PE と同じ、Claudeが数値にしたもの）: 20日線と50日線が上向き（5日前より上）、終値が50日線と20日線より上、
    直前15日以内の20日の最高値から4%以上押した後、終値が直前3日の高値を上抜け"""
    c, h, m20, m50 = s["c"], s["h"], s["bb_mid"], s["ma50"]
    if i < 30 or m50[i] is None or m20[i] is None or m20[i - 5] is None or m50[i - 5] is None:
        return None
    if not (m20[i] > m20[i - 5] and m50[i] > m50[i - 5]) or c[i] <= m50[i] or c[i] <= m20[i]:
        return None
    k = max(range(i - 15, i - 2), key=lambda j: h[j])
    if h[k] < max(h[i - 20:i]) or min(s["l"][k:i]) > h[k] * 0.96 or c[i] <= max(h[i - 3:i]):
        return None
    return -(s["rs"][i] or 0)


def E_tline(i, s):
    """ペトラリア氏の「下降トレンドラインの上抜け」（Q。2026-10-25、Claudeが数値にしたもの）: 20日線と50日線が上向き・終値が50日線より上の上昇トレンドで、
    直前25〜4取引日の一番高い高値（それまで20日の最高値＝押し目の始まり）から4%以上押した後、その高値と、その後のもっと低い山（前後2日より高い高値）を結んだ線を、
    終値が初めて上に抜けた日（それまでの終値はすべて線の下）。マニュアルに数値はない"""
    c, h, l, m20, m50 = s["c"], s["h"], s["l"], s["bb_mid"], s["ma50"]
    if i < 60 or m50[i] is None or m20[i] is None or m20[i - 5] is None or m50[i - 5] is None:
        return None
    if not (m20[i] > m20[i - 5] and m50[i] > m50[i - 5] and c[i] > m50[i]):
        return None
    k1 = max(range(i - 25, i - 3), key=lambda j: h[j])
    if h[k1] < max(h[k1 - 20:k1]) or min(l[k1:i]) > h[k1] * 0.96:
        return None
    for k2 in range(i - 2, k1 + 2, -1):
        if not (h[k2] < h[k1] and h[k2] >= max(h[k2 - 2:k2]) and h[k2] >= max(h[k2 + 1:k2 + 3])):
            continue
        sl_ = (h[k2] - h[k1]) / (k2 - k1)
        if all(c[j] <= h[k1] + sl_ * (j - k1) for j in range(k1 + 1, i)) and c[i] > h[k1] + sl_ * (i - k1):
            return -(s["rs"][i] or 0)
        break
    return None


def macro_sets(days, cache):
    """金利・インフレの局面の日の集合（2026-10-25 ユーザーの指示。ムームー証券のAIが挙げた下げの原因「インフレの再加速と長期金利の上昇」）。
      M_rate: 10年金利（^TNX）の終値が50日線より上で、50日線が20取引日前より上（金利の上昇局面）
      M_cpi : 消費者物価（CPIAUCSL、季節調整済み）の前年比が、3か月前の月の前年比より高い（インフレの再加速）
      M_stag: M_cpi かつ、雇用者数（PAYEMS）の増加の3か月平均が10万人未満（物価が上がるのに雇用が弱い＝スタグフレーション寄り）
    物価・雇用は FRED（米セントルイス連銀の公開データ、無料）。発表前の数字を使わないよう、その月の物価は翌月20日から、雇用は翌月10日から使う
    （物価の発表は例年10〜15日、雇用は第1金曜日。2025年秋の政府閉鎖のような遅れは考えていない。数字は後の改定を含む今の値）"""
    import bisect
    import csv
    import subprocess
    import time
    lc = os.path.expanduser("~/.cache/stock_backtest/long")
    os.makedirs(lc, exist_ok=True)
    def fred(sid):
        p_ = os.path.join(lc, f"fred_{sid}.csv")
        if not os.path.exists(p_) or time.time() - os.path.getmtime(p_) > 86400:
            txt = subprocess.run(["curl", "-sS", "--max-time", "60", f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}"], capture_output=True, text=True).stdout
            if txt[:4] in ("obse", "DATE"):
                open(p_, "w").write(txt)
        return [(r[0][:7], float(r[1])) for r in list(csv.reader(open(p_)))[1:] if r[1] not in ("", ".")]
    def avail(ym, day):
        y, m = int(ym[:4]), int(ym[5:7]) + 1
        if m == 13:
            y, m = y + 1, 1
        return f"{y:04d}-{m:02d}-{day:02d}"
    cpi, pay = fred("CPIAUCSL"), fred("PAYEMS")
    cm, pm = dict(cpi), dict(pay)
    cpi_ym = [ym for ym, _ in cpi]
    def yoy(k):
        return cm[cpi_ym[k]] / cm[cpi_ym[k - 12]] - 1 if k >= 12 else None
    c_av = [avail(ym, 20) for ym in cpi_ym]
    pay_ym = [ym for ym, _ in pay]
    p_av = [avail(ym, 10) for ym in pay_ym]
    g = bl.load_prices(cache, "^TNX")
    tm = dict(zip(g["date"], g["c"]))
    tn, last = [], None
    for d in days:
        last = tm.get(d, last)
        tn.append(last)
    out = {"M_rate": set(), "M_cpi": set(), "M_stag": set(), "M_rate100": set(), "M_rate20d": set(), "M_cpi35": set(), "M_pay100": set()}
    info = {}
    for i, d in enumerate(days):
        if i >= 70 and all(x is not None for x in tn[i - 69:i + 1]):
            m50, m50p = sum(tn[i - 49:i + 1]) / 50, sum(tn[i - 69:i - 19]) / 50
            if tn[i] > m50 > m50p:
                out["M_rate"].add(d)
            if tn[i] > tn[i - 20]:   # 数値違いの確かめ: 20取引日前より高い
                out["M_rate20d"].add(d)
        if i >= 120 and all(x is not None for x in tn[i - 119:i + 1]):
            m100, m100p = sum(tn[i - 99:i + 1]) / 100, sum(tn[i - 119:i - 19]) / 100
            if tn[i] > m100 > m100p:   # 数値違いの確かめ: 100日線
                out["M_rate100"].add(d)
        k = bisect.bisect_right(c_av, d) - 1
        if k >= 15 and yoy(k) is not None and yoy(k - 3) is not None and yoy(k) > yoy(k - 3):
            out["M_cpi"].add(d)
            if yoy(k) >= 0.035:   # 2026-11-03: 物価が3.5%以上で再加速（特殊な下げの条件）
                out["M_cpi35"].add(d)
            q = bisect.bisect_right(p_av, d) - 1
            if q >= 3 and (pm[pay_ym[q]] - pm[pay_ym[q - 3]]) / 3 < 100:
                out["M_stag"].add(d)
        q_ = bisect.bisect_right(p_av, d) - 1
        if q_ >= 3 and (pm[pay_ym[q_]] - pm[pay_ym[q_ - 3]]) / 3 < 100:   # 2026-11-03: 雇用の伸び（3か月平均）が10万人未満
            out["M_pay100"].add(d)
        if i == len(days) - 1:
            q = bisect.bisect_right(p_av, d) - 1
            info = {"cpi_month": cpi_ym[k], "cpi_yoy": yoy(k), "cpi_yoy_3m": yoy(k - 3), "pay_month": pay_ym[q], "pay_3m": (pm[pay_ym[q]] - pm[pay_ym[q - 3]]) / 3,
                    "tnx": tn[i]}
    print("金利・インフレの局面: " + "、".join(f"{k} {len(v) / len(days) * 100:.0f}%の日" for k, v in out.items()) + f"。最終日 {info}", file=sys.stderr)
    return out


def add_extra87(syms, ctx, cache):
    """--watch87 のとき、S&P500 の構成銘柄でない監視銘柄（と上場から260取引日に満たない銘柄）の株価も読む（2026-10-25 の点検で見つけた不備の修正。
    以前は backtest_lib.load_universe が S&P500 の構成銘柄しか読まず、「87銘柄」の計算は実際は80銘柄だった）。
    指標は backtest_combo2.setup と同じ手順で作る。RS は、その日の S&P500 の構成銘柄の中での百分位（毎朝の theme_scan.py と同じ。この銘柄は他の銘柄のRSに影響しない）。
    構成期間は全期間とする（--watch87 の銘柄選びは構成銘柄かどうかを問わない）。業種は theme_scan.load_industries（毎朝のツールと同じ）"""
    import bisect
    import theme_scan as ts_
    data, members, ind = ctx["data"], ctx["members"], ctx["ind"]
    by_day = {}
    for sym, s_ in data.items():
        for i, d in enumerate(s_["date"]):
            r = s_["rs_raw"][i]
            if r is not None and bl.is_member(members[sym], d):
                by_day.setdefault(d, []).append(r)
    for v in by_day.values():
        v.sort()
    inds = ts_.load_industries()
    added = []
    for sym in syms:
        d = bl.load_prices(cache, sym)
        if not d or len(d["c"]) < 60:
            print(f"監視銘柄 {sym}: 株価なし・短すぎるため入れない", file=sys.stderr)
            continue
        cb.c2.prep(d)
        cb.bmo.prep(d, cb.f2.SPX)
        cb.f2.prep(d)
        for n in (5, 50):
            d[f"ma{n}"] = d.get(f"ma{n}") or sma(d["c"], n)
        d["sym"] = sym
        for i, dd in enumerate(d["date"]):
            r = d["rs_raw"][i]
            if r is not None and dd in by_day and len(by_day[dd]) > 50:
                d["rs"][i] = 99 * bisect.bisect_left(by_day[dd], r) / (len(by_day[dd]) - 1)
        data[sym] = d
        members[sym] = [("0000-01-01", "9999-12-31")]
        ind[sym] = inds.get(sym)
        added.append(f"{sym}（{len(d['c'])}日）")
    print("S&P500 でない・新しい監視銘柄を加えた: " + "、".join(added), file=sys.stderr)


def era_stage(data, build, days, ind, cache):
    """2026-11-22 ユーザーの指示「全て検証して最善策を提案して」（検証案B・C）: 今のルール（元の株、2倍ETFなし）を、長い下げを含む期間
    （1999〜2012年、S&P500の過去の構成銘柄のうちYahooに株価が残る銘柄）と2015年〜で、止める形・静観・乗り換えと比べる。
    買う順番はRSの高い順（今のルール）、4銘柄・1銘柄＝資金÷4・同じ業種2銘柄まで、待っている現金は短期国債（^IRX）の利息を付ける。
    環境変数: BT_ERA_LO・BT_ERA_HI（期間）、BT_ERA_OUT（書き出すファイル）、BT_ERA_LABEL（見出し）"""
    import json as _json
    import backtest_crash_mode as cm
    from backtest_caps import THEME
    DC = {"Electrical Equipment & Parts", "Specialty Industrial Machinery", "Engineering & Construction", "Building Products & Equipment",
          "Utilities—Independent Power Producers", "REIT—Specialty"}
    AI = set(THEME) | DC
    lo, hi = os.environ.get("BT_ERA_LO", days[0]), os.environ.get("BT_ERA_HI", days[-1])
    label = os.environ.get("BT_ERA_LABEL", f"{lo}〜{hi}")
    dd_all = [d for d in days if lo <= d <= hi]
    pos = {}
    def ix(sym, d):
        if sym not in pos:
            pos[sym] = {x: k for k, x in enumerate(data[sym]["date"])}
        return pos[sym].get(d)
    trs = build()
    for t in trs:
        s = data[t["sym"]]
        i0 = ix(t["sym"], t["in"])
        t["rs"] = (s["rs"][i0 - 1] or 0) if i0 else 0
        t["ai"] = ind.get(t["sym"]) in AI
    by_in = {}
    for t in trs:
        by_in.setdefault(t["in"], []).append(t)
    FL = cm.market_flags(cache)
    IRX = cm.irx_daily()
    prev_of = {d: (days[k - 1] if k else None) for k, d in enumerate(days)}

    _mir = {}

    def mir_of(t):
        """買いの売買の真逆（同じ日に同じ値段で空売りし、同じ日に買い戻す）。損益は逆、往復のコストと貸株料（年1%）を引く"""
        if id(t) not in _mir:
            ks = sorted(t["path"])
            n_ = len(ks)
            _mir[id(t)] = {**t, "sym": t["sym"] + "（空売り）", "bypass": False,
                           "path": {d_: max(0.01, 2 - v_ - 2 * COST - 0.01 * (i_ + 1) / 252) for i_, (d_, v_) in enumerate((x, t["path"][x]) for x in ks)}}
        return _mir[id(t)]

    def index_shorts(flags, n=4, borrow=0.01, idx="^SOX"):
        """flags（合図の日の集合）が続く間、SOXの指数を空売りする売買（n枠分）。合図の翌日の寄り付きで入り、合図が消えた翌日の寄り付きで買い戻す。
        SOXXは2001年からなので指数で計算し、往復のコストと貸株料（年1%）を引く"""
        from backtest_lib import load_prices as _lp2
        sx_ = _lp2(cache, idx)
        D_, O_, C_ = sx_["date"], sx_["o"], sx_["c"]
        out_, i_ = {}, 0
        N_ = len(D_)
        while i_ < N_ - 2:
            if D_[i_] not in flags:
                i_ += 1
                continue
            e_ = i_ + 1
            j_ = e_
            while j_ < N_ - 1 and D_[j_] in flags:
                j_ += 1
            x_ = min(j_ + 1, N_ - 1)
            px_ = O_[e_] or C_[e_ - 1]
            path_ = {D_[t_]: max(0.01, (2 - C_[t_] / px_) * (1 - COST) - borrow * (t_ - e_ + 1) / 252) for t_ in range(e_, x_)}
            path_[D_[x_]] = max(0.01, (2 - (O_[x_] or C_[x_]) / px_) * (1 - COST) ** 2 - borrow * (x_ - e_) / 252)
            for q_ in range(n):
                out_.setdefault(D_[e_], []).append({"sym": f"{idx}空売り{q_ + 1}", "in": D_[e_], "out": D_[x_], "path": path_, "prio": -1,
                                                    "rule": "S", "rs": 0, "ai": True, "bypass": True})
            i_ = x_
        return out_

    def port(lo_, hi_, univ="all", block=None, sellall=None, cbk=None, switch=None, curve=None, stats=None, skip=None, extra=None, mirror=None, xform=None, capf=None, sizef=None, sellsel=None, hedge=None, sizet=None):
        """capf(合図の日)→その日の保有の上限、sizef(合図の日)→新しく買う量の倍率、sellsel(前の日)→寄り付きでテーマの業種の保有を売る（2026-12-04）
        univ: all＝全業種（後知恵なしの監視銘柄）、ai＝テーマの業種だけ。block(合図の日)→新しい買いを止める、sellall(前の日)→寄り付きで全部売る、
        cbk=(件数, 損の件数, 止める取引日)、switch(合図の日)→テーマの業種だけの形で、その日は全業種から買う（上がっている銘柄への乗り換え）"""
        dd = [d for d in days if lo_ <= d <= hi_]
        cash, held, peak, mdd, eq = 1.0, [], 1.0, 0.0, 1.0
        hg_state = {}
        res, until, nb, nsell = [], -1, 0, 0
        for k, d in enumerate(dd):
            pd_ = prev_of[d]
            if k:
                cash *= 1 + IRX.get(pd_, 0.0)
            if sellall and k and pd_ and sellall(pd_) and held:
                for h in held:
                    s = data[h["t"]["sym"]]
                    j = ix(h["t"]["sym"], d)
                    vo = h["v"] * (s["o"][j] / s["c"][j - 1]) if j else h["v"]
                    cash += h["size"] * vo * (1 - COST)
                nsell += len(held)
                held = []
            if sellsel and k and pd_ and sellsel(pd_) and held:
                keep_ = []
                for h in held:
                    if not h["t"].get("ai"):
                        keep_.append(h)
                        continue
                    s = data[h["t"]["sym"]]
                    j = ix(h["t"]["sym"], d)
                    vo = h["v"] * (s["o"][j] / s["c"][j - 1]) if j else h["v"]
                    cash += h["size"] * vo * (1 - COST)
                    res.append(vo - 1)
                    nsell += 1
                held = keep_
            still = []
            for h in held:
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                    res.append(h["v"] - 1)
                    if cbk and len(res) >= cbk[0] and sum(1 for x in res[-cbk[0]:] if x < 0) >= cbk[1]:
                        until = max(until, k + cbk[2])
                else:
                    still.append(h)
            held = still
            eq = cash + sum(h["size"] * h["v"] for h in held)
            ok_buy = k > 0 and k > until and not (block and pd_ and block(pd_))
            # 2026-12-03: extra(日)＝枠が空いていれば止めている日でも入る売買（指数の空売り）、mirror(合図の日)＝その日の候補を買う代わりに空売り
            ex_ = (extra or {}).get(d, []) if k > 0 else []
            if ok_buy or ex_:
                wide = univ == "all" or (switch and pd_ and switch(pd_))
                cands = [t for t in by_in.get(d, []) if wide or t["ai"]] if ok_buy else []
                if cands and mirror and pd_ and mirror(pd_):
                    cands = [mir_of(t) for t in cands]
                if cands and xform:   # 2026-12-04: 合図の売買を別の売買に置き換える（空売りN日→買い）
                    cands = [x_ for x_ in (xform(t, uk_of(univ)) for t in cands) if x_]
                cands = cands + ex_
                for t in sorted(cands, key=lambda t: (t["prio"], -t["rs"])):
                    if any(h["t"]["sym"] == t["sym"] for h in held):
                        continue
                    if skip and skip(t, pd_):   # 2026-12-03: 合図の日の形で、その売買だけ買わない
                        continue
                    if sizet and pd_ and sizet(t, pd_) == 0:
                        continue
                    if len(held) >= SLOTS or (capf and pd_ and capf(pd_) is not None and len(held) >= capf(pd_)):
                        break
                    if not t.get("bypass") and sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                        continue
                    size = min(eq / SLOTS * (sizef(pd_) if sizef and pd_ else 1.0) * (sizet(t, pd_) if sizet and pd_ else 1.0), cash)
                    if size <= 0:
                        break
                    cash -= size
                    nb += 1
                    v0 = t["path"].get(d, 1.0)
                    if t["out"] == d:
                        cash += size * v0
                        res.append(v0 - 1)
                        continue
                    held.append({"t": t, "size": size, "v": v0})
            if hedge and k:   # 2026-12-04: 前の日の引けで条件があれば、持っている株の ratio 倍の SOX を空売り（SOXX の代わり）して次の引けまで持つ
                hs_, hr_ = hedge
                on_ = pd_ in hs_
                ex_prev = hg_state.get("exp", 0.0)
                if on_ and ex_prev > 0 and SOXC.get(d) and SOXC.get(pd_):
                    cash -= hr_ * ex_prev * (SOXC[d] / SOXC[pd_] - 1) + hr_ * ex_prev * (0.01 / 252)
                if on_ != hg_state.get("on", False):
                    cash -= hr_ * (ex_prev if ex_prev else 0.0) * COST
                hg_state["on"] = on_
            eq = cash + sum(h["size"] * h["v"] for h in held)
            if hedge:
                hg_state["exp"] = sum(h["size"] * h["v"] for h in held)
            peak = max(peak, eq)
            mdd = max(mdd, 1 - eq / peak)
            if curve is not None:
                curve.append((d, eq))
        if stats is not None:
            stats.update(n=len(res), win=sum(1 for x in res if x > 0) / max(1, len(res)), buys=nb, sold=nsell)
        yrs = max(1e-9, (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25)
        return eq ** (1 / yrs) - 1, mdd, eq - 1

    f1, f5, f3 = FL["①"], FL["⑤"], FL["③"]
    FORMS = [("今のルール", {}),
             ("①SOXとS&P500が両方200日線の下の日は新しい買いを止める", {"block": lambda d: d in f1}),
             ("①で持っている銘柄も全部売り、新しい買いも止める（静観）", {"block": lambda d: d in f1, "sellall": lambda d: d in f1}),
             ("⑤SOXが下向きの200日線の下の日は新しい買いを止める", {"block": lambda d: d in f5}),
             ("⑤で持っている銘柄も全部売り、新しい買いも止める（静観）", {"block": lambda d: d in f5, "sellall": lambda d: d in f5}),
             ("③特殊な下げの印の間は新しい買いを止める", {"block": lambda d: d in f3}),
             ("損切り（損で終わった売買）が3回続いたら20取引日止める（検証案C）", {"cbk": (3, 3, 20)}),
             ("①で止める＋損切りが3回続いたら20取引日止める", {"block": lambda d: d in f1, "cbk": (3, 3, 20)})]
    UNIVS = [("全業種（後知恵なしの監視銘柄）", "all"), ("テーマの業種だけ（AI・半導体・データセンター関連の業種）", "ai")]
    if os.environ.get("BT_ERA_EXTRA") == "1":   # 2026-11-22: テーマの業種だけで、損切りが続いたら止める形の数値違いと、乗り換えとの組み合わせ
        UNIVS = [UNIVS[1]]
        sw1 = lambda d: d in f1
        FORMS = [FORMS[0],
                 ("損切りが3回続いたら20取引日止める", {"cbk": (3, 3, 20)}),
                 ("損切りが3回続いたら10取引日止める", {"cbk": (3, 3, 10)}),
                 ("損切りが3回続いたら40取引日止める", {"cbk": (3, 3, 40)}),
                 ("損切りが2回続いたら20取引日止める", {"cbk": (2, 2, 20)}),
                 ("直近5件のうち3件が損なら20取引日止める", {"cbk": (5, 3, 20)}),
                 ("損切りが3回続いたら20取引日止める＋①の日は全業種から買う", {"cbk": (3, 3, 20), "switch": sw1}),
                 ("損切りが3回続いたら20取引日止める＋⑤の日は全業種から買う", {"cbk": (3, 3, 20), "switch": lambda d: d in f5}),
                 ("⑤の日は全業種から買う", {"switch": lambda d: d in f5})]
    if os.environ.get("BT_ERA_SET") == "1203":
        # 2026-12-03 ユーザーの指示「ルールを変更するためにはまず年率および下落率が改善されるのか検証して」「下がり続けてるなら買ってはいけないのでは？」
        # 前の回答で出した案（A＝⑤、損切りが続いたら止める）と、下げ続けている間は買わない形を、同じ土台で年率と最大下落率で比べる
        from backtest_lib import load_prices as _lp
        _sx = _lp(cache, "^SOX")
        _m50 = cm.sma_list(_sx["c"], 50)
        sox50dn = {_sx["date"][k] for k in range(len(_sx["c"])) if k >= 60 and _m50[k] is not None and _m50[k - 10] is not None
                   and _sx["c"][k] < _m50[k] and _m50[k] < _m50[k - 10]}

        def s_dn(t, d):   # その銘柄が合図の日（買う前の日）に50日線より下で、50日線が10取引日前より下（下げ続けている）
            s_ = data[t["sym"]]
            k = ix(t["sym"], d)
            if k is None or k < 60:
                return False
            c_ = s_["c"]
            m = sum(c_[k - 49:k + 1]) / 50
            return c_[k] < m and m < sum(c_[k - 59:k - 9]) / 50
        dip = ("B", "C")
        FORMS = [FORMS[0], FORMS[3], FORMS[5], FORMS[6],
                 ("損切りが3回続いたら10取引日止める", {"cbk": (3, 3, 10)}),
                 ("下げ続けている銘柄（下向きの50日線の下）は買わない", {"skip": lambda t, d: s_dn(t, d)}),
                 ("下げ続けている銘柄は逆張り（押し目・急落の底）だけ買わない", {"skip": lambda t, d: t["rule"] in dip and s_dn(t, d)}),
                 ("SOXが下向きの50日線の下の日は新しい買いを止める", {"block": lambda d: d in sox50dn}),
                 ("SOXが下向きの50日線の下の日は逆張り（押し目・急落の底）だけ止める", {"skip": lambda t, d: t["rule"] in dip and d in sox50dn}),
                 ("下げ続けている銘柄は買わない＋損切りが3回続いたら20取引日止める", {"skip": lambda t, d: s_dn(t, d), "cbk": (3, 3, 20)}),
                 ("③特殊な下げの印の間は止める＋損切りが3回続いたら20取引日止める", {"block": lambda d: d in f3, "cbk": (3, 3, 20)})]
    if os.environ.get("BT_ERA_SET") == "short":
        # 2026-12-03 ユーザーの指示「真逆の事、空売りしていれば大儲けしているのでは？逆に儲からないなら何故儲からないのか確認して儲かるように改善して」
        from backtest_lib import load_prices as _lp
        _sx = _lp(cache, "^SOX")
        _m50 = cm.sma_list(_sx["c"], 50)
        sox50dn = {_sx["date"][k] for k in range(len(_sx["c"])) if k >= 60 and _m50[k] is not None and _m50[k - 10] is not None
                   and _sx["c"][k] < _m50[k] and _m50[k] < _m50[k - 10]}
        sh50, sh5 = index_shorts(sox50dn), index_shorts(f5)
        always = lambda d: True
        FORMS = [FORMS[0],
                 ("いつも真逆（候補を全部、買う代わりに空売り）", {"mirror": always}),
                 ("SOXが下向きの50日線の下の日は、候補を買う代わりに空売り（真逆）", {"mirror": lambda d: d in sox50dn}),
                 ("SOXが下向きの50日線の下の日は買いを止め、空いた枠でSOXを空売り", {"block": lambda d: d in sox50dn, "extra": sh50}),
                 ("⑤SOXが下向きの200日線の下の日は買いを止め、空いた枠でSOXを空売り", {"block": lambda d: d in f5, "extra": sh5}),
                 ("SOXが下向きの50日線の下の日は買いを止めるだけ（空売りなし。比べる元）", {"block": lambda d: d in sox50dn})]
    if os.environ.get("BT_ERA_SET") == "ls":
        # 2026-12-03: 1b の「下げの合図の日だけ逆（弱い銘柄を買い・強い銘柄を空売り）」を、今のルールの空いた資金に入れた場合
        import backtest_ls
        sl_t, dn50 = backtest_ls.sleeve_curve(globals()["CTXG"], cache, "テーマ", 5)
        sl_a, _ = backtest_ls.sleeve_curve(globals()["CTXG"], cache, "全業種", 5)

        def sleeve_trades(sl):
            out_, ds_ = {}, sorted(sl)
            i_ = 0
            while i_ < len(ds_) - 1:
                if ds_[i_] not in dn50:
                    i_ += 1
                    continue
                j_ = i_
                while j_ < len(ds_) - 1 and ds_[j_] in dn50:
                    j_ += 1
                e_, x_ = ds_[i_ + 1], ds_[min(j_ + 1, len(ds_) - 1)]   # 合図の次の日の寄り付き〜合図が消えた次の日の寄り付き
                b_ = sl[ds_[i_]]
                path_ = {d_: sl[d_] / b_ for d_ in ds_ if e_ <= d_ <= x_}
                for q_ in range(4):
                    out_.setdefault(e_, []).append({"sym": f"逆の売買{q_ + 1}", "in": e_, "out": x_, "path": path_, "prio": -1, "rule": "S",
                                                    "rs": 0, "ai": True, "bypass": True})
                i_ = j_ + 1
            return out_
        st_, sa_ = sleeve_trades(sl_t), sleeve_trades(sl_a)
        FORMS = [FORMS[0],
                 ("SOXが下向きの50日線の下の日は買いを止めるだけ", {"block": lambda d: d in dn50}),
                 ("買いを止め、空いた資金で逆の売買（テーマ: RS下位5を買い・上位5を空売り）", {"block": lambda d: d in dn50, "extra": st_}),
                 ("買いを止め、空いた資金で逆の売買（全業種: RS下位5を買い・上位5を空売り）", {"block": lambda d: d in dn50, "extra": sa_}),
                 ("買いは今のまま、空いた資金だけ逆の売買（テーマ）", {"extra": st_})]
    uk_of = lambda u: u
    try:
        from backtest_lib import load_prices as _lp0
        _sx0 = _lp0(cache, "^SOX")
        SOXC = dict(zip(_sx0["date"], _sx0["c"]))
    except Exception:
        SOXC = {}
    if os.environ.get("BT_ERA_SET") in ("seq", "seq2", "seq3", "seq4", "seq5", "seq6"):
        # 2026-12-04 ユーザーの指示「空売りは５日まで行なってそれ以降は買いにするなど一番勝率が高い日数で検証して。
        # 空売りは１日から数日だけのスイングトレードと言いませんでしたか？」
        # 今のルールの買いの合図が出た銘柄を、すぐ買わずに、まず N 日（1〜5）空売りし、その後に買う。日数は固定と、過去の勝率で選ぶ形（後知恵なし）
        from backtest_lib import load_prices as _lp
        _sx = _lp(cache, "^SOX")
        _m50 = cm.sma_list(_sx["c"], 50)
        sox50dn = {_sx["date"][k] for k in range(len(_sx["c"])) if k >= 60 and _m50[k] is not None and _m50[k - 10] is not None
                   and _sx["c"][k] < _m50[k] and _m50[k] < _m50[k - 10]}
        BOR = 0.01 / 252

        def s_dn(sym, k):
            c_ = data[sym]["c"]
            if k is None or k < 60:
                return False
            m = sum(c_[k - 49:k + 1]) / 50
            return c_[k] < m and m < sum(c_[k - 59:k - 9]) / 50

        _seq = {}

        def seq_of(t, N, M=None):
            """t の入る日・値段で N 日空売りし、N 日目の寄り付きで買い戻して買いに替え、今のルールの売りの日（M があれば M 日後）の寄り付きで売る。
            空売りは入った値段の15%上の終値で、買いは買った値段の15%下の終値で、翌日の寄り付きに手じまう。戻り値: (売買, 空売りの部分の損益, 全体の損益, 終わった日)"""
            key = (id(t), N, M)
            if key in _seq:
                return _seq[key]
            sym = t["sym"]
            s_ = data[sym]
            o_, c_, D_ = s_["o"], s_["c"], s_["date"]
            i0, i1 = ix(sym, t["in"]), ix(sym, t["out"])
            r = None
            if i0 is not None and i1 is not None and i1 > i0 and t["path"].get(t["in"]):
                px = (1 - COST) * c_[i0] / t["path"][t["in"]]
                n_ = len(D_)
                path = {}
                jc = min(i0 + N, n_ - 1)
                j = i0
                while j < jc:
                    path[D_[j]] = (2 - c_[j] / px) * (1 - COST) - BOR * (j - i0 + 1)
                    if c_[j] >= px * 1.15 and j + 1 < jc:
                        jc = j + 1
                        break
                    j += 1
                pc = o_[jc] or c_[jc - 1]
                vs = (2 - pc / px) * (1 - COST) ** 2 - BOR * (jc - i0)
                jx = i1 if M is None else min(jc + M, n_ - 1)
                if jx <= jc:
                    path[D_[jc]] = vs
                    v_end, d_end = vs, D_[jc]
                else:
                    sh = vs * (1 - COST) / pc
                    j = jc
                    while j < jx:
                        path[D_[j]] = sh * c_[j]
                        if c_[j] <= pc * 0.85 and j + 1 < jx:
                            jx = j + 1
                            break
                        j += 1
                    path[D_[jx]] = sh * (o_[jx] or c_[jx - 1]) * (1 - COST)
                    v_end, d_end = path[D_[jx]], D_[jx]
                r = ({**t, "path": path, "out": d_end}, vs - 1, v_end - 1, d_end)
            _seq[key] = r
            return r

        NS = [0, 1, 2, 3, 4, 5]
        # 過去の勝率（その日より前に終わった合図だけ）で N を選ぶ。gk＝分け方（None＝全部まとめる、"sit"＝銘柄の下げ×SOXの下げ）
        allt = sorted(trs, key=lambda t: t["in"])
        sit_of = {}
        for t in allt:
            k_ = ix(t["sym"], t["in"])
            pdk = k_ - 1 if k_ else None
            sit_of[id(t)] = (s_dn(t["sym"], pdk), prev_of.get(t["in"]) in sox50dn)

        def outcome(t, N):
            if N == 0:
                return (None, t["path"][t["out"]] - 1 if t["path"].get(t["out"]) else None, t["out"])
            r = seq_of(t, N)
            return (r[1], r[2], r[3]) if r else (None, None, None)

        def chooser(uk, mode, gk):
            """mode: plan＝合図から売りまでの全体の勝率が一番高い N、short＝空売りの部分の勝率が一番高い N（55%未満ならすぐ買う）"""
            ch = {}
            done = []   # (終わった日, 分け方, N, 空売りの損益, 全体の損益)
            for t in allt:
                if uk == "ai" and not t["ai"]:
                    continue
                for N in NS:
                    sr, pr, de = outcome(t, N)
                    if pr is not None:
                        done.append((de, sit_of[id(t)] if gk else None, N, sr, pr, t["in"]))
            done.sort(key=lambda x: x[0])
            cnt = {}
            p = 0
            for t in allt:
                if uk == "ai" and not t["ai"]:
                    continue
                while p < len(done) and done[p][0] < t["in"]:
                    _, g, N, sr, pr, _ = done[p]
                    a = cnt.setdefault((g, N), [0, 0, 0, 0.0])
                    a[0] += 1
                    a[1] += pr > 0
                    a[2] += (sr is not None and sr > 0)
                    a[3] += pr
                    p += 1
                g = sit_of[id(t)] if gk else None
                best, bv = 0, None
                for N in NS:
                    a = cnt.get((g, N))
                    if not a or a[0] < 30:
                        continue
                    if mode == "plan":
                        v = (a[1] / a[0], a[3] / a[0])
                    else:
                        if N == 0:
                            continue
                        v = (a[2] / a[0], a[3] / a[0])
                    if bv is None or v > bv:
                        best, bv = N, v
                if mode == "short" and (bv is None or bv[0] < 0.55):
                    best = 0
                ch[id(t)] = best
            return ch

        CH = {(uk, m, g): chooser(uk, m, g) for uk in ("all", "ai") for m in ("plan", "short") for g in (False, True)}
        uk_of = lambda u: "ai" if u == "ai" else "all"

        def xf_fixed(N, M=None):
            def f(t, uk):
                if N == 0:
                    return t
                r = seq_of(t, N, M)
                return r[0] if r else t
            return f

        def xf_choose(m, g):
            def f(t, uk):
                N = CH[(uk, m, g)].get(id(t), 0)
                if N == 0:
                    return t
                r = seq_of(t, N)
                return r[0] if r else t
            return f
        FORMS = [FORMS[0]] + [(f"合図の後 {N}日空売り → その後は買い（今のルールの売りの日まで）", {"xform": xf_fixed(N)}) for N in (1, 2, 3, 4, 5)] + [
            ("合図の後 5日空売り → その後10日買う", {"xform": xf_fixed(5, 10)}),
            ("合図の後 3日空売り → その後10日買う", {"xform": xf_fixed(3, 10)}),
            ("合図の後 5日空売りだけ（買わない）", {"xform": xf_fixed(5, 0)}),
            ("合図の後 2日空売りだけ（買わない）", {"xform": xf_fixed(2, 0)}),
            ("日数を過去の勝率で選ぶ（0〜5日。合図から売りまでの勝率が一番高い日数）", {"xform": xf_choose("plan", False)}),
            ("日数を過去の空売りの勝率で選ぶ（勝率55%以上のときだけ空売り、ほかはすぐ買う）", {"xform": xf_choose("short", False)}),
            ("状況ごとに日数を過去の勝率で選ぶ（銘柄が下げ続けているか×SOXが下げているか）", {"xform": xf_choose("plan", True)}),
            ("状況ごとに過去の空売りの勝率で選ぶ（55%以上のときだけ空売り）", {"xform": xf_choose("short", True)})]
        # 何日の空売りが一番勝率が高いか（合図ごと。2015年〜の全部と今回）
        SEQTAB = []
        for uk, un_ in (("all", "全業種"), ("ai", "テーマの業種")):
            for per, a_, b_ in (("2015年〜の全部", "2015-01-02", "2099-12-31"), ("今回 2026-10-01〜", "2026-10-01", "2099-12-31")):
                for gname, gf in (("全部", lambda t: True), ("銘柄が下げ続けている", lambda t: sit_of[id(t)][0]), ("SOXが下げている", lambda t: sit_of[id(t)][1]),
                                  ("どちらでもない", lambda t: not sit_of[id(t)][0] and not sit_of[id(t)][1])):
                    ts = [t for t in allt if a_ <= t["in"] <= b_ and (uk == "all" or t["ai"]) and gf(t)]
                    cells = []
                    for N in NS:
                        o_ = [outcome(t, N) for t in ts]
                        o_ = [x for x in o_ if x[1] is not None]
                        if not o_:
                            cells.append("-")
                            continue
                        pw = sum(1 for x in o_ if x[1] > 0) / len(o_)
                        pm = sum(x[1] for x in o_) / len(o_)
                        if N:
                            sw_ = sum(1 for x in o_ if x[0] is not None and x[0] > 0) / len(o_)
                            sm_ = sum(x[0] for x in o_ if x[0] is not None) / len(o_)
                            cells.append(f"空売り {sw_ * 100:.0f}%（{sm_ * 100:+.1f}%）・全体 {pw * 100:.0f}%（{pm * 100:+.1f}%）")
                        else:
                            cells.append(f"全体 {pw * 100:.0f}%（{pm * 100:+.1f}%）")
                    SEQTAB.append(f"| {un_} | {per} | {gname} | {len(ts)} | " + " | ".join(cells) + " |")
        globals()["SEQTAB"] = SEQTAB
    if os.environ.get("BT_ERA_SET") in ("seq2", "seq3", "seq4", "seq5", "seq6"):
        # 2026-12-04 ユーザーの指示「全て検証して」の検証A: 「テーマ全体が崩れる下げ」の合図の日だけ、合図の売買を「数日空売り→買い」に替える
        import json as _js2
        # テーマ株（AI・半導体・データセンター関連の業種）のうち50日線より上の割合
        up_, tot_ = {}, {}
        for sym_, s_ in data.items():
            if ind.get(sym_) not in AI:
                continue
            c_ = s_["c"]
            m_ = cm.sma_list(c_, 50)
            for k_, d_ in enumerate(s_["date"]):
                if m_[k_] is None or c_[k_] is None:
                    continue
                tot_[d_] = tot_.get(d_, 0) + 1
                up_[d_] = up_.get(d_, 0) + (c_[k_] > m_[k_])
        br = {d_: up_[d_] / tot_[d_] for d_ in tot_ if tot_[d_] >= 20}
        di_ = {d_: k_ for k_, d_ in enumerate(days)}
        brk = [br.get(d_) for d_ in days]
        c1 = {d_ for d_ in days if br.get(d_) is not None and br[d_] <= 0.30 and d_ in sox50dn}
        c2 = {d_ for d_ in days if br.get(d_) is not None and br[d_] <= 0.20}
        c3 = {days[k_] for k_ in range(10, len(days)) if brk[k_] is not None and brk[k_ - 10] is not None and brk[k_ - 10] - brk[k_] >= 0.30}
        # 決算㉓の条件（大手4社の決算の翌日の値動きの平均が−3%以下）が成り立った日から20取引日
        ej = _js2.load(open(os.path.join(cache, "earnings.json")))
        rx = []
        for s_ in ("MSFT", "GOOGL", "AMZN", "META"):
            g_ = _lp(cache, s_)
            gp_ = {d_: k_ for k_, d_ in enumerate(g_["date"])}
            for d0, _ in ej.get(s_, []):
                if d0 not in gp_ or gp_[d0] + 1 >= len(g_["date"]):
                    continue
                k_ = gp_[d0]
                d1 = g_["date"][k_ + 1]
                if d1 in di_:
                    rx.append((d1, s_, g_["c"][k_ + 1] / g_["c"][k_] - 1))
        rx.sort()
        seas, cur_ = [], []
        for r_ in rx:
            if cur_ and di_[r_[0]] - di_[cur_[-1][0]] > 20:
                seas.append(cur_)
                cur_ = []
            cur_.append(r_)
        if cur_:
            seas.append(cur_)
        c4 = set()
        for sz in seas:
            if len({r_[1] for r_ in sz}) == 4 and sum(r_[2] for r_ in sz) / len(sz) <= -0.03:
                k_ = di_[sz[-1][0]]
                c4 |= set(days[k_:k_ + 20])
        CONDS = [("テーマ株の70%以上が50日線の下で、SOXが下向きの50日線の下", c1), ("テーマ株の80%以上が50日線の下", c2),
                 ("テーマ株の50日線より上の割合が10取引日で30pt以上減った（急に崩れた）", c3), ("決算㉓の条件（大手4社の決算の翌日の平均−3%以下）から20取引日", c4),
                 ("1つ目か4つ目のどちらか", c1 | c4)]
        LBTAB = []
        if os.environ.get("BT_ERA_SET") in ("seq3", "seq4", "seq5", "seq6"):
            # 2026-12-04 ユーザーの指示「検証して」: 強かった銘柄（60取引日前にRS80以上）のうち、今日50日線の下にある割合
            # （今回の下げはテーマ全体ではなく、強かったAI銘柄に集まっていたため）
            cols_ = {}
            for sym_, s_ in data.items():
                rs_ = s_.get("rs")
                if not rs_:
                    continue
                c_ = s_["c"]
                m_ = cm.sma_list(c_, 50)
                cols_[sym_] = {d_: (c_[k_], m_[k_], rs_[k_]) for k_, d_ in enumerate(s_["date"])}
            lb, lbt, nlead = {}, {}, {}
            for k_ in range(60, len(days)):
                d_, d60 = days[k_], days[k_ - 60]
                n_ = b_ = nt_ = bt_ = 0
                for sym_, mp in cols_.items():
                    a0 = mp.get(d60)
                    a1 = mp.get(d_)
                    if not a0 or not a1 or a0[2] is None or a0[2] < 80 or a1[0] is None or a1[1] is None:
                        continue
                    below = a1[0] < a1[1]
                    n_ += 1
                    b_ += below
                    if ind.get(sym_) in AI:
                        nt_ += 1
                        bt_ += below
                if n_ >= 20:
                    lb[d_] = b_ / n_
                    nlead[d_] = n_
                if nt_ >= 10:
                    lbt[d_] = bt_ / nt_
            lbk = [lb.get(d_) for d_ in days]
            L1 = {d_ for d_, v in lb.items() if v >= 0.60}
            L2 = {d_ for d_, v in lb.items() if v >= 0.70}
            L3 = {d_ for d_, v in lbt.items() if v >= 0.60}
            L4 = {days[k_] for k_ in range(10, len(days)) if lbk[k_] is not None and lbk[k_ - 10] is not None and lbk[k_] - lbk[k_ - 10] >= 0.30}
            L5 = L1 & sox50dn
            CONDS = [("強かった銘柄（60取引日前にRS80以上）の60%以上が50日線の下", L1), ("強かった銘柄の70%以上が50日線の下", L2),
                     ("テーマの業種の強かった銘柄の60%以上が50日線の下", L3), ("強かった銘柄の50日線の下の割合が10取引日で30pt以上増えた", L4),
                     ("強かった銘柄の60%以上が50日線の下で、SOXが下向きの50日線の下", L5)]
            for d_ in days:
                if "2026-09-15" <= d_ <= "2026-11-20" and d_ in lb:
                    LBTAB.append((d_, lb[d_], lbt.get(d_), nlead[d_], d_ in sox50dn))
        globals()["LBTAB"] = LBTAB

        def sig_day(t):
            return prev_of.get(t["in"])

        def xf_cond(cond, N, M=None):
            def f(t, uk):
                if sig_day(t) not in cond:
                    return t
                r = seq_of(t, N, M)
                return r[0] if r else t
            return f

        def chooser_c(uk, cond):
            """条件の日の合図だけで、過去の勝率（合図から売りまで）が一番高い日数（0〜5）を選ぶ。条件のない日は0（すぐ買う）"""
            ch = {}
            done = []
            for t in allt:
                if (uk == "ai" and not t["ai"]) or sig_day(t) not in cond:
                    continue
                for N in NS:
                    sr, pr, de = outcome(t, N)
                    if pr is not None:
                        done.append((de, N, pr))
            done.sort(key=lambda x: x[0])
            cnt, p = {}, 0
            for t in allt:
                if (uk == "ai" and not t["ai"]) or sig_day(t) not in cond:
                    continue
                while p < len(done) and done[p][0] < t["in"]:
                    a = cnt.setdefault(done[p][1], [0, 0, 0.0])
                    a[0] += 1
                    a[1] += done[p][2] > 0
                    a[2] += done[p][2]
                    p += 1
                best, bv = 0, None
                for N in NS:
                    a = cnt.get(N)
                    if not a or a[0] < 20:
                        continue
                    v = (a[1] / a[0], a[2] / a[0])
                    if bv is None or v > bv:
                        best, bv = N, v
                ch[id(t)] = best
            return ch

        def xf_choose_c(cond):
            chs = {uk: chooser_c(uk, cond) for uk in ("all", "ai")}

            def f(t, uk):
                N = chs[uk].get(id(t), 0)
                if N == 0:
                    return t
                r = seq_of(t, N)
                return r[0] if r else t
            return f
        FORMS = [FORMS[0]]
        for cn, cs in CONDS:
            if os.environ.get("BT_ERA_SET") == "seq3":
                FORMS += [(f"{cn}の日は、逆張り（押し目・急落の底）だけ買わない", {"skip": (lambda cs_: (lambda t, d: t["rule"] in ("B", "C") and d in cs_))(cs)})]
            FORMS += [(f"{cn}の日だけ、4日空売り→買い", {"xform": xf_cond(cs, 4)}),
                      (f"{cn}の日だけ、5日空売り→買い", {"xform": xf_cond(cs, 5)}),
                      (f"{cn}の日だけ、5日空売りだけ（買わない）", {"xform": xf_cond(cs, 5, 0)}),
                      (f"{cn}の日だけ、日数を過去の勝率で選ぶ（0〜5日）", {"xform": xf_choose_c(cs)}),
                      (f"（比べる元）{cn}の日は買わない", {"skip": (lambda cs_: (lambda t, d: d in cs_))(cs)})]
        SEQTAB = []
        for uk, un_ in (("all", "全業種"), ("ai", "テーマの業種")):
            for cn, cs in CONDS:
                for per, a_, b_ in (("2015年〜の全部", "2015-01-02", "2099-12-31"), ("2015年〜（今回を除く）", "2015-01-02", "2026-09-30"), ("今回 2026-10-01〜", "2026-10-01", "2099-12-31")):
                    ts = [t for t in allt if a_ <= t["in"] <= b_ and (uk == "all" or t["ai"]) and sig_day(t) in cs]
                    cells = []
                    for N in NS:
                        o_ = [x for x in (outcome(t, N) for t in ts) if x[1] is not None]
                        if not o_:
                            cells.append("-")
                            continue
                        pw = sum(1 for x in o_ if x[1] > 0) / len(o_)
                        pm = sum(x[1] for x in o_) / len(o_)
                        if N:
                            sw_ = sum(1 for x in o_ if x[0] is not None and x[0] > 0) / len(o_)
                            cells.append(f"空売り {sw_ * 100:.0f}%・全体 {pw * 100:.0f}%（{pm * 100:+.1f}%）")
                        else:
                            cells.append(f"全体 {pw * 100:.0f}%（{pm * 100:+.1f}%）")
                    nd = len({sig_day(t) for t in ts})
                    SEQTAB.append(f"| {un_} | {cn} | {per} | {len(ts)}（{nd}日） | " + " | ".join(cells) + " |")
        globals()["SEQTAB"] = SEQTAB
        if os.environ.get("BT_ERA_SET") == "seq4":
            # 2026-12-04 ユーザーの指示「どんどん検証して」: 合図の日に止めるのではなく、量を減らす・テーマの外に移す・テーマ株を売る
            CONDS = [("テーマの業種の強かった銘柄の60%以上が50日線の下", L3), ("強かった銘柄の60%以上が50日線の下", L1),
                     ("決算㉓の条件から20取引日", c4), ("テーマの業種の強かった銘柄の60%以上が50日線の下か決算㉓から20取引日", L3 | c4),
                     ("強かった銘柄の60%以上が50日線の下で、SOXが下向きの50日線の下", L5)]
            FORMS = [FORMS[0]]
            for cn, cs in CONDS:
                inn = (lambda cs_: (lambda d: d in cs_))(cs)
                FORMS += [(f"{cn}の日は、保有を2銘柄までにする", {"capf": (lambda cs_: (lambda d: 2 if d in cs_ else None))(cs)}),
                          (f"{cn}の日は、新しく買う量を半分にする", {"sizef": (lambda cs_: (lambda d: 0.5 if d in cs_ else 1.0))(cs)}),
                          (f"{cn}の日は、テーマの業種の銘柄を買わず、テーマの外から買う", {"skip": (lambda cs_: (lambda t, d: t["ai"] and d in cs_))(cs), "switch": inn}),
                          (f"{cn}の日は、テーマの業種の保有を翌朝売り、テーマの外から買う", {"skip": (lambda cs_: (lambda t, d: t["ai"] and d in cs_))(cs), "switch": inn, "sellsel": inn}),
                          (f"{cn}の日は、テーマの業種だけの形でも全業種から買う（テーマ株も買う）", {"switch": inn})]
            SEQTAB = []
            globals()["SEQTAB"] = []
        if os.environ.get("BT_ERA_SET") == "seq5":
            # 2026-12-04 ユーザーの指示「どんどん検証して」（その2）: 利益を増やす方向の形
            # (1) 下げの間は SOX の空売りで持ち株の値下がりを打ち消す（つなぎ売り）、(2) 下げの間は早めに利益を確定する、
            # (3) 合図の質（過去の同じ状況の勝率）で買う量を変える
            def tp_of(t, tp, nmax):
                sym = t["sym"]
                s_ = data[sym]
                o_, c_, D_ = s_["o"], s_["c"], s_["date"]
                i0, i1 = ix(sym, t["in"]), ix(sym, t["out"])
                if i0 is None or i1 is None or i1 <= i0 + 1:
                    return t
                path = {}
                for j in range(i0, i1):
                    v = t["path"].get(D_[j])
                    if v is None:
                        return t
                    path[D_[j]] = v
                    if (tp is not None and v >= 1 + tp) or j - i0 + 1 >= nmax:
                        if j + 1 < i1 and o_[j + 1] and c_[j]:
                            path[D_[j + 1]] = v * o_[j + 1] / c_[j] * (1 - COST)
                            return {**t, "path": path, "out": D_[j + 1]}
                        return t
                return t

            def xf_tp(cs, tp, nmax):
                return lambda t, uk: tp_of(t, tp, nmax) if prev_of.get(t["in"]) in cs else t
            # 合図の質: 決まり（B・C・M・V）×銘柄が下げ続けているか×SOXが下げているか の過去の勝率（その日より前に終わった合図）
            qual = {}
            for uk in ("all", "ai"):
                done_ = sorted(((t["out"], (t["rule"],) + sit_of[id(t)], t["path"][t["out"]] - 1) for t in allt
                                if (uk == "all" or t["ai"]) and t["path"].get(t["out"])), key=lambda x: x[0])
                cnt_, p_ = {}, 0
                for t in allt:
                    if uk == "ai" and not t["ai"]:
                        continue
                    while p_ < len(done_) and done_[p_][0] < t["in"]:
                        a_ = cnt_.setdefault(done_[p_][1], [0, 0])
                        a_[0] += 1
                        a_[1] += done_[p_][2] > 0
                        p_ += 1
                    a_ = cnt_.get((t["rule"],) + sit_of[id(t)])
                    qual[(uk, id(t))] = a_[1] / a_[0] if a_ and a_[0] >= 30 else None
            UQ = {"u": "all"}

            def szq(hi_, lo_, mh, ml):
                def f(t, d):
                    q = qual.get((UQ["u"], id(t)))
                    if q is None:
                        return 1.0
                    return mh if q >= hi_ else (ml if q <= lo_ else 1.0)
                return f
            FORMS = [FORMS[0]]
            for cn, cs in (("SOXが下向きの50日線の下", sox50dn), ("強かった銘柄の60%以上が50日線の下で、SOXが下向きの50日線の下", L5),
                           ("テーマの業種の強かった銘柄の60%以上が50日線の下", L3)):
                FORMS += [(f"{cn}の日は、持ち株の半分の額のSOXを空売り（つなぎ売り）", {"hedge": (cs, 0.5)}),
                          (f"{cn}の日は、持ち株と同じ額のSOXを空売り（つなぎ売り）", {"hedge": (cs, 1.0)}),
                          (f"{cn}の日の合図は、+5%で利益確定（最長10日）", {"xform": xf_tp(cs, 0.05, 10)}),
                          (f"{cn}の日の合図は、+3%で利益確定（最長5日）", {"xform": xf_tp(cs, 0.03, 5)}),
                          (f"{cn}の日の合図は、5日で売る", {"xform": xf_tp(cs, None, 5)})]
            FORMS += [("合図の質: 過去の同じ状況の勝率65%以上は1.5倍、50%以下は半分買う", {"sizet": szq(0.65, 0.50, 1.5, 0.5)}),
                      ("合図の質: 過去の同じ状況の勝率65%以上は1.5倍", {"sizet": szq(0.65, -1, 1.5, 1.0)}),
                      ("合図の質: 過去の同じ状況の勝率50%以下は買わない", {"sizet": szq(2, 0.50, 1.0, 0.0)}),
                      ("合図の質: 過去の同じ状況の勝率55%以下は半分買う", {"sizet": szq(2, 0.55, 1.0, 0.5)})]
            globals()["SEQTAB"] = []
            globals()["UQ"] = UQ
        if os.environ.get("BT_ERA_SET") == "seq6":
            # 2026-12-04 ユーザーの指示「どんどん検証して」（その3）: 過去には崩れの日の合図の勝率が高かった（67〜72%）ので、その日は多く買う
            FORMS = [FORMS[0]]
            for cn, cs in (("強かった銘柄の60%以上が50日線の下", L1), ("テーマの業種の強かった銘柄の60%以上が50日線の下", L3),
                           ("強かった銘柄の60%以上が50日線の下で、SOXが下向きの50日線の下", L5), ("SOXが下向きの50日線の下", sox50dn)):
                for m_ in (1.5, 2.0):
                    FORMS.append((f"{cn}の日の合図は{m_}倍買う", {"sizef": (lambda cs_, m2: (lambda d: m2 if d in cs_ else 1.0))(cs, m_)}))
            globals()["SEQTAB"] = []
        CONDDAYS = [(cn, sorted(d_ for d_ in cs if d_ >= "2015-01-02")) for cn, cs in CONDS]
        globals()["CONDDAYS"] = CONDDAYS
    EPI = [("ITバブルの崩壊 2000-03〜2002-10", "2000-03-10", "2002-10-09"), ("2003〜2006年", "2003-01-02", "2006-12-29"),
           ("金融危機 2007-10〜2009-03", "2007-10-09", "2009-03-09"), ("2009-03〜2012年", "2009-03-10", "2012-12-31"),
           ("2015〜2021年", "2015-01-02", "2021-12-31"), ("2022年", "2022-01-03", "2022-12-30"), ("2023年〜", "2023-01-03", "2026-12-31"),
           ("今回 2026-10-01〜", "2026-10-01", "2026-12-31")]
    if os.environ.get("BT_ERA_SET") in ("seq", "seq2", "seq3", "seq4", "seq5", "seq6"):
        EPI = [("今回 2026-10-01〜", "2026-10-01", "2026-12-31"), ("2015〜16年の下げ", "2015-07-20", "2016-02-11"), ("2018年末の下げ", "2018-10-01", "2018-12-24"),
               ("コロナの下げ", "2020-02-19", "2020-03-23"), ("2022年の下げ", "2022-01-03", "2022-10-13"), ("2024年夏の下げ", "2024-07-10", "2024-08-07"),
               ("2025年春の下げ", "2025-02-19", "2025-04-08"), ("2015〜2021年", "2015-01-02", "2021-12-31"), ("2022年〜", "2022-01-03", "2026-12-31")]
    EPI = [e for e in EPI if e[1] >= lo and e[1] <= hi]
    L = []
    w = L.append
    w(f"## {label}\n")
    if globals().get("SEQTAB"):
        w("### 合図の後、何日空売りすると勝率が一番高いか（合図ごとの勝率（平均の損益）。空売り＝空売りの部分、全体＝合図から売りまで。0日＝今のルール）\n")
        w("| 監視銘柄 | 期間 | 状況（合図の前の日） | 合図の数 | 0日 | 1日 | 2日 | 3日 | 4日 | 5日 |")
        w("|---|---|---|---|---|---|---|---|---|---|")
        for l_ in globals()["SEQTAB"]:
            w(l_)
        w("")
        if globals().get("LBTAB"):
            w("### 今回の強かった銘柄の崩れ（60取引日前にRS80以上だった銘柄のうち50日線の下の割合）\n")
            w("| 日 | 強かった銘柄 | うちテーマの業種 | 強かった銘柄の数 | SOXが下向きの50日線の下 |")
            w("|---|---|---|---|---|")
            for d_, a_, b_, n_, sx_ in globals()["LBTAB"]:
                w(f"| {d_} | {a_ * 100:.0f}% | {'-' if b_ is None else f'{b_ * 100:.0f}%'} | {n_} | {'○' if sx_ else ''} |")
            w("")
        for cn_, ds_ in globals().get("CONDDAYS", []):
            runs_, st_ = [], None
            for d_ in ds_:
                if st_ is None or (dt.date.fromisoformat(d_) - dt.date.fromisoformat(runs_[-1][1])).days > 7:
                    runs_.append([d_, d_])
                    st_ = 1
                else:
                    runs_[-1][1] = d_
            w(f"- {cn_}: {len(ds_)}日・{len(runs_)}回（" + "、".join(f"{a_}〜{b_[5:]}" for a_, b_ in runs_[:40]) + ("…" if len(runs_) > 40 else "") + "）")
        w("")
    w(f"- 期間 {dd_all[0]}〜{dd_all[-1]}。売買の候補 {len(trs)}件（全業種）、うちテーマの業種 {sum(1 for t in trs if t['ai'])}件。合図の出ていた日の割合: "
      + "、".join(f"{k} {sum(1 for d in dd_all if d in v) / len(dd_all) * 100:.0f}%" for k, v in FL.items()))
    for un, uk in UNIVS:
        if globals().get("UQ"):
            globals()["UQ"]["u"] = uk
        forms = list(FORMS) + ([("テーマの業種だけ、①の日は全業種から買う（上がっている銘柄への乗り換え）", {"switch": lambda d: d in f1})] if uk == "ai" else [])
        w(f"\n### {un}\n")
        w("| 形 | 年率 | 最大下落率 | " + " | ".join(e[0] for e in EPI) + " | 売買の数 | 勝率 |")
        w("|---|---|---|" + "---|" * len(EPI) + "---|---|")
        curves = {}
        for nm, kw in forms:
            cv, st = [], {}
            cagr, mdd, _ = port(lo, hi, univ=uk, curve=cv, stats=st, **kw)
            curves[nm] = cv
            cd = dict(cv)
            ks = [d for d, _ in cv]
            cells = []
            for _, a_, b_ in EPI:
                da = next((d for d in ks if d >= a_), None)
                db = max((d for d in ks if d <= b_), default=None)
                cells.append(f"{(cd[db] / cd[da] - 1) * 100:+.0f}%" if da and db and db > da else "-")
            w(f"| {nm} | {cagr * 100:+.1f}% | {mdd * 100:.0f}% | " + " | ".join(cells) + f" | {st['n']} | {st['win'] * 100:.0f}% |")
        # 1年の区切り（20取引日ごとに空の枠から250取引日）
        w("\n1年の区切り（20取引日ごとに空の枠から始めて250取引日。今のルールとの差）:\n")
        w("| 形 | 区切りの数 | 1年の損益の平均 | 今のルールとの差（平均） | 今のルールより良かった割合 | 悪い5%の1年の損益 | 悪い5%の最大下落率 |")
        w("|---|---|---|---|---|---|---|")
        starts = list(range(0, len(dd_all) - 250, 20))
        base_r = None
        for nm, kw in forms:
            rr, md = [], []
            for s0 in starts:
                _, m_, r_ = port(dd_all[s0], dd_all[s0 + 250], univ=uk, **kw)
                rr.append(r_)
                md.append(m_)
            if base_r is None:
                base_r = rr
            diff = [a_ - b_ for a_, b_ in zip(rr, base_r)]
            q = lambda xs, f: sorted(xs)[max(0, int(len(xs) * f) - 1)]
            w(f"| {nm} | {len(rr)} | {sum(rr) / len(rr) * 100:+.1f}% | {sum(diff) / len(diff) * 100:+.1f}pt | "
              f"{sum(1 for x in diff if x > 0) / len(diff) * 100:.0f}% | {q(rr, 0.05) * 100:+.1f}% | {sorted(md)[int(len(md) * 0.95)] * 100:.0f}% |")
            print(label, un, nm, "済み", file=sys.stderr)
        yrs_ = sorted({d[:4] for d in dd_all})
        w("\n年ごとの損益:\n")
        w("| 形 | " + " | ".join(yrs_) + " |")
        w("|---|" + "---|" * len(yrs_))
        for nm, cv in curves.items():
            cd = dict(cv)
            ks = [d for d, _ in cv]
            cells = []
            prev_v = 1.0
            for y in yrs_:
                yk = [d for d in ks if d[:4] == y]
                v = cd[yk[-1]]
                cells.append(f"{(v / prev_v - 1) * 100:+.0f}")
                prev_v = v
            w(f"| {nm} | " + " | ".join(cells) + " |")
    out = os.environ.get("BT_ERA_OUT")
    txt = "\n".join(L) + "\n"
    if out:
        open(out, "w", encoding="utf-8").write(txt)
    print(txt)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--cache", default=DEFAULT_CACHE)
    r.add_argument("--etf", default=None, help="etf2x: 2倍ETFにする銘柄（カンマ区切り）。省略すると backtest_2x.HAS_2X")
    r.add_argument("--drag", default=None, help="etf2x: 2倍ETFの目減り（年率）。数値なら全部同じ、'measured' なら 新分析ツール/2倍ETFの対応表.json の実測（ないものは0.12）")
    r.add_argument("--tag", default="", help="etf2x: 結果のファイル名と見出しに付ける名前（例: ムームー証券）")
    r.add_argument("--stage", default="all", choices=("ls", "situ", "sell", "combo", "half", "filter", "rule", "stats", "dd", "robust", "earn", "realized", "etf2x", "etfrule", "weinstein", "rsi", "pivot", "exits", "pullback", "recover", "prio", "slope", "slope2", "slope3", "swap", "premium", "hot", "hotyear", "ideas", "theme", "halfadd", "replay", "stopcheck", "actual", "stopfreq", "themedrop", "crashstops", "ddsize", "shock", "parity", "audit", "opt1", "opt2", "sigcount", "era", "all"))
    r.add_argument("--keep-open", action="store_true", help="データの最終日までに売りが来ていない売買も最終日の終値で数える（2026-10-16 の点検。以前は数えなかった）")
    r.add_argument("--overlap", action="store_true", help="同じ銘柄の売買を持っている間の合図も数える（2026-10-16 の点検。以前は数えなかった）")
    r.add_argument("--recdir", default=None, help="parity: 毎朝の record.json を置いたディレクトリ")
    r.add_argument("--watch87", action="store_true", help="actual: 監視銘柄を後知恵なしの一覧ではなく 新分析ツール/テーマ監視銘柄.md の銘柄に固定する（後知恵あり。S&P500の構成銘柄かどうかは問わない）")
    a = ap.parse_args()
    bl.KEEP_OPEN, bl.OVERLAP = a.keep_open or bl.KEEP_OPEN, a.overlap or bl.OVERLAP   # BT_FIXED=1 のときは指定がなくても直した数え方
    # 2026-11-22: 別の期間（1999〜2012年、`--stage era`）で動かすときの始まり・設計期間の区切りと、流動性の決まり。
    # 古い期間の株価は後の株式分割で小さく調整されているので（1999年のAAPLは約0.3ドル）、「株価5ドル以上・出来高25万株以上」の代わりに
    # 同じ下限の売買代金（50日平均の出来高×終値 ≧ 125万ドル。分割の調整で変わらない）で判定する（BT_LIQ_DOLLAR=1）
    cb.START = os.environ.get("BT_START", cb.START)
    cb.IS_END = os.environ.get("BT_IS_END", cb.IS_END)
    cb.OOS_START = os.environ.get("BT_OOS_START", cb.OOS_START)
    if os.environ.get("BT_LIQ_DOLLAR") == "1":
        import backtest_trend as bt_liq
        def _liq_dollar(s, i, spans):
            return (s["vol50"][i] is not None and s["vol50"][i] * s["c"][i] >= 1_250_000 and bl.is_member(spans, s["date"][i]))
        bt_liq.liquid = _liq_dollar
        bs.liquid = _liq_dollar
    ctx = cb.setup(a.cache, with_parts=False)
    data, members, ind, days, G, end = (ctx[k] for k in ("data", "members", "ind", "days", "G", "end"))
    globals()["CTXG"] = ctx   # 2026-12-03: era の BT_ERA_SET=ls で構成銘柄の表を使う
    if a.watch87:   # 今のテーマ監視銘柄（87銘柄）だけにルールを当てる（2026-10-14 ユーザーの指示。後知恵あり）
        import re as re_
        md = open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "テーマ監視銘柄.md"), encoding="utf-8").read()
        W87 = {m.group(1) for m in re_.finditer(r"(?m)^\| ([A-Z][A-Z0-9.\-]*) \|", md) if m.group(1) != "ティッカー"}
        if os.environ.get("BT_NO_EXTRA87") != "1":   # 2026-10-25 の点検: S&P500 でない監視銘柄（ALAB・ARM・ASML・CRWV・NBIS・SHOP）と上場1年未満の Q が抜けていた
            add_extra87(sorted(W87 - set(data)), ctx, a.cache)
        W87 &= set(data)
        globals()["W87G"] = W87   # 2026-11-08: opt_stage の主導株（RSの上位10銘柄）で使う
        print(f"テーマ監視銘柄 {len(W87)} 銘柄（データあり）", file=sys.stderr)
        liq = lambda s_, i: s_["vol50"][i] is not None and s_["c"][i] >= 5 and s_["vol50"][i] >= 250_000
        rank10 = {}
        posm = {x: {d_: k for k, d_ in enumerate(data[x]["date"])} for x in W87}
        for d_ in days:
            rk = sorted(((data[x]["rs"][posm[x][d_]] or 0, x) for x in W87 if d_ in posm[x]), reverse=True)
            rank10[d_] = {x for _, x in rk[:10]}
        ctx["ok_rot"] = lambda s_, i, sp: s_["sym"] in W87 and liq(s_, i)
        ctx["ok10"] = lambda s_, i, sp: s_["sym"] in W87 and liq(s_, i) and s_["sym"] in rank10.get(s_["date"][i], ())
    pos = {}

    def idx(sym, d):
        if sym not in pos:
            pos[sym] = {x: k for k, x in enumerate(data[sym]["date"])}
        return pos[sym][d]

    def b3_exit(t):
        s, sym = data[t["sym"]], t["sym"]
        o, h, l, c = s["o"], s["h"], s["l"], s["c"]
        i0, n, px = idx(sym, t["in"]), len(c), t["px"]
        if i0 >= n - 1:   # 2026-10-18: データの最終日に買う売買は数えない（同じ日に買って売る扱いになり、枠を使わずに何十銘柄も買っていた）
            return None
        floor, pend, j = px * (1 - STOP), False, i0
        while j < n:
            if pend:
                return j, o[j]
            if l[j] <= floor:
                return j, min(o[j] if j > i0 else px, floor)
            if j > i0 and s["bb_up"][j - 1] is not None and h[j] >= s["bb_up"][j - 1]:
                return j, max(o[j], s["bb_up"][j - 1])
            if j + 1 >= n:
                return (j, c[j]) if bl.KEEP_OPEN else None   # データの最終日: 以前は数えなかった（2026-10-16 の点検）
            if j - i0 >= bs.MAX_HOLD or (s["pctb"][j] is not None and s["pctb"][j] >= 1.0):
                pend = True
            j += 1
        return None

    old, bs.STOP_MAX = bs.STOP_MAX, STOP
    try:
        b3_raw = bs.simulate(data, members, bs.O_method3, bs.X_upper_band, cb.START, end, ok=ctx["ok_rot"])
    finally:
        bs.STOP_MAX = old

    def rec(sym, i0, i1, px, xp, rule, prio=0):
        return {"sym": sym, "i0": i0, "i1": i1, "px": px, "xp": xp, "rule": rule, "prio": prio}

    base = []
    for t in b3_raw:
        x = b3_exit(t)
        if x:
            base.append(rec(t["sym"], idx(t["sym"], t["in"]), x[0], t["px"], x[1], "B"))

    def from_gen(lst, rule, prio=0):
        return [rec(t["sym"], idx(t["sym"], t["in"]), idx(t["sym"], t["out"]), t["px"], t["px"] * (1 + t["ret"]), rule, prio) for t in lst]

    base += from_gen(G(ctx["CR"](10), ctx["above5"], ctx["ok_rot"], STOP, 60), "C")
    if os.environ.get("OPT_C15") == "1":   # 急落の底を RSI(2)≦15 にした場合に増える売買（2026-10-17、数値の調整の確かめ直し）。opt の形 c15 のときだけ使う
        have_ = {(t["sym"], t["i0"]) for t in base if t["rule"] == "C"}
        base += [{**t, "x": "c15"} for t in from_gen(G(ctx["CR"](15), ctx["above5"], ctx["ok_rot"], STOP, 60), "C") if (t["sym"], t["i0"]) not in have_]
    base += from_gen(G(bm2.E_base(2.0), ctx["below50"], ctx["ok_rot"], STOP), "M")
    base += from_gen(G(ctx["v2o"], ctx["below50"], ctx["ok10"], STOP), "V")
    if os.environ.get("OPT_OUTSIDE") == "1":   # テーマの外の強い銘柄（毎朝の theme_scan.py の空き枠の候補。2026-10-18、バックテストに入れていなかったので確かめる）
        # S&P500の構成銘柄で、その週の監視銘柄でないもの: RS≧90・終値＞150日線＞20日前の150日線・流動性・業種の3カ月の強さが上位20%（backtest_industry と同じ）。
        # 4つのルールを同じように当て、新高値V2のRS上位10はテーマの外の銘柄の中で数える。opt の形 outside のときだけ使い、同じ日の監視銘柄の候補の後に買う
        import backtest_industry as _bi
        for x_ in data:
            data[x_]["ind"] = ind.get(x_)
        IR_ = _bi.industry_ranks(data, members)
        elig_ = {}
        for sym_, s_ in data.items():
            c_ = s_["c"]
            cs_ = [0.0]
            for v_ in c_:
                cs_.append(cs_[-1] + v_)
            for i in range(170, len(c_)):
                r_ = s_["rs"][i]
                if r_ is None or r_ < 90:
                    continue
                m150, m150p = (cs_[i + 1] - cs_[i - 149]) / 150, (cs_[i - 19] - cs_[i - 169]) / 150
                if not (c_[i] > m150 > m150p) or not cb.bt.liquid(s_, i, members.get(sym_, [])) or ctx["ok_rot"](s_, i, members.get(sym_, [])):
                    continue
                rk_ = IR_.get(s_["date"][i], {}).get(ind.get(sym_))
                if rk_ is None or rk_ > 0.2:
                    continue
                elig_.setdefault(s_["date"][i], {})[sym_] = r_
        top10_ = {d_: set(sorted(m_, key=lambda k: -m_[k])[:10]) for d_, m_ in elig_.items()}
        ok_out = lambda s_, i, sp: s_["sym"] in elig_.get(s_["date"][i], ())
        ok10_out = lambda s_, i, sp: s_["sym"] in top10_.get(s_["date"][i], ())
        old2_, bs.STOP_MAX = bs.STOP_MAX, STOP
        try:
            b3o_ = bs.simulate(data, members, bs.O_method3, bs.X_upper_band, cb.START, end, ok=ok_out)
        finally:
            bs.STOP_MAX = old2_
        outs_ = []
        for t in b3o_:
            x = b3_exit(t)
            if x:
                outs_.append(rec(t["sym"], idx(t["sym"], t["in"]), x[0], t["px"], x[1], "B"))
        outs_ += from_gen(G(ctx["CR"](10), ctx["above5"], ok_out, STOP, 60), "C")
        outs_ += from_gen(G(bm2.E_base(2.0), ctx["below50"], ok_out, STOP), "M")
        outs_ += from_gen(G(ctx["v2o"], ctx["below50"], ok10_out, STOP), "V")
        base += [{**t, "x": "out"} for t in outs_]
        print(f"テーマの外: 対象の日 {len(elig_)}日・1日平均 {sum(len(v) for v in elig_.values()) / max(1, len(elig_)):.1f}銘柄、売買 "
              + "、".join(f"{r_} {sum(1 for t in outs_ if t['rule'] == r_)}" for r_ in "BCMV"), file=sys.stderr)
    if os.environ.get("OPT_RESV") == "1":   # 予約（パターンB）の約定（2026-10-25 ユーザーの指示。opt の形 resv のときだけ使う）
        base += resv_trades(data, members, ctx, end, idx, b3_exit, rec)
    XTRA = {x for x in os.environ.get("OPT_EXTRA", "").split(",") if x}   # 見送った候補の確かめ直し（2026-10-17）で足す買いの合図。opt の形で rules に入れたときだけ使う
    if XTRA:
        import json as _json
        from backtest_lib import load_prices as _lp, sma as _sma
        if "E" in XTRA:   # 決算後のドリフト（--stage ideas の③）: 決算の日か翌日に +5%以上の窓・陽線・出来高2倍 → 翌日の寄り付き、50日線割れ・40日
            earn_ = _json.load(open(os.path.join(a.cache, "earnings.json"), encoding="utf-8"))
            edays_ = {k: {x[0] for x in v} for k, v in earn_.items()}
            def E_pead(i, s):
                ed = edays_.get(s["sym"])
                if not ed or i < 1 or (s["date"][i] not in ed and s["date"][i - 1] not in ed):
                    return None
                gap = s["o"][i] / s["c"][i - 1] - 1
                v50 = s["vol50"][i - 1] if s.get("vol50") else None
                return -gap if gap >= 0.05 and s["c"][i] >= s["o"][i] and v50 and s["v"][i] >= 2 * v50 else None
            base += from_gen(G(E_pead, ctx["below50"], ctx["ok_rot"], STOP, 40), "E")
        if "G" in XTRA:   # 窓を開けた日に買う G2（backtest_gap.py）: 寄り付きが前日の終値の−3%以下・VIX≧20 → 翌日の寄り付き、5日で売る
            vx_ = _lp(a.cache, "^VIX")
            vix_ = dict(zip(vx_["date"], vx_["c"]))
            E_g2 = lambda i, s: -(s["rs"][i] or 0) if i >= 1 and s["o"][i] / s["c"][i - 1] - 1 <= -0.03 and vix_.get(s["date"][i], 0) >= 20 else None
            base += from_gen(G(E_g2, lambda j, s, k, px: k >= 5, ctx["ok_rot"], STOP, 30), "G")
        if "U" in XTRA:   # 上昇相場の短い押し（backtest_regime.py）: 終値＞50日線＞200日線・50日線が20日で+2%・ADX≧20・RSI(2)≦10 → 翌日の寄り付き、終値が5日線より上で売る、30日
            import backtest_regime as _brg
            base += from_gen(G(_brg.E_rsi2_up, _brg.X_MA5, ctx["ok_rot"], STOP, 30), "U")
        if "L" in XTRA:   # リーダーの押し目の包み足 L2（backtest_leaders.py）: RS≧90・200日線より上・押した後の強気の包み足 → 翌日の寄り付き、%b≧1で売る
            import backtest_leaders as _bld
            from backtest_regime import X_BAND as _XB
            base += from_gen(G(_bld.L2, _XB, ctx["ok_rot"], STOP), "L")
        if "K" in XTRA:   # クレノー（backtest_newbooks.py の監視銘柄版）: 金曜に90日の回帰の傾き×決定係数が監視銘柄の上位20%・100日線より上・90日に15%の窓なし・S&P500が200日線より上 → 月曜の寄り付き
            import backtest_newbooks as _bnb
            from backtest_lib import is_member as _ism
            for s_ in data.values():
                _bnb.prep(s_)
            wk_ = lambda d: dt.date.fromisoformat(d).isocalendar()[1]
            fri_ = {d for k, d in enumerate(days) if k + 1 == len(days) or wk_(days[k + 1]) != wk_(d)}
            g_ = _lp(a.cache, "^GSPC")
            gc_, gm_ = dict(zip(g_["date"], g_["c"])), dict(zip(g_["date"], _sma(g_["c"], 200)))
            mkt_ok_ = lambda d: gm_.get(d) is not None and gc_[d] > gm_[d]
            P_ = {k: {d: i for i, d in enumerate(v["date"])} for k, v in data.items()}
            cut_ = {}
            for f in sorted(fri_):
                xs_ = []
                for sym_, d_ in data.items():
                    k = P_[sym_].get(f)
                    if k is None or not ctx["ok_rot"](d_, k, members[sym_]):   # 監視銘柄（ok_rot はその金曜より前の金曜の一覧。元の計算は同じ金曜の一覧）
                        continue
                    sc = d_["clenow"][k]
                    if sc is None or d_["ma100"][k] is None or d_["c"][k] <= d_["ma100"][k] or d_["gap90"][k]:
                        continue
                    xs_.append(sc)
                xs_.sort(reverse=True)
                cut_[f] = xs_[max(0, int(len(xs_) * 0.2) - 1)] if xs_ else None
            def E_cl(i, s):
                d = s["date"][i]
                if d not in fri_ or not mkt_ok_(d):
                    return None
                sc, cu = s["clenow"][i], cut_.get(d)
                if sc is None or cu is None or sc < cu or s["ma100"][i] is None or s["c"][i] <= s["ma100"][i] or s["gap90"][i]:
                    return None
                return -sc
            def X_cl(j, s, k, px):
                d = s["date"][j]
                if s["ma100"][j] is not None and s["c"][j] < s["ma100"][j]:
                    return True
                if s["gap90"][j] and abs(s["o"][j] / s["c"][j - 1] - 1) >= 0.15:
                    return True
                if d in fri_:
                    sc, cu = s["clenow"][j], cut_.get(d)
                    return sc is None or cu is None or sc < cu
                return False
            base += from_gen(G(E_cl, X_cl, ctx["ok_rot"], STOP), "K")
        if "D" in XTRA:   # ちょる子氏の「材料のない急落を買う」（2026-10-26）: 売買代金の大きい監視銘柄が前日比−3%以上、S&P500は−1%より小さい下げ、
            # 決算の日・その前の日でない（材料なしの代わり）→ 翌日の寄り付きで買い、終値が20日線（ボリンジャーの中央線）以上になった翌日の寄り付きで売る、20取引日まで
            import earnings_history as _eh
            ed_ = {k: {x[0] for x in v} for k, v in _eh.load_earnings(a.cache).items()}
            gs_ = _lp(a.cache, "^GSPC")
            spr_ = {gs_["date"][k]: gs_["c"][k] / gs_["c"][k - 1] - 1 for k in range(1, len(gs_["c"]))}
            def E_drop(i, s):
                c = s["c"]
                if i < 60 or s["vol50"][i] is None or c[i] / c[i - 1] - 1 > -0.03 or spr_.get(s["date"][i], 0.0) <= -0.01:
                    return None
                if s["vol50"][i] * c[i] < 3e8:   # 1日の売買代金（50日平均の出来高×終値）3億ドル以上＝大型株の代わり
                    return None
                es = ed_.get(s["sym"], ())
                if s["date"][i] in es or s["date"][i - 1] in es:
                    return None
                return -(s["rs"][i] or 0)
            X_mid = lambda j, s, k, px: s["bb_mid"][j] is not None and s["c"][j] >= s["bb_mid"][j]
            base += from_gen(G(E_drop, X_mid, ctx["ok_rot"], STOP, 20), "D")
        if "P" in XTRA:   # ペトラリア氏の買い方（2026-10-25）。手じまいは順張りと同じ（50日線割れ・損切り15%・かぶせ線・半分売り）
            base += from_gen(G(E_pet, ctx["below50"], ctx["ok_rot"], STOP), "P")
        if "Q" in XTRA:   # ペトラリア氏の下降トレンドラインの上抜け（2026-10-25）
            base += from_gen(G(E_tline, ctx["below50"], ctx["ok_rot"], STOP), "Q")
        print("足した合図: " + "、".join(f"{r_} {sum(1 for t in base if t['rule'] == r_)}" for r_ in sorted(XTRA)), file=sys.stderr)
    need = {t["sym"] for t in base} if a.stage not in ("rule", "all") else set(data)
    for k, sym in enumerate(sorted(need)):
        prep_more(data[sym])
    print(f"準備ができた（{len(need)}銘柄）", file=sys.stderr)

    def safe(f, s, j):
        try:
            return bool(f(s, j))
        except (TypeError, ValueError, IndexError, ZeroDivisionError, KeyError):
            return False

    TREND, REV = ("M", "V", "P", "Q"), ("B", "C")   # P・Q（ペトラリア氏の買い方、OPT_EXTRA のときだけ）は順張りとして扱う

    def sim(t, extra=(), extra_rules=(), half="c1", half_rules=TREND, full_dc=True, dc_half=False, bear_rev=True):
        """1つの枠の価値の推移（最初を1）。extra の合図は extra_rules の売買に当て、翌日の寄り付きで全部売って枠を空ける"""
        s = data[t["sym"]]
        o, c = s["o"], s["c"]
        i0, i1, px = t["i0"], t["i1"], t["px"]
        if i1 == i0:
            return {s["date"][i0]: (1 - COST) * t["xp"] / px * (1 - COST)}
        sh, k = (1 - COST) / px, 0.0
        path = {s["date"][i0]: sh * c[i0]}
        pend, half_done = None, t["rule"] not in half_rules
        trend = t["rule"] in TREND
        fns = list(extra) if t["rule"] in extra_rules else []
        for j in range(i0 + 1, i1 + 1):
            d = s["date"][j]
            if j == i1:
                path[d] = k + sh * t["xp"] * (1 - COST)
                break
            if pend == "sell":
                path[d] = k + sh * o[j] * (1 - COST)
                break
            if pend == "half":
                k += sh / 2 * o[j] * (1 - COST)
                sh /= 2
            pend = None
            path[d] = k + sh * c[j]
            if j + 1 >= i1:
                continue
            if trend and full_dc and safe(xs.dark_cloud, s, j):
                if dc_half and not half_done:
                    pend, half_done = "half", True
                    continue
                if not dc_half:
                    pend = "sell"
                    continue
            if bear_rev and not trend and safe(rb.big_bear, s, j):     # 逆張りの大陰線（2026-10-02 採用）
                pend = "sell"
                continue
            if any(safe(f, s, j) for f in fns):
                pend = "sell"
            elif not half_done and half and safe(half, s, j):
                pend, half_done = "half", True
        return path

    def build(extra=(), extra_rules=(), drop=None, add=(), **kw):
        out = []
        half = kw.pop("half", "c1")
        hf = xc.c1 if half == "c1" else half
        for t in list(base) + list(add):
            if drop and drop(t):
                continue
            p = sim(t, extra, extra_rules, half=hf, **kw)
            out.append({"sym": t["sym"], "in": data[t["sym"]]["date"][t["i0"]], "out": max(p), "path": p, "prio": t["prio"], "rule": t["rule"], "w": t.get("w", 1.0)})
        return out

    is_hi = max((d for d in days if d <= cb.IS_END), default=days[-1])
    oos_lo = min((d for d in days if d >= cb.OOS_START), default=days[-1])

    def port(trs, seed, lo, hi, curve=None, rcurve=None, closed=None):
        dd = [d for d in days if lo <= d <= hi]
        by_in = {}
        for t in trs:
            if lo <= t["in"] and t["out"] <= hi:
                by_in.setdefault(t["in"], []).append(t)
        rnd = random.Random(seed)
        cash, held, peak, mdd, eq = 1.0, [], 1.0, 0.0, 1.0
        for d in dd:
            still = []
            for h in held:
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                    if closed is not None:
                        closed.append((d, h["t"]["path"][d] - 1, h["size"] * (h["v"] - 1)))
                else:
                    still.append(h)
            held = still
            eq = cash + sum(h["size"] * h["v"] for h in held)
            for t in sorted(by_in.get(d, []), key=lambda t: (t["prio"], rnd.random())):
                if any(h["t"]["sym"] == t["sym"] for h in held):
                    continue
                if len(held) >= SLOTS:
                    break
                if sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                    continue
                size = min(eq / SLOTS * t.get("w", 1.0), cash)
                if size <= 0:
                    break
                cash -= size
                v0 = t["path"].get(d, 1.0)
                if t["out"] == d:
                    cash += size * v0
                    continue
                held.append({"t": t, "size": size, "v": v0})
            eq = cash + sum(h["size"] * h["v"] for h in held)
            peak = max(peak, eq)
            mdd = max(mdd, 1 - eq / peak)
            if curve is not None:
                curve.append(eq)
            if rcurve is not None:
                rcurve.append(cash + sum(h["size"] for h in held))   # 持っている株は買った額のまま（確定した損益だけ）
        yrs = (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25
        return eq ** (1 / yrs) - 1, mdd

    def ev(trs, seeds):
        s0, n = seeds
        a_ = [port(trs, s0 + k, days[0], days[-1]) for k in range(n)]
        i_ = [port(trs, s0 + k, days[0], is_hi)[0] for k in range(n)]
        o_ = [port(trs, s0 + k, oos_lo, days[-1])[0] for k in range(n)]
        return {"all": cb.med([x[0] for x in a_]), "mdd": cb.med([x[1] for x in a_]), "is": cb.med(i_), "oos": cb.med(o_)}

    if a.stage == "situ":    # 2026-12-04: 銘柄ごとの状況の勝率で買い・空売り・見送りを決める形（tools/backtest_situ_stock.py）
        import backtest_situ_stock
        return backtest_situ_stock.run(ctx, a.cache, globals().get("W87G"))
    if a.stage == "ls":    # 2026-12-03: 買いと空売りを同時に持つ形・毎日買いか空売りかを決める1日スイング（tools/backtest_ls.py）
        import backtest_ls
        return backtest_ls.run(ctx, a.cache, globals().get("W87G"))
    if a.stage == "era":   # 2026-11-22: 長い下げを含む期間で、止める形・静観・乗り換えを確かめる（検証案B・C）
        return era_stage(data, build, days, ind, a.cache)
    cur_tr = build()
    CUR = {sd: ev(cur_tr, sd) for sd in (SCREEN, CONF1, CONF2)}
    print("土台", {k[0]: (round(v["all"], 3), round(v["is"], 3), round(v["oos"], 3)) for k, v in CUR.items()}, file=sys.stderr)

    def better(e, sd):
        return e["is"] > CUR[sd]["is"] and e["oos"] > CUR[sd]["oos"]

    def cell(e):
        return f"{pct(e['all'])} | {pct(e['mdd'])} | {pct(e['is'])} | {pct(e['oos'])}"

    def screen_and_confirm(title, items, w):
        """items: [(ラベル, 売買の一覧を作る関数)]。ふるい→確認"""
        w(f"\n## {title}\n")
        c0 = CUR[SCREEN]
        w(f"今のルール（乱数20通り）: 年率 {pct(c0['all'])}、最大下落率 {pct(c0['mdd'])}、設計期間 {pct(c0['is'])}、確認期間 {pct(c0['oos'])}\n")
        w("| 形 | 年率 | 最大下落率 | 設計期間 | 確認期間 | ふるい |")
        w("|---|---|---|---|---|---|")
        res, passed = [], []
        for lab, mk in items:
            trs = mk()
            e = ev(trs, SCREEN)
            ok = better(e, SCREEN)
            res.append((lab, e, trs))
            w(f"| {lab} | {cell(e)} | {'通過' if ok else ''} |")
            if ok:
                passed.append((lab, e, trs))
            print(title, lab, "通過" if ok else "", file=sys.stderr)
        w(f"\n通過: {len(passed)}通り / {len(items)}通り\n")
        sure = []
        if passed:
            w("### 確認（別の乱数50通り×2組）\n")
            c1_, c2_ = CUR[CONF1], CUR[CONF2]
            w(f"今のルール: 1組目 年率 {pct(c1_['all'])}・最大下落率 {pct(c1_['mdd'])}・設計 {pct(c1_['is'])}・確認 {pct(c1_['oos'])}／"
              f"2組目 {pct(c2_['all'])}・{pct(c2_['mdd'])}・{pct(c2_['is'])}・{pct(c2_['oos'])}\n")
            w("| 形 | 1組目 年率 | 最大下落率 | 設計 | 確認 | 2組目 年率 | 最大下落率 | 設計 | 確認 | 3組とも両方の期間で上回ったか |")
            w("|---|---|---|---|---|---|---|---|---|---|")
            for lab, e0, trs in passed:
                e1, e2 = ev(trs, CONF1), ev(trs, CONF2)
                ok = better(e1, CONF1) and better(e2, CONF2)
                w(f"| {lab} | {cell(e1)} | {cell(e2)} | {'**確か**' if ok else ''} |")
                if ok:
                    sure.append((lab, e0, e1, e2, trs))
                print(title, lab, "確か" if ok else "×", file=sys.stderr)
        return res, sure

    if a.stage == "weinstein":
        import backtest_trend as bt_
        for d_ in data.values():
            if "wend" not in d_:
                bt_.weekly(d_)
        wt = gen_trades(data, members, bt_.E_weinstein(10, ma="10"), bt_.X_weekly_below("10"), cb.START, end, ok=ctx["ok_rot"],
                        fill="open", max_hold=500, stop_pct=STOP)
        W_plain = from_gen(wt, "W")
        W_trend = from_gen(wt, "M")            # 順張りと同じ売り（かぶせ線で全部・反転の合図で半分）も当てる
        W_low = from_gen(wt, "M", prio=1)      # 空き枠だけ
        for t in W_plain + W_trend + W_low:
            prep_more(data[t["sym"]]) if "rsi14" not in data[t["sym"]] else None
        L = []
        w = L.append
        w(f"---\ntype: backtest\ntitle: ワインスタイン10週を加えるか\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage weinstein\n---\n")
        w("# ワインスタイン10週を5つ目のルールとして加えるか（今の測り方）\n")
        w("ワインスタイン10週: 金曜（週の最終取引日）の引けで、週足の終値が10週線より上・10週線が前週より上・直前10週の高値を上抜け・その週の出来高が直前4週の平均の2倍以上"
          "→ 翌取引日の寄り付きで買う。手じまいは週足の終値が10週線割れ（翌取引日の寄り付き）、損切り15%。後知恵なしの監視銘柄（2015年〜）。"
          f"合図 {len(wt)}件（年{len(wt) / 11.7:.0f}件）。以前は今の87銘柄（後知恵あり）の直近3年だけで試していた（`テーマ監視銘柄・直近3年.md`）。\n")
        tr_ = build(add=W_plain)
        wr = [t["path"][t["out"]] - 1 for t in tr_ if t["rule"] == "W"]
        if wr:
            des = [t["path"][t["out"]] - 1 for t in tr_ if t["rule"] == "W" and t["in"] <= is_hi]
            con = [t["path"][t["out"]] - 1 for t in tr_ if t["rule"] == "W" and t["in"] >= oos_lo]
            w(f"ワインスタイン10週の全部の合図: 勝率 {pct(sum(1 for x in wr if x > 0) / len(wr), 0)}、1回平均 {pct(sum(wr) / len(wr), 2)}"
              f"（設計期間 {pct(sum(des) / len(des), 2) if des else '-'}／確認期間 {pct(sum(con) / len(con), 2) if con else '-'}）\n")
        items = [("今の4つ＋ワインスタイン10週（売りは10週線割れだけ）", lambda: build(add=W_plain)),
                 ("今の4つ＋ワインスタイン10週（順張りと同じく、かぶせ線・反転の合図でも売る）", lambda: build(add=W_trend)),
                 ("今の4つ＋ワインスタイン10週を空き枠だけ（順張りと同じ売り）", lambda: build(add=W_low))]
        screen_and_confirm("ワインスタイン10週を加える", items, w)
        w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
        open(OUTDIR + "ワインスタイン10週を加えるか.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
        print("書き出し", file=sys.stderr)
        return
    if a.stage == "etfrule":
        return etf_rule_stage(build, port, ev, (SCREEN, CONF1, CONF2), days, set(a.etf.split(",")))
    if a.stage == "etf2x":
        return etf2x_stage(build, port, ev, CUR, (SCREEN, CONF1, CONF2), days, is_hi, oos_lo,
                           set(a.etf.split(",")) if a.etf else None, a.tag, a.drag)
    if a.stage == "realized":
        import statistics
        tr = build()
        S0, NS = CONF1
        rows = []
        for k in range(NS):
            c, rc, cl = [], [], []
            port(tr, S0 + k, days[0], days[-1], curve=c, rcurve=rc, closed=cl)
            def mdd_of(x):
                pk, m, start, worst = x[0], 0.0, 0, (0, 0, 0)
                for i, v in enumerate(x):
                    if v > pk:
                        pk, start = v, i
                    if 1 - v / pk > m:
                        m, worst = 1 - v / pk, (start, i)
                return m, worst
            m1, w1 = mdd_of(c)
            m2, w2 = mdd_of(rc)
            loss = [x for x in cl if x[1] < 0]
            stop = [x for x in cl if x[1] <= -0.14]
            rows.append({"mtm": m1, "real": m2, "w1": w1, "w2": w2, "n": len(cl), "loss": len(loss), "stop": len(stop),
                         "loss_amt": -sum(x[2] for x in loss), "stop_amt": -sum(x[2] for x in stop)})
        med = lambda key: statistics.median(r[key] for r in rows)
        srt_ = sorted(rows, key=lambda r: r["mtm"])
        mid = srt_[len(srt_) // 2]
        yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
        L = []
        w = L.append
        w(f"---\ntype: backtest\ntitle: 含み損を入れた下落率と、確定した損益だけの下落率\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage realized\n---\n")
        w("# 含み損を入れた最大下落率と、売って確定した損益だけの最大下落率\n")
        w("今のルール、2015年〜、乱数50通り。\n")
        w("- 含み損を入れた下落率: 毎日の引け値で「現金＋持っている株の時価」を計算し、それまでの最高から一番下がった割合（今までの表の最大下落率）。")
        w("- 確定した損益だけの下落率: 持っている株は買った額のまま数え、売って損益が確定したときだけ資金が増減するとした場合の、最高から一番下がった割合。"
          "損切りだけでなく、ルールの売り（50日線割れ・かぶせ線・大陰線など）で損が出た売買も含む。利益が出た売買は資金を増やす。\n")
        w("| | 中央値 | 50通りの中で一番悪い |")
        w("|---|---|---|")
        w(f"| 含み損を入れた最大下落率 | {pct(med('mtm'))} | {pct(max(r['mtm'] for r in rows))} |")
        w(f"| 確定した損益だけの最大下落率 | {pct(med('real'))} | {pct(max(r['real'] for r in rows))} |")
        d_ = lambda ij: f"{days[ij[0]]}〜{days[ij[1]]}"
        w(f"\n中央値の1通りで、一番大きく下がった期間: 含み損を入れると {d_(mid['w1'])}（{pct(mid['mtm'])}）、確定した損益だけだと {d_(mid['w2'])}（{pct(mid['real'])}）。\n")
        w("## 売買の内訳（50通りの中央値、11.7年の合計）\n")
        w(f"- 実際に買えた売買: {med('n'):.0f}回（年{med('n') / yrs:.0f}回）")
        w(f"- そのうち損で終わった売買: {med('loss'):.0f}回（年{med('loss') / yrs:.0f}回）")
        w(f"- そのうち損切り（買値の約15%下）: {med('stop'):.0f}回（年{med('stop') / yrs:.1f}回）")
        w(f"- 損で終わった売買の損の合計のうち、損切りの分: {pct(med('stop_amt') / med('loss_amt'), 0)}")
        w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
        open(OUTDIR + "含み損と確定した損益の下落率.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
        print("書き出し", file=sys.stderr)
        return
    if a.stage in ("robust", "earn"):
        return robust(a.stage, data, base, build, port, ev, CUR, CONF1, days, is_hi, oos_lo, sim, TREND, REV, safe)
    if a.stage == "dd":
        # 銘柄の直近1年（252取引日）の最大下落率（合図の日まで。後知恵なし）
        def dd1y(t):
            c = data[t["sym"]]["c"]
            i = t["i0"] - 1
            pk, mx = 0.0, 0.0
            for k in range(max(0, i - 251), i + 1):
                pk = max(pk, c[k])
                mx = max(mx, 1 - c[k] / pk)
            return mx
        for t in base:
            t["dd"] = dd1y(t)
        des = sorted(t["dd"] for t in base if data[t["sym"]]["date"][t["i0"]] <= is_hi)
        q = lambda p_: des[int(len(des) * p_)]        # 区切りは設計期間の合図だけで決める（後知恵なし）
        t70, t80, med = q(0.7), q(0.8), q(0.5)

        def with_(fn):
            saved = [(t, t["prio"], t.get("w")) for t in base]
            try:
                for t in base:
                    fn(t)
                return build()
            finally:
                for t, pr, w_ in saved:
                    t["prio"] = pr
                    if w_ is None:
                        t.pop("w", None)
                    else:
                        t["w"] = w_
        L = []
        w = L.append
        w(f"---\ntype: backtest\ntitle: 銘柄の下落率で見送る・優先する・額を変える\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage dd\n---\n")
        w("# 銘柄の直近1年の最大下落率で、見送る・優先する・額を変える\n")
        w("合図の日までの直近1年（252取引日）で、その銘柄が高値から一番下がった割合（最大下落率）を使う。区切りの値は設計期間（2015〜2021年）の合図だけで決めた"
          f"（中央値 {pct(med, 0)}、上位30%の境 {pct(t70, 0)}、上位20%の境 {pct(t80, 0)}）。土台は今のルール。判定は乱数3組（20通り・50通り×2）。\n")
        items = [
            (f"1. 下落率が上位20%（{pct(t80, 0)}以上）の合図を見送る", lambda: build(drop=lambda t: t["dd"] >= t80)),
            (f"1. 下落率が上位30%（{pct(t70, 0)}以上）の合図を見送る", lambda: build(drop=lambda t: t["dd"] >= t70)),
            ("1'. 押し目・急落の底だけ、上位20%を見送る", lambda: build(drop=lambda t: t["rule"] in REV and t["dd"] >= t80)),
            ("1'. 順張りだけ、上位20%を見送る", lambda: build(drop=lambda t: t["rule"] in TREND and t["dd"] >= t80)),
            ("2. 枠が足りない日は、下落率の小さい銘柄を先に買う", lambda: with_(lambda t: t.__setitem__("prio", t["dd"]))),
            ("2'. （比較）枠が足りない日は、下落率の大きい銘柄を先に買う", lambda: with_(lambda t: t.__setitem__("prio", -t["dd"]))),
            (f"3. 下落率が上位20%の銘柄は額を半分（12.5%）", lambda: with_(lambda t: t.__setitem__("w", 0.5 if t["dd"] >= t80 else 1.0))),
            (f"3. 下落率が上位30%の銘柄は額を3分の2（約17%）", lambda: with_(lambda t: t.__setitem__("w", 2 / 3 if t["dd"] >= t70 else 1.0))),
        ]
        screen_and_confirm("銘柄の下落率で見送る・優先する・額を変える", items, w)
        # 下落率ごとの1回の成績
        tr = build()
        by = {}
        for t0, t1 in zip(base, tr):
            b = "上位20%" if t0["dd"] >= t80 else "上位20〜30%" if t0["dd"] >= t70 else "中央値〜上位30%" if t0["dd"] >= med else "中央値より下"
            by.setdefault(b, []).append(t1["path"][t1["out"]] - 1)
        w("\n## 下落率ごとの1回の成績（全部の合図）\n")
        w("| 直近1年の最大下落率 | 件数 | 勝率 | 1回平均 | 15%以上の損の割合 |")
        w("|---|---|---|---|---|")
        for b in ("中央値より下", "中央値〜上位30%", "上位20〜30%", "上位20%"):
            r_ = by.get(b, [])
            if r_:
                w(f"| {b} | {len(r_)} | {pct(sum(1 for x in r_ if x > 0) / len(r_), 0)} | {pct(sum(r_) / len(r_), 2)} | {pct(sum(1 for x in r_ if x <= -0.15) / len(r_), 0)} |")
        w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
        open(OUTDIR + "銘柄の下落率で見送る・優先する.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
        print("書き出し", file=sys.stderr)
        return
    if a.stage in ("opt1", "opt2"):
        sim.b3x = b3_exit
        if not (a.keep_open and a.overlap):
            sys.exit("opt は --keep-open --overlap で動かす")
        return opt_stage(base, data, sim, days, ind, a.cache, int(a.stage[-1]))
    if a.stage == "audit":
        return audit_stage(base, data, sim, days, ind, a.cache, "fixed" if (a.keep_open and a.overlap) else "old")
    if a.stage == "sigcount":
        return sigcount_stage(base, data, days, a.watch87)
    if a.stage == "parity":
        fns = {"V": (ctx["v2o"], ctx["ok10"]), "C": (ctx["CR"](10), ctx["ok_rot"]), "M": (bm2.E_base(2.0), ctx["ok_rot"]), "B": (bs.O_method3, ctx["ok_rot"])}
        return parity_stage(base, data, days, a.recdir, fns, members)
    if a.stage == "shock":
        return shock_stage(base, data, sim, days, ind, members, a.cache, a.watch87)
    if a.stage == "ddsize":
        return ddsize_stage(base, data, sim, days, ind, a.cache)
    if a.stage == "crashstops":
        if a.watch87:   # 実際の運用（2026-10-05〜）の再現（2026-10-15 ユーザーの指示）
            return crashstops_stage(base, data, sim, days, ind, a.cache, lo="2026-09-21", hi=days[-1], out="今回の売買の再現（87銘柄）.md",
                                    note="。**監視銘柄を今の87銘柄に固定（`--watch87`）**して、実際の運用（2026-10-05に開始）と同じ期間を再現した。毎朝のツールが空き枠に使うテーマの外の銘柄は入っていない")
        return crashstops_stage(base, data, sim, days, ind, a.cache)
    if a.stage == "themedrop":
        return themedrop_stage(base, data, sim, days, ind, members, a.cache)
    if a.stage == "stopfreq":
        return stopfreq_stage(base, data, sim, days, ind, a.cache)
    if a.stage == "actual":
        return actual_stage(base, data, sim, port, days, ind, a.watch87, a.cache)
    if a.stage == "stopcheck":
        return stopcheck_stage(base, data, sim, port, days, a.cache)
    if a.stage == "replay":
        return replay_stage(base, data, build, ind, days)
    if a.stage == "halfadd":
        return halfadd_stage(base, data, build, port, days)
    if a.stage == "theme":
        return theme_stage(base, data, build, ind, days, a.cache)
    if a.stage == "ideas":
        return ideas_stage(cur_tr, base, data, build, ind, days, is_hi, oos_lo, ctx, G, from_gen, a.cache)
    if a.stage == "hotyear":
        return hotyear_stage(base, data, build, port, days)
    if a.stage == "hot":
        return hot_stage(base, data, build, ev, rec, days)
    if a.stage == "premium":
        return premium_stage(cur_tr, base, data, ind, days, is_hi, oos_lo)
    if a.stage == "swap":
        return swap_stage(cur_tr, base, data, build, ind, days, is_hi, oos_lo)
    if a.stage == "slope3":
        return slope3_stage(base, data, build, port, days)
    if a.stage == "slope2":
        return slope2_stage(base, data, build, port, ev, screen_and_confirm, days)
    if a.stage == "slope":
        return slope_stage(cur_tr, base, data, build, screen_and_confirm, is_hi)
    if a.stage == "prio":
        return prio_stage(build, screen_and_confirm)
    if a.stage == "recover":
        return recover_stage(cur_tr)
    if a.stage == "pullback":
        return pullback_stage(cur_tr, base, data, build, screen_and_confirm, rec, idx)
    if a.stage == "exits":
        return exits_stage(cur_tr)
    if a.stage == "pivot":
        return pivot_stage(cur_tr, base, data, build, screen_and_confirm)
    if a.stage == "rsi":
        return rsi_stage(cur_tr, base, data, build, ev, CUR, screen_and_confirm, TREND, REV)
    if a.stage == "stats":
        return rule_stats(cur_tr, days, port, ev, CUR, CONF1, is_hi, oos_lo)
    stages = ("sell", "combo", "half", "filter", "rule") if a.stage == "all" else (a.stage,)
    groups = (("順張り", TREND), ("逆張り", REV))
    sell_all = [(nm, f) for nm, f in OLD_SELLS] + [(nm, f) for nm, f in NEW_SELLS] + [(nm, weekly(nm)) for nm, _ in WEEKLY]
    new_names = {nm for nm, _ in NEW_SELLS} | {nm for nm, _ in WEEKLY}
    sell_res = {}
    for st in stages:
        L = []
        w = L.append
        title = {"sell": "売りの合図のやり直し", "combo": "売りの合図の組み合わせ", "half": "半分売りとかぶせ線の役割分担",
                 "filter": "買いの条件のやり直し", "rule": "まだ試していない買いのルール"}[st]
        w(f"---\ntype: backtest\ntitle: {title}\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage {st}\n---\n")
        w(f"# {title}（今の測り方でのやり直し）\n")
        w(__doc__.split("\n", 5)[5].strip() + "\n")
        if st in ("sell", "combo"):
            for gl, rules in groups:
                if gl not in sell_res:
                    items = [((("★" if nm in new_names else "") + nm), (lambda f=f, rules=rules: build(extra=(f,), extra_rules=rules)))
                             for nm, f in sell_all]
                    res, sure = screen_and_confirm(f"{gl}（{'・'.join(rules)}）に売りの合図を足す", items, w)
                    sell_res[gl] = res
                    if st == "sell":
                        continue
                ranked = sorted(sell_res[gl], key=lambda x: -min(x[1]["is"] - CUR[SCREEN]["is"], x[1]["oos"] - CUR[SCREEN]["oos"]))[:6]
                fmap = dict((("★" if nm in new_names else "") + nm, f) for nm, f in sell_all)
                items = []
                for (l1, _, _), (l2, _, _) in itertools.combinations(ranked, 2):
                    items.append((f"{l1} または {l2}", (lambda f1=fmap[l1], f2=fmap[l2], rules=rules: build(extra=(f1, f2), extra_rules=rules))))
                screen_and_confirm(f"{gl}: ふるいの上位6つの合図を2つずつ組み合わせる", items, w)
        if st == "half":
            items = [("半分売りをやめる（かぶせ線の全部売りだけ）", lambda: build(half=None)),
                     ("かぶせ線も半分売りにする（2つとも半分）", lambda: build(dc_half=True)),
                     ("反転の合図でも全部売る（2つとも全部）", lambda: build(extra=(xc.c1,), extra_rules=TREND, half=None)),
                     ("かぶせ線をやめる（半分売りだけ）", lambda: build(full_dc=False)),
                     ("半分売り・かぶせ線を逆張りにも当てる", lambda: build(extra=(xs.dark_cloud,), extra_rules=REV, half_rules=TREND + REV))]
            screen_and_confirm("半分売りとかぶせ線の役割分担", items, w)
        if st == "filter":
            pos_i = lambda t: t["i0"] - 1
            filt = [(nm, f) for nm, f in ef.FILTERS] + [("★" + nm, f) for nm, f in NEW_FILTERS]
            for gl, rules in (("全部", TREND + REV),) + groups:
                items = [(nm, (lambda f=f, rules=rules: build(drop=lambda t: t["rule"] in rules and not safe(f, data[t["sym"]], pos_i(t)))))
                         for nm, f in filt]
                screen_and_confirm(f"{gl}の買いの合図に条件を重ねる", items, w)
        if st == "rule":
            items = []
            for nm, e_, x_, mh in RULES:
                tr = from_gen(gen_trades(data, members, e_, x_, cb.START, end, ok=ctx["ok_rot"], fill="open", max_hold=mh, stop_pct=STOP), "N", prio=1)
                items.append((f"{nm}（{len(tr)}件）", (lambda tr=tr: build(add=tr))))
            screen_and_confirm("空き枠を埋める買いのルールを足す（今の4つのルールの候補が優先）", items, w)
        w("\n## 注意\n")
        w("- ★はこれまで試していなかった合図・条件。数値（出来高1.5倍、ATRの倍数、日数など）はClaudeが置いたもの。")
        w("- たくさんの形を試すと、偶然良く見える形が混ざる。乱数を変えた3組すべてで、設計・確認の両方の期間で上回った形だけを「確か」とした。")
        w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
        out = OUTDIR + f"やり直し_{title}.md"
        os.makedirs(OUTDIR, exist_ok=True)
        open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
        print(f"書き出し: {out}", file=sys.stderr)


_POS = {}


def swap_port(trs, seed, lo, hi, ind, days, prem=None, th=0.0, stats=None, curve=None, pick="gain", data=None):
    """port と同じ資金の計算に、乗り換えを足したもの。枠が埋まっている日に prem(t) の合図が出たら、含み益が th より大きい保有のうち
    含み益が一番大きいものを、その日の寄り付き（前日の終値で近似、片道の手数料込み）で売って、その合図を買う"""
    dd = [d for d in days if lo <= d <= hi]
    by_in = {}
    for t in trs:
        if lo <= t["in"] and t["out"] <= hi:
            by_in.setdefault(t["in"], []).append(t)
    rnd = random.Random(seed)
    cash, held, peak, mdd, eq = 1.0, [], 1.0, 0.0, 1.0
    for d in dd:
        still = []
        for h in held:
            h["vp"] = h["v"]
            v = h["t"]["path"].get(d)
            if v is not None:
                h["v"] = v
            if h["t"]["out"] == d:
                cash += h["size"] * h["v"]
            else:
                still.append(h)
        held = still
        eq = cash + sum(h["size"] * h["v"] for h in held)
        for t in sorted(by_in.get(d, []), key=lambda t: (t["prio"], rnd.random())):
            if any(h["t"]["sym"] == t["sym"] for h in held):
                continue
            if len(held) >= SLOTS:
                if not (prem and prem(t)):
                    continue
                # その日の寄り付きで買ったばかりの保有は売らない（2026-10-17 の点検で直した誤り: 同じ日の終値で含み益があるとみなして売り、
                # 同じお金でまた寄り付きに買うと、同じお金を1日に2回使うことになり、成績が大きく出すぎていた）
                if pick == "gain":   # 含み益が th より大きい保有のうち、一番大きいもの
                    gain = [h for h in held if h["in"] != d and h["vp"] / h["v0"] - 1 > th]
                    if not gain:
                        continue
                    h = max(gain, key=lambda h: h["vp"] / h["v0"])
                else:                # 含み損の保有のうち、一番損の大きいもの（弱っている保有を売る）
                    gain = [h for h in held if h["in"] != d and h["vp"] / h["v0"] - 1 < -th]
                    if not gain:
                        continue
                    h = min(gain, key=lambda h: h["vp"] / h["v0"])
                px_ = h["vp"]
                if data is not None:   # 実際の寄り付きの値段で売る（2026-10-16 の点検で追加。前日の終値で代用すると有利に出るおそれ）
                    s_ = data[h["t"]["sym"]]
                    k_ = _POS.setdefault(id(s_["date"]), {x: i for i, x in enumerate(s_["date"])}).get(d)
                    if k_ and s_["c"][k_ - 1]:
                        px_ = h["vp"] * s_["o"][k_] / s_["c"][k_ - 1]
                cash += h["size"] * px_ * (1 - COST)
                held.remove(h)
                if stats is not None:
                    stats.append(h["vp"] / h["v0"] - 1)
            if sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                continue
            size = min(eq / SLOTS * t.get("w", 1.0), cash)
            if size <= 0:
                break
            cash -= size
            v0 = t["path"].get(d, 1.0)
            if t["out"] == d:
                cash += size * v0
                continue
            held.append({"t": t, "size": size, "v": v0, "vp": v0, "v0": 1.0, "in": d})
        eq = cash + sum(h["size"] * h["v"] for h in held)
        peak = max(peak, eq)
        mdd = max(mdd, 1 - eq / peak)
        if curve is not None:
            curve.append(eq)
    yrs = (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25
    return eq ** (1 / yrs) - 1, mdd


def ideas_stage(cur_tr, base, data, build, ind, days, is_hi, oos_lo, ctx, G, from_gen, cache):
    """効率を上げる案（2026-10-10 ユーザーの指示）: ①待っている現金をQQQに置く ②QQQの短期の逆張り（待っている現金で）
    ③決算後のドリフト（空いた枠で買う新しいルール）。今の運用（50日線の傾きが小さい順・2倍ETF込み）を土台に、資金全体で比べる"""
    import json
    from backtest_lib import load_prices
    sma = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(sym, j):
        c = data[sym]["c"]
        return sma(c, j, 50) / sma(c, j - 20, 50) - 1 if j >= 70 else 0.0
    # ③ 決算後のドリフト: 決算の反応の日（決算日かその翌日）に、寄り付きが前日の終値より5%以上高く、陽線で、出来高が50日平均の2倍以上 → 翌日の寄り付きで買う。
    #    手じまいは引けで50日線割れ・損切り15%・最長40取引日
    earn = json.load(open(os.path.join(cache, "earnings.json"), encoding="utf-8"))
    edays = {sym: {x[0] for x in v} for sym, v in earn.items()}
    def E_pead(i, s):
        sym = s.get("_sym")
        ed = edays.get(sym)
        if not ed or i < 1:
            return None
        if s["date"][i] not in ed and s["date"][i - 1] not in ed:
            return None
        gap = s["o"][i] / s["c"][i - 1] - 1
        v50 = s["vol50"][i - 1] if s.get("vol50") else None
        if gap >= 0.05 and s["c"][i] >= s["o"][i] and v50 and s["v"][i] >= 2 * v50:
            return -gap
        return None
    for sym, s in data.items():
        s["_sym"] = sym
    pead = from_gen(G(E_pead, ctx["below50"], ctx["ok_rot"], STOP, 40), "E", prio=1)
    print("決算後のドリフトの合図", len(pead), file=sys.stderr)
    bmap = {(data[t["sym"]]["date"][t["i0"]], t["sym"], t["rule"]): t for t in base + pead}
    def prio(trs):
        out = []
        for t in trs:
            b = bmap.get((t["in"], t["sym"], t["rule"]))
            v = s50(t["sym"], b["i0"] - 1) if b else 0.0
            out.append({**t, "prio": (1 if t["rule"] == "E" else 0, v)})
        return out
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {u: -x["drag"] for u, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {u for u, d in drag.items() if d < 0.15}
    def to2x(trs):
        out = []
        for t in trs:
            if t["sym"] not in HAS:
                out.append(t)
                continue
            fee = drag[t["sym"]] / 252
            e, prev, pv = 1 - COST, 1 - COST, {}
            for d in sorted(t["path"]):
                g_ = t["path"][d]
                e = max(0.0, e * (1 + 2 * (g_ / prev - 1)) * (1 - fee))
                prev = g_
                pv[d] = e
            out.append({**t, "path": pv})
        return out
    tool = to2x(prio(build()))
    tool_e = to2x(prio(build(add=pead)))
    # QQQの日ごとの値動き（配当込み）と、短期の逆張りの合図（引けで RSI(2)≦10 かつ 200日線より上 → 翌日から持つ、引けで5日線より上になったら翌日から持たない）
    q = load_prices(cache, "QQQ")
    qc, qd = q["c"], q["date"]
    qret = {qd[k]: qc[k] / qc[k - 1] - 1 for k in range(1, len(qc))}
    r2 = rsi_wilder(qc, 2)
    hold, on = {}, False
    for k in range(200, len(qc) - 1):
        if not on and r2[k] is not None and r2[k] <= 10 and qc[k] > sma(qc, k, 200):
            on = True
        elif on and qc[k] > sma(qc, k, 5):
            on = False
        hold[qd[k + 1]] = on
    mr_days = sum(1 for d in days if hold.get(d))
    def ret_q(lev, only_signal):
        r = {}
        for d in days:
            x = qret.get(d, 0.0)
            if only_signal and not hold.get(d):
                x = 0.0
            r[d] = (lev * x - (0.0095 / 252 if lev == 2 else 0.0)) if (not only_signal or hold.get(d)) else 0.0
        return r
    R_qqq, R_mr, R_mr2 = ret_q(1, False), ret_q(1, True), ret_q(2, True)
    def sim(trs, seed, lo, hi, cret=None):
        dd = [d for d in days if lo <= d <= hi]
        by_in = {}
        for t in trs:
            if lo <= t["in"] and t["out"] <= hi:
                by_in.setdefault(t["in"], []).append(t)
        rnd = random.Random(seed)
        cash, held, peak, mdd, eq = 1.0, [], 1.0, 0.0, 1.0
        for d in dd:
            if cret:
                cash *= 1 + cret.get(d, 0.0)
            still = []
            for h in held:
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                else:
                    still.append(h)
            held = still
            eq = cash + sum(h["size"] * h["v"] for h in held)
            for t in sorted(by_in.get(d, []), key=lambda t: (t["prio"], rnd.random())):
                if any(h["t"]["sym"] == t["sym"] for h in held):
                    continue
                if len(held) >= SLOTS:
                    break
                if sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                    continue
                size = min(eq / SLOTS, cash)
                if size <= 0:
                    break
                cash -= size
                v0 = t["path"].get(d, 1.0)
                if t["out"] == d:
                    cash += size * v0
                    continue
                held.append({"t": t, "size": size, "v": v0})
            eq = cash + sum(h["size"] * h["v"] for h in held)
            peak = max(peak, eq)
            mdd = max(mdd, 1 - eq / peak)
        yrs = (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25
        return eq ** (1 / yrs) - 1, mdd
    forms = [("新分析ツールだけ（待っている現金は現金のまま＝今）", tool, None),
             ("① 待っている現金をQQQに置く", tool, R_qqq),
             ("② 待っている現金で、QQQの短期の逆張り（合図のときだけQQQ）", tool, R_mr),
             ("② 同じ・2倍（QLD相当）", tool, R_mr2),
             ("③ 決算後のドリフトを、空いた枠で買う新しいルールとして足す", tool_e, None),
             ("③＋① 決算後のドリフト＋待っている現金をQQQ", tool_e, R_qqq),
             ("③＋② 決算後のドリフト＋QQQの短期の逆張り", tool_e, R_mr)]
    med = lambda xs: sorted(xs)[len(xs) // 2]
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 効率を上げる案（QQQ・指数の逆張り・決算後のドリフト）\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage ideas\n---\n")
    w("# 効率を上げる案: ①待っている現金をQQQ ②QQQの短期の逆張り ③決算後のドリフト\n")
    w("2026-10-10、ユーザーの指示。土台は今の運用（新分析ツール、同じ日の候補は50日線の傾きが小さい順、目減り年15%未満の2倍ETFがある銘柄は2倍ETF、4銘柄・1銘柄25%）。"
      "後知恵なしの監視銘柄、2015年〜、片道0.1%込み、**税は引かない**（恩株ツールの記録は税引き後なので数字を直接は比べない）。乱数50通り×2組の中央値。\n")
    w(f"- ② QQQの短期の逆張り: 引けで RSI(2)≦10 かつ 200日線より上なら翌日から持ち、引けで5日線より上になったら翌日から持たない（コナーズの形）。持つ日は{mr_days}日（全体の{mr_days / len(days) * 100:.0f}%）。")
    pe = [t["path"][t["out"]] - 1 for t in build(add=pead) if t["rule"] == "E"]
    if pe:
        w(f"- ③ 決算後のドリフト: 決算の反応の日に寄り付きが+5%以上の窓・陽線・出来高2倍 → 翌日の寄り付きで買う。手じまいは引けで50日線割れ・損切り15%・最長40取引日。"
          f"合図 {len(pe)}回（年{len(pe) / 11.7:.0f}回）、勝率 {pct(sum(1 for x in pe if x > 0) / len(pe), 0)}、1回平均 {pct(sum(pe) / len(pe), 2)}（株、1回ごと）。今の4つのルールの候補より後に買う（空いた枠だけ）。")
    w("")
    w("| 形 | 1組目 年率 | 最大下落率（含み損込み） | 2015〜2021年 | 2022年〜 | 2組目 年率 | 最大下落率 | 2015〜2021年 | 2022年〜 |")
    w("|---|---|---|---|---|---|---|---|---|")
    for nm, trs, cr in forms:
        cells = []
        for s0 in (5000, 7300):
            a_, m_, i_, o_ = [], [], [], []
            for k in range(50):
                g, m = sim(trs, s0 + k, days[0], days[-1], cr)
                a_.append(g); m_.append(m)
                i_.append(sim(trs, s0 + k, days[0], is_hi, cr)[0])
                o_.append(sim(trs, s0 + k, oos_lo, days[-1], cr)[0])
            cells += [pct(med(a_)), pct(med(m_)), pct(med(i_)), pct(med(o_))]
        w(f"| {nm} | " + " | ".join(cells) + " |")
        print(nm, cells, file=sys.stderr)
    w("\n- QQQの売買のコストと、QQQを売って株を買うときのずれは入れていない（毎日の値動きをそのまま現金に掛けた近似）。2倍（QLD相当）は2倍の値動きから年0.95%の経費を引いた。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "効率を上げる案_QQQ・指数の逆張り・決算後のドリフト.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def hotyear_stage(base, data, build, port, days):
    """過熱した順張りの合図を見送る形の、年ごとの成績（2026-10-10 ユーザーの指示）。乱数50通り（5000〜5049）の中央値"""
    sma = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    rsis = {}
    def hot(t):
        s, j = data[t["sym"]], t["i0"] - 1
        if t["sym"] not in rsis:
            rsis[t["sym"]] = rsi_wilder(s["c"], 14)
        r = rsis[t["sym"]][j]
        return t["rule"] in ("V", "M") and s["bb_up"][j] is not None and s["c"][j] > s["bb_up"][j] and r is not None and r > 70
    def s50(sym, j):
        c = data[sym]["c"]
        return sma(c, j, 50) / sma(c, j - 20, 50) - 1 if j >= 70 else 0.0
    bmap = {(data[t["sym"]]["date"][t["i0"]], t["sym"], t["rule"]): t for t in base}
    prio = lambda trs: [{**t, "prio": s50(t["sym"], bmap[(t["in"], t["sym"], t["rule"])]["i0"] - 1)} for t in trs]
    hot_ids = {id(t) for t in base if hot(t)}
    forms = [("今のルール", prio(build())), ("過熱した合図は見送る", prio(build(drop=lambda t: id(t) in hot_ids)))]
    yrs = sorted({d[:4] for d in days})
    med = lambda xs: sorted(xs)[len(xs) // 2]
    rows = {}
    for nm, trs in forms:
        per = {y: [] for y in yrs}
        for k in range(50):
            curve = []
            port(trs, 5000 + k, days[0], days[-1], curve=curve)
            ends = {}
            for d, e in zip(days, curve):
                ends[d[:4]] = e
            prev = 1.0
            for y in yrs:
                if y in ends:
                    per[y].append(ends[y] / prev - 1)
                    prev = ends[y]
        rows[nm] = {y: med(v) for y, v in per.items() if v}
    nh = {y: sum(1 for t in base if id(t) in hot_ids and data[t["sym"]]["date"][t["i0"]][:4] == y) for y in yrs}
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 過熱した順張りの合図を見送る形の年ごとの成績\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage hotyear\n---\n")
    w("# 過熱した順張りの合図（+2σより上かつRSI(14)>70）を見送る形の、年ごとの成績\n")
    w("今のルール（同じ日の候補は50日線の傾きが小さい順）と比べる。株だけ、4銘柄・1銘柄25%、乱数50通りの中央値。2026年は10月まで。\n")
    w("| 年 | 今のルール | 過熱した合図は見送る | 差 | 過熱した合図の数 |")
    w("|---|---|---|---|---|")
    better = 0
    for y in yrs:
        a, b = rows["今のルール"].get(y), rows["過熱した合図は見送る"].get(y)
        if a is None or b is None:
            continue
        better += b > a
        w(f"| {y} | {pct(a, 0)} | {pct(b, 0)} | {(b - a) * 100:+.0f}ポイント | {nh[y]} |")
    w(f"\n- 見送る方が良かった年: {better} / {len(yrs)}")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "過熱した順張りの合図を見送る形の年ごとの成績.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def hot_stage(base, data, build, ev, rec, days):
    """順張り（新高値V2・ミネルヴィニ）で、合図の日に終値が+2σより上かつRSI(14)が70超え（過熱）のとき、見送る・数日待つ・中心線まで待つ（2026-10-10 ユーザーの指示）。
    比べる元は今のルール（同じ日の候補は50日線の傾きが小さい順）"""
    sma = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    rsis = {}
    def rsi14(sym, j):
        if sym not in rsis:
            rsis[sym] = rsi_wilder(data[sym]["c"], 14)
        return rsis[sym][j]
    def s50(sym, j):
        c = data[sym]["c"]
        return sma(c, j, 50) / sma(c, j - 20, 50) - 1 if j >= 70 else 0.0
    def hot(t):
        s, j = data[t["sym"]], t["i0"] - 1
        r = rsi14(t["sym"], j)
        return t["rule"] in ("V", "M") and s["bb_up"][j] is not None and s["c"][j] > s["bb_up"][j] and r is not None and r > 70
    def exit_from(s, k, px):
        c, floor = s["c"], px * (1 - STOP)
        for jj in range(k, len(c) - 1):
            if c[jj] <= floor or (s["ma50"][jj] is not None and c[jj] < s["ma50"][jj]):
                return jj + 1
        return None
    hots = [t for t in base if hot(t)]
    def delayed(n):
        out = []
        for t in hots:
            s, sym, i0 = data[t["sym"]], t["sym"], t["i0"]
            k = i0 + n
            if k >= len(s["c"]) - 1:
                continue
            j = i0 - 1
            lvl = max(s["c"][max(0, j - 20):j])   # 抜けた水準（合図の日の直前20日の最高値（終値））
            if s["c"][k - 1] < lvl:              # 待つ間にこの水準より下に戻ったら見送る
                continue
            px = s["o"][k]
            x = exit_from(s, k, px)
            if x:
                out.append({**rec(sym, k, x, px, s["o"][x], t["rule"]), "prio": s50(sym, j), "add": True})
        return out
    def to_mid(days_):
        out = []
        for t in hots:
            s, sym, i0 = data[t["sym"]], t["sym"], t["i0"]
            k = next((k for k in range(i0, min(len(s["c"]) - 1, i0 + days_)) if s["bb_mid"][k - 1] and s["l"][k] <= s["bb_mid"][k - 1]), None)
            if k is None:
                continue
            px = min(s["o"][k], s["bb_mid"][k - 1])
            x = exit_from(s, k, px)
            if x:
                out.append({**rec(sym, k, x, px, s["o"][x], t["rule"]), "prio": s50(sym, i0 - 1), "add": True})
        return out
    bmap = {(data[t["sym"]]["date"][t["i0"]], t["sym"], t["rule"]): t for t in base}
    def prio(trs):
        out = []
        for t in trs:
            b = bmap.get((t["in"], t["sym"], t["rule"]))
            out.append({**t, "prio": s50(t["sym"], b["i0"] - 1)} if b and not t.get("add") else t)
        return out
    hot_ids = {id(t) for t in hots}
    drop_hot = lambda t: id(t) in hot_ids
    forms = [("今のルール（50日線の傾きが小さい順）", lambda: prio(build()))]
    forms.append(("1. 過熱した合図は見送る", lambda: prio(build(drop=drop_hot))))
    for n in (1, 2, 3):
        forms.append((f"2. 過熱した合図は{n}日待ち、抜けた水準より上なら{n}日後の寄り付きで買う", (lambda n=n: prio(build(drop=drop_hot, add=delayed(n))))))
    for d_ in (5, 10):
        forms.append((f"3. 過熱した合図は、{d_}日以内に20日線（バンドの中心）まで下がったら指値で買う", (lambda d_=d_: prio(build(drop=drop_hot, add=to_mid(d_))))))
    L = []
    w = L.append
    nV = sum(1 for t in hots if t["rule"] == "V"); nM = len(hots) - nV
    allT = sum(1 for t in base if t["rule"] in ("V", "M"))
    w(f"---\ntype: backtest\ntitle: 過熱した順張りの合図を見送る・待つ\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage hot\n---\n")
    w("# 順張りの合図が過熱している（+2σより上かつRSI(14)が70超え）とき、見送る・数日待つ・中心線まで待つ\n")
    w(f"2026-10-10、ユーザーの指示（保有4銘柄がどれも+2σ付近で買い、2つは20日線まで下げたことから）。過熱した合図: 合図の日の終値がボリンジャーの+2σより上、かつRSI(14)が70超え。"
      f"順張りの合図{allT}件のうち{len(hots)}件（新高値V2 {nV}件・ミネルヴィニ {nM}件）。押し目・急落の底はそのまま。"
      "比べる元は今のルール（同じ日の候補は50日線の傾きが小さい順）。後知恵なしの監視銘柄、2015年〜、4銘柄・1銘柄25%、株だけ、片道0.1%込み。乱数20通り・50通り×2組の中央値。\n")
    sets = ((1000, 20), (5000, 50), (7300, 50))
    res = {}
    for nm, fn in forms:
        trs = fn()
        res[nm] = [ev(trs, sd) for sd in sets]
        print(nm, [round(e["all"], 3) for e in res[nm]], file=sys.stderr)
    b0 = res[forms[0][0]]
    w("| 形 | 年率（3組） | 最大下落率（組2） | 2015〜2021年（3組） | 2022年〜（3組） | 3組とも両方の期間で今のルールを上回ったか |")
    w("|---|---|---|---|---|---|")
    for nm, _ in forms:
        r = res[nm]
        ok = all(r[k]["is"] > b0[k]["is"] and r[k]["oos"] > b0[k]["oos"] for k in range(3)) if nm != forms[0][0] else None
        w(f"| {nm} | {'／'.join(pct(e['all']) for e in r)} | {pct(r[1]['mdd'])} | {'／'.join(pct(e['is']) for e in r)} | {'／'.join(pct(e['oos']) for e in r)} | {'—' if ok is None else ('**確か**' if ok else 'いいえ')} |")
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "過熱した順張りの合図を見送る・待つ.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def side_sim(trs, lo, hi, days, slots, cap=None, tool_curve=None, tool_cap=1.0, rate=0.0):
    """良い合図だけを買う別の枠。cap があれば、その現金で同時に slots 銘柄まで（1銘柄＝その枠の時価÷slots）。
    cap が None なら信用取引: 全体（ツール＋この枠の損益）の時価÷4 を借りて買い、年 rate の金利を日割りで払う。日ごとの価値（損益の累計）を返す"""
    dd = [d for d in days if lo <= d <= hi]
    by_in = {}
    for t in trs:
        if lo <= t["in"] and t["out"] <= hi:
            by_in.setdefault(t["in"], []).append(t)
    cash = cap if cap is not None else 0.0
    held, out = [], []
    for k, d in enumerate(dd):
        still = []
        for h in held:
            v = h["t"]["path"].get(d)
            if v is not None:
                h["v"] = v
            if cap is None:
                cash -= h["size"] * rate / 252
            if h["t"]["out"] == d:
                cash += h["size"] * (h["v"] - (0 if cap is not None else 1))
            else:
                still.append(h)
        held = still
        for t in sorted(by_in.get(d, []), key=lambda t: t["prio"]):
            if len(held) >= slots or any(h["t"]["sym"] == t["sym"] for h in held):
                continue
            if cap is not None:
                eq = cash + sum(h["size"] * h["v"] for h in held)
                size = min(eq / slots, cash)
                if size <= 0:
                    break
                cash -= size
            else:
                tot = tool_cap * tool_curve[k] + cash + sum(h["size"] * (h["v"] - 1) for h in held)
                size = tot / 4
            v0 = t["path"].get(d, 1.0)
            if t["out"] == d:
                cash += size * (v0 - (0 if cap is not None else 1))
                continue
            held.append({"t": t, "size": size, "v": v0})
        out.append(cash + sum(h["size"] * (h["v"] - (0 if cap is not None else 1)) for h in held))
    return out


def premium_stage(cur_tr, base, data, ind, days, is_hi, oos_lo):
    """良い合図（急落の底のうち50日線の傾きが小さい20%）をうまく使う案1〜4と、余剰の現金を全部ツールに入れる形を、同じ資金（18,000ドル＝1.5）で比べる（2026-10-10 ユーザーの指示）"""
    import json
    sma = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma(c, j, 50) / sma(c, j - 20, 50) - 1 if j >= 70 else 0.0
    bmap = {(data[t["sym"]]["date"][t["i0"]], t["sym"], t["rule"]): t for t in base}
    B = lambda t: bmap[(t["in"], t["sym"], t["rule"])]
    trs = [{**t, "prio": s50(B(t))} for t in cur_tr]
    cs = sorted(t["prio"] for t in trs if t["rule"] == "C" and t["in"] <= is_hi)
    c20 = cs[len(cs) // 5]   # 境目は設計期間（2015〜2021年）の急落の底の下位20%
    prem = lambda t: t["rule"] == "C" and t["prio"] <= c20
    ptrs = [t for t in trs if prem(t)]
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {u: -x["drag"] for u, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {u for u, d in drag.items() if d < 0.15}
    def to2x(xs, only=None):
        out = []
        for t in xs:
            if t["sym"] not in HAS or (only and not only(t)):
                out.append(t)
                continue
            fee = drag[t["sym"]] / 252
            e, prev, pv = 1 - COST, 1 - COST, {}
            for d in sorted(t["path"]):
                g_ = t["path"][d]
                e = max(0.0, e * (1 + 2 * (g_ / prev - 1)) * (1 - fee))
                prev = g_
                pv[d] = e
            out.append({**t, "path": pv})
        return out
    trs2, ptrs2 = to2x(trs), to2x(ptrs)
    TOT = 1.5   # 18,000ドル（ツール12,000ドル＝1.0＋余剰6,000ドル＝0.5）
    RATE = 0.07  # 信用取引の金利（年。仮定）
    def total(seed, lo, hi, form, etf):
        dd = [d for d in days if lo <= d <= hi]
        tt = trs2 if etf else trs
        pt = ptrs2 if (etf or form == "1x2") else ptrs
        tc = []
        if form == "all":         # 全部（1.5）をツールに
            swap_port(tt, seed, lo, hi, ind, days, curve=tc)
            tot = [TOT * x for x in tc]
        elif form == "big":       # 全部ツール、良い合図だけ1銘柄の金額を1.5倍
            swap_port([{**t, "w": 1.5} if prem(t) else t for t in tt], seed, lo, hi, ind, days, curve=tc)
            tot = [TOT * x for x in tc]
        elif form == "swaploss":  # 全部ツール、枠が埋まっていれば含み損が一番大きい保有を売って乗り換える
            swap_port(tt, seed, lo, hi, ind, days, prem=prem, th=0.0, curve=tc, pick="loss")
            tot = [TOT * x for x in tc]
        elif form == "margin":    # 全部ツール、良い合図は信用取引で別に買う
            swap_port(tt, seed, lo, hi, ind, days, curve=tc)
            side = side_sim(pt, lo, hi, days, 1, None, tc, TOT, RATE)
            tot = [TOT * x + y for x, y in zip(tc, side)]
        else:                     # ツールは1.0、余剰の0.5は idle（何もしない）か、良い合図専用の枠
            swap_port(tt, seed, lo, hi, ind, days, curve=tc)
            side = [0.5] * len(dd) if form == "idle" else side_sim(pt, lo, hi, days, 2, 0.5)
            tot = [x + y for x, y in zip(tc, side)]
        yrs = (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25
        pk, m = 0.0, 0.0
        for x in tot:
            pk = max(pk, x)
            m = max(m, 1 - x / pk)
        return (tot[-1] / TOT) ** (1 / yrs) - 1, m
    forms = [("余剰の6,000ドルは現金のまま（今の形）", "idle"),
             ("全部（18,000ドル）をツールに入れる", "all"),
             ("案1: 余剰の6,000ドルを良い合図専用の枠に（同時に2銘柄、株）", "side"),
             ("案1＋2: 専用の枠を2倍ETFで（2倍ETFがある銘柄）", "1x2"),
             ("案2: 全部ツールに入れ、良い合図だけ1銘柄の金額を1.5倍", "big"),
             ("案3: 全部ツールに入れ、良い合図は信用取引で別に買う（金利 年7%と仮定）", "margin"),
             ("案4: 全部ツールに入れ、枠が埋まっていれば含み損が一番大きい保有を売って乗り換える", "swaploss")]
    med = lambda xs: sorted(xs)[len(xs) // 2]
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 良い合図をうまく使う案と余剰の現金\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage premium\n---\n")
    w("# 良い合図（急落の底のうち50日線の傾きが小さい20%）をうまく使う案と、余剰の現金の使い方\n")
    w(f"2026-10-10、ユーザーの指示。資金は全部で18,000ドル（ツール12,000ドル＋余剰6,000ドル）として、資金全体の年率・最大下落率（含み損込み）で比べる。"
      f"良い合図の境目は、設計期間の急落の底の合図のうち50日線の傾きの下位20%（{pct(c20, 1)}以下）。年に約{len(ptrs) / 11.7:.0f}回。"
      "ツールは今のルール（同じ日の候補は50日線の傾きが小さい順、4銘柄・1銘柄25%）。後知恵なしの監視銘柄、2015年〜、片道0.1%込み。乱数50通り×2組の中央値。\n")
    for etf in (False, True):
        w(f"## {'2倍ETF込み（今の運用）' if etf else '株だけ'}\n")
        w("| 形 | 1組目 年率 | 最大下落率 | 2015〜2021年 | 2022年〜 | 2組目 年率 | 最大下落率 | 2015〜2021年 | 2022年〜 |")
        w("|---|---|---|---|---|---|---|---|---|")
        for nm, fm in forms:
            if etf and fm == "1x2":
                continue
            cells = []
            for s0 in (5000, 7300):
                a_, m_, i_, o_ = [], [], [], []
                for k in range(50):
                    g, m = total(s0 + k, days[0], days[-1], fm, etf)
                    a_.append(g); m_.append(m)
                    i_.append(total(s0 + k, days[0], is_hi, fm, etf)[0])
                    o_.append(total(s0 + k, oos_lo, days[-1], fm, etf)[0])
                cells += [pct(med(a_)), pct(med(m_)), pct(med(i_)), pct(med(o_))]
            w(f"| {nm} | " + " | ".join(cells) + " |")
            print(nm, etf, cells, file=sys.stderr)
        w("")
    w("- 案1の専用の枠: 余剰の6,000ドルで同時に2銘柄まで（1銘柄＝その枠の時価÷2）。良い合図は年に十数回で、保有は4取引日ほどなので、ほとんどの日は現金。")
    w("- 案3の信用取引: 全体の時価÷4 を借りて買い、金利は年7%を日割りで払うと仮定（ムームー証券の実際の金利は要確認）。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "良い合図をうまく使う案と余剰の現金.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def swap_stage(cur_tr, base, data, build, ind, days, is_hi, oos_lo):
    """出る回数は少ないが勝率が高く下落が小さい合図が出たら、含み益の保有を利確して乗り換えるか（2026-10-10 ユーザーの指示）"""
    sma = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma(c, j, 50) / sma(c, j - 20, 50) - 1 if j >= 70 else 0.0
    bmap = {(data[t["sym"]]["date"][t["i0"]], t["sym"], t["rule"]): t for t in base}
    B = lambda t: bmap[(t["in"], t["sym"], t["rule"])]
    rs = lambda t: data[t["sym"]]["rs"][B(t)["i0"] - 1] or 0
    yrs = 11.7
    groups = {
        "新高値V2（全部）": lambda t: t["rule"] == "V",
        "ミネルヴィニ（全部）": lambda t: t["rule"] == "M",
        "押し目（全部）": lambda t: t["rule"] == "B",
        "押し目・RS≧80": lambda t: t["rule"] == "B" and rs(t) >= 80,
        "押し目・RS≧90": lambda t: t["rule"] == "B" and rs(t) >= 90,
        "急落の底（全部）": lambda t: t["rule"] == "C",
        "急落の底・RS≧80": lambda t: t["rule"] == "C" and rs(t) >= 80,
        "急落の底・50日線の傾きが小さい20%": None,
    }
    cs = sorted(s50(B(t)) for t in cur_tr if t["rule"] == "C")
    c20 = cs[len(cs) // 5]
    groups["急落の底・50日線の傾きが小さい20%"] = lambda t: t["rule"] == "C" and s50(B(t)) <= c20
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 良い合図が出たら含み益の保有を利確して乗り換える\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage swap\n---\n")
    w("# 出る回数は少ないが勝率が高く下落が小さい合図が出たら、含み益の保有を利確して乗り換えるか\n")
    w("2026-10-10、ユーザーの指示。後知恵なしの監視銘柄、2015年〜、今のルール（同じ日の候補は50日線の傾きが小さい順）、4銘柄・1銘柄25%、株だけ、片道0.1%込み。\n")
    w("## 1. 合図の種類ごとの成績（全部の合図、1回ごと）\n")
    w("「保有中の一番深い下げ」は、買ってから売るまでの終値で一番下がった割合の平均。\n")
    w("| 合図 | 回数（年あたり） | 勝率 | 1回平均 | 保有中の一番深い下げ（平均） | 1回の最悪 | 保有日数（中央値、取引日） |")
    w("|---|---|---|---|---|---|---|")
    for nm, f in groups.items():
        ts = [t for t in cur_tr if f(t)]
        if not ts:
            continue
        r = [t["path"][t["out"]] - 1 for t in ts]
        mae = [min(v for d, v in t["path"].items() if d <= t["out"]) - 1 for t in ts]
        hold = sorted(len([d for d in t["path"] if d <= t["out"]]) for t in ts)
        w(f"| {nm} | {len(ts)}（年{len(ts) / yrs:.0f}回） | {pct(sum(1 for x in r if x > 0) / len(r), 0)} | {pct(sum(r) / len(r), 2)} | {pct(sum(mae) / len(mae), 1)} | {pct(min(r), 0)} | {hold[len(hold) // 2]}日 |")
    trs = [{**t, "prio": s50(B(t))} for t in cur_tr]
    if os.environ.get("SWAP_DUMP"):   # 別の計算で確かめるための書き出し（2026-10-16）
        import pickle
        syms = {t["sym"] for t in trs}
        pickle.dump({"trs": trs, "days": days, "ind": ind, "is_hi": is_hi, "oos_lo": oos_lo, "c20": c20,
                     "px": {s_: {"date": data[s_]["date"], "o": data[s_]["o"], "c": data[s_]["c"], "rs": data[s_]["rs"]} for s_ in syms},
                     "s50": {(t["in"], t["sym"], t["rule"]): s50(B(t)) for t in trs}},
                    open(os.environ["SWAP_DUMP"], "wb"))
        print("書き出し", os.environ["SWAP_DUMP"], file=sys.stderr)
        return
    w("\n## 2. 乗り換えを資金全体で試す（今のルールと比べる）\n")
    w("枠（4つ）が埋まっている日に、下の合図が出たら、含み益（前日の終値で、買値から）が条件を超える保有のうち一番大きいものを、その日の寄り付きで売り、その合図を買う。"
      "乗り換えの合図が出なければ今のルールと同じ。乱数50通り×2組の中央値。\n")
    w("| 乗り換える合図 | 利確する保有の条件 | 1組目 年率 | 最大下落率 | 設計 | 確認 | 2組目 年率 | 最大下落率 | 設計 | 確認 | 乗り換えの回数（年あたり）・売った保有の含み益の平均 |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    med = lambda xs: sorted(xs)[len(xs) // 2]
    def run(prem, th):
        out = []
        for s0 in (5000, 7300):
            a_, m_, i_, o_ = [], [], [], []
            st = []
            for k in range(50):
                g, m = swap_port(trs, s0 + k, days[0], days[-1], ind, days, prem, th, st if s0 == 5000 else None)
                a_.append(g); m_.append(m)
                i_.append(swap_port(trs, s0 + k, days[0], is_hi, ind, days, prem, th)[0])
                o_.append(swap_port(trs, s0 + k, oos_lo, days[-1], ind, days, prem, th)[0])
            out.append((med(a_), med(m_), med(i_), med(o_), st))
        return out
    base_r = run(None, 0)
    def row(nm, cond, r):
        st = r[0][4]
        n = f"年{len(st) / 50 / yrs:.1f}回・{pct(sum(st) / len(st), 1)}" if st else "—"
        w(f"| {nm} | {cond} | {pct(r[0][0])} | {pct(r[0][1])} | {pct(r[0][2])} | {pct(r[0][3])} | {pct(r[1][0])} | {pct(r[1][1])} | {pct(r[1][2])} | {pct(r[1][3])} | {n} |")
    row("（乗り換えなし＝今のルール）", "—", base_r)
    for nm in ("急落の底（全部）", "急落の底・RS≧80", "急落の底・50日線の傾きが小さい20%", "押し目・RS≧90", "押し目・RS≧80"):
        for th in (0.0, 0.10):
            row(nm, f"含み益 {'+' + str(int(th * 100)) + '%超' if th else 'プラス'}", run(groups[nm], th))
    w("\n## 3. 売る保有を、実際の寄り付きの値段で売る形（2026-10-16 の点検で追加）\n")
    w("2. は売る保有の値段を前日の終値で代用していた。実際の注文は翌朝の寄り付きなので、その日の寄り付きの値段で売る形で計算し直した。\n")
    w("| 乗り換える合図 | 利確する保有の条件 | 1組目 年率 | 最大下落率 | 設計 | 確認 | 2組目 年率 | 最大下落率 | 設計 | 確認 | 乗り換えの回数（年あたり）・売った保有の含み益の平均 |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    def run_o(prem, th):
        out = []
        for s0 in (5000, 7300):
            a_, m_, i_, o_ = [], [], [], []
            st = []
            for k in range(50):
                g, m = swap_port(trs, s0 + k, days[0], days[-1], ind, days, prem, th, st if s0 == 5000 else None, data=data)
                a_.append(g); m_.append(m)
                i_.append(swap_port(trs, s0 + k, days[0], is_hi, ind, days, prem, th, data=data)[0])
                o_.append(swap_port(trs, s0 + k, oos_lo, days[-1], ind, days, prem, th, data=data)[0])
            out.append((med(a_), med(m_), med(i_), med(o_), st))
        return out
    row("（乗り換えなし＝今のルール）", "—", base_r)
    for nm in ("急落の底（全部）", "急落の底・RS≧80", "急落の底・50日線の傾きが小さい20%", "押し目・RS≧90", "押し目・RS≧80"):
        for th in (0.0, 0.10):
            row(nm, f"含み益 {'+' + str(int(th * 100)) + '%超' if th else 'プラス'}（寄り付きで売る）", run_o(groups[nm], th))
    w("\n- 「設計」は2015〜2021年、「確認」は2022年〜。採用の目安は、今のルールより両方の期間で上回ること（2組とも）。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "良い合図が出たら含み益の保有を利確して乗り換える.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def slope3_stage(base, data, build, port, days):
    """50日線の傾きが小さい順に買う形の、確定した損益だけの最大下落率（株だけ・2倍ETF込み）。2026-10-09 ユーザーの指示"""
    import json
    sma = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma(c, j, 50) / sma(c, j - 20, 50) - 1 if j >= 70 else 0.0
    bmap = {(data[t["sym"]]["date"][t["i0"]], t["sym"], t["rule"]): t for t in base}
    REV = ("B", "C")
    def with_prio(trs, key):
        return [{**t, "prio": key(bmap[(t["in"], t["sym"], t["rule"])])} for t in trs]
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {u: -x["drag"] for u, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {u for u, d in drag.items() if d < 0.15}
    def to2x(trs):
        out = []
        for t in trs:
            if t["sym"] not in HAS:
                out.append(t)
                continue
            fee = drag[t["sym"]] / 252
            e, prev, pv = 1 - COST, 1 - COST, {}
            for d in sorted(t["path"]):
                g_ = t["path"][d]
                e = max(0.0, e * (1 + 2 * (g_ / prev - 1)) * (1 - fee))
                prev = g_
                pv[d] = e
            out.append({**t, "path": pv})
        return out
    forms = [("今のルール（ランダムな順）", lambda: build()),
             ("50日線の傾きが小さい順", lambda: with_prio(build(), s50)),
             ("押し目・急落の底を先に傾きが小さい順、順張りは後に傾きが大きい順（ユーザー案）",
              lambda: with_prio(build(), lambda b: (0, s50(b)) if b["rule"] in REV else (1, -s50(b))))]
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 50日線の傾きが小さい順の確定した損益の下落率\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage slope3\n---\n")
    w("# 50日線の傾きが小さい順に買う形の、確定した損益だけの最大下落率\n")
    w("確定した損益だけの下落率: 持っている株は買った額のまま数え、売って損益が確定したときだけ資金が増減するとした場合の、最高から一番下がった割合（実際に資産が減った大きさ）。"
      "含み損込み: 毎日の時価で数えた場合。乱数50通り（5000〜5049）。2015年〜、4銘柄・1銘柄25%、片道0.1%込み。\n")
    w("| 形 | 年率（中央値） | 含み損込みの最大下落率（中央値／最悪） | **確定した損益だけの最大下落率（中央値／最悪）** | 2015〜2021年 | 2022年〜 |")
    w("|---|---|---|---|---|---|")
    is_hi = max(d for d in days if d <= cb.IS_END)
    oos_lo = min(d for d in days if d >= cb.OOS_START)
    med = lambda xs: sorted(xs)[len(xs) // 2]
    for etf in (False, True):
        for nm, fn in forms:
            trs = fn()
            if etf:
                trs = to2x(trs)
            cg, mm, rm, ii, oo = [], [], [], [], []
            for k in range(50):
                rc = []
                g, m = port(trs, 5000 + k, days[0], days[-1], rcurve=rc)
                pk, r = 0.0, 0.0
                for x in rc:
                    pk = max(pk, x)
                    r = max(r, 1 - x / pk)
                cg.append(g); mm.append(m); rm.append(r)
                ii.append(port(trs, 5000 + k, days[0], is_hi)[0]); oo.append(port(trs, 5000 + k, oos_lo, days[-1])[0])
            w(f"| {nm}{'（2倍ETF込み）' if etf else '（株だけ）'} | {pct(med(cg))} | {pct(med(mm))}／{pct(max(mm))} | **{pct(med(rm))}／{pct(max(rm))}** | {pct(med(ii))} | {pct(med(oo))} |")
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "50日線の傾きが小さい順の確定した損益の下落率.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def theme_stage(base, data, build, ind, days, cache):
    """保有が同じテーマ・セクターに固まったときの成績と、テーマ・セクターの上限を足す形（2026-10-12 ユーザーの指示）。
    今のルール（50日線の傾きが小さい順・2倍ETF込み・同じ業種2銘柄まで）が土台"""
    import json
    from backtest_caps import THEME
    u = json.load(open(os.path.join(cache, "universe.json")))
    ex = os.path.join(cache, "industry_extra.json")
    if os.path.exists(ex):
        u.update(json.load(open(ex)))
    sec = {s: (u.get(s) or {}).get("sector") for s in data}
    theme = {s: THEME.get(ind.get(s), ind.get(s)) for s in data}
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    bmap = {(data[t["sym"]]["date"][t["i0"]], t["sym"], t["rule"]): t for t in base}
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {s for s, d in drag.items() if d < 0.15}
    def to2x(trs):
        out = []
        for t in trs:
            if t["sym"] not in HAS:
                out.append(t)
                continue
            fee = drag[t["sym"]] / 252
            e, prev, pv = 1 - COST, 1 - COST, {}
            for d in sorted(t["path"]):
                g_ = t["path"][d]
                e = max(0.0, e * (1 + 2 * (g_ / prev - 1)) * (1 - fee))
                prev = g_
                pv[d] = e
            out.append({**t, "path": pv})
        return out
    trs = to2x([{**t, "prio": s50(bmap[(t["in"], t["sym"], t["rule"])])} for t in build()])
    is_hi = max(d for d in days if d <= cb.IS_END)
    oos_lo = min(d for d in days if d >= cb.OOS_START)

    def port(seed, lo, hi, caps=(), buys=None, rcurve=None, ddinfo=None):
        """今の port と同じ（業種2銘柄まで）に caps=[(銘柄→まとまり, 上限)] を足したもの。
        buys: 買うたびに (同じセクターの数, 同じテーマの数, その売買の損益) を足す（数は買う銘柄を含む）"""
        dd = [d for d in days if lo <= d <= hi]
        by_in = {}
        for t in trs:
            if lo <= t["in"] and t["out"] <= hi:
                by_in.setdefault(t["in"], []).append(t)
        rnd = random.Random(seed)
        cash, held, peak, mdd, eq = 1.0, [], 1.0, 0.0, 1.0
        pk_d, best = None, None
        for d in dd:
            still = []
            for h in held:
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                else:
                    still.append(h)
            held = still
            eq = cash + sum(h["size"] * h["v"] for h in held)
            for t in sorted(by_in.get(d, []), key=lambda t: (t["prio"], rnd.random())):
                if any(h["t"]["sym"] == t["sym"] for h in held):
                    continue
                if len(held) >= SLOTS:
                    break
                if sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                    continue
                if any(sum(1 for h in held if g.get(h["t"]["sym"]) == g.get(t["sym"])) >= n for g, n in caps):
                    continue
                size = min(eq / SLOTS * t.get("w", 1.0), cash)
                if size <= 0:
                    break
                if buys is not None:
                    buys.append((1 + sum(1 for h in held if sec.get(h["t"]["sym"]) == sec.get(t["sym"])),
                                 1 + sum(1 for h in held if theme.get(h["t"]["sym"]) == theme.get(t["sym"])),
                                 t["path"][t["out"]] - 1))
                cash -= size
                v0 = t["path"].get(d, 1.0)
                if t["out"] == d:
                    cash += size * v0
                    continue
                held.append({"t": t, "size": size, "v": v0})
            eq = cash + sum(h["size"] * h["v"] for h in held)
            if eq > peak:
                peak, pk_d = eq, d
                pk_sec = max([sum(1 for x in held if sec.get(x["t"]["sym"]) == sec.get(h["t"]["sym"])) for h in held] or [0])
            if 1 - eq / peak > mdd:
                mdd = 1 - eq / peak
                best = (pk_d, d, pk_sec if pk_d else 0)
            if rcurve is not None:
                rcurve.append(cash + sum(h["size"] for h in held))
        if ddinfo is not None:
            ddinfo.append(best)
        yrs = (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25
        return eq ** (1 / yrs) - 1, mdd

    med = lambda xs: sorted(xs)[len(xs) // 2]
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 同じテーマ・セクターに固まったとき\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage theme\n---\n")
    w("# 保有が同じテーマ・セクターに固まったときの成績と、上限を足す形\n")
    w("2026-10-12、保有4銘柄（LITE・NVDA・HPE・AMD）がすべてAI・半導体関連で一緒に下げたのを受けて、ユーザーの指示で調べた。"
      "土台は今のルール（4銘柄・1銘柄25%、同じ業種2銘柄まで、50日線の傾きが小さい順、2倍ETFがある銘柄は2倍ETF〔実測の目減り〕、損切り15%）。"
      "後知恵なしの監視銘柄、2015年〜、片道0.1%込み。セクターはYahooの大きな分類（Technologyなど11種）、テーマは `backtest_caps.THEME`"
      "（半導体／製造装置／ハード・端末／通信機器・部品・計測／ソフト・ITサービス／ネット。それ以外は業種のまま）。\n")

    # 1. 固まったときの売買の成績（今のルール、乱数50通りの全部の売買）
    buys, ddi = [], []
    for k in range(50):
        port(5000 + k, days[0], days[-1], buys=buys, ddinfo=ddi)
    for no, name, col in (("1-1", "セクター", 0), ("1-2", "テーマ", 1)):
        w(f"\n## {no}. 買ったとき、同じ{name}の保有が何銘柄になったか（買う銘柄を含む）と、その売買の成績（今のルール、乱数50通りの全部の売買）\n")
        w("| 同じ" + name + "の数 | 売買の数（割合） | 勝率 | 1回平均（2倍ETFはETFの損益） | 1回の中央値 |")
        w("|---|---|---|---|---|")
        for n in (1, 2, 3, 4):
            xs = [b[2] for b in buys if b[col] == n]
            if not xs:
                continue
            w(f"| {n}銘柄 | {len(xs)}（{len(xs) / len(buys) * 100:.0f}%） | {sum(x > 0 for x in xs) / len(xs) * 100:.0f}% | {pct(sum(xs) / len(xs))} | {pct(med(xs))} |")
    w("\n## 2. 一番大きい下落（含み損込み）が始まった日に、同じセクターの保有が最も多くて何銘柄だったか（乱数50通り）\n")
    cnt = {}
    for b in ddi:
        if b:
            cnt[b[2]] = cnt.get(b[2], 0) + 1
    w("| 同じセクターの数 | 回数 |")
    w("|---|---|")
    for n in sorted(cnt):
        w(f"| {n}銘柄 | {cnt[n]} |")
    starts = {}
    for b in ddi:
        if b:
            starts[(b[0], b[1])] = starts.get((b[0], b[1]), 0) + 1
    top = sorted(starts.items(), key=lambda x: -x[1])[:3]
    w("\nよく出た下落の期間（始まり→底、乱数50通りのうちの回数）: " + "、".join(f"{a}→{b}（{n}回）" for (a, b), n in top) + "\n")

    # 3. 上限を足す形
    forms = [("今のルール（同じ業種2銘柄まで）", ()),
             ("＋同じテーマ2銘柄まで", ((theme, 2),)),
             ("＋同じテーマ3銘柄まで", ((theme, 3),)),
             ("＋同じセクター2銘柄まで", ((sec, 2),)),
             ("＋同じセクター3銘柄まで", ((sec, 3),))]
    w("\n## 3. テーマ・セクターの上限を足す形（乱数50通り×2組の中央値）\n")
    w("確定した損益だけの下落率: 持っている株は買った額のまま数え、売って損益が確定したときだけ資金が増減するとした場合。\n")
    w("| 形 | 組 | 年率 | 含み損込みの最大下落率（中央値／最悪） | 確定した損益だけの最大下落率（中央値／最悪） | 2015〜2021年 | 2022年〜 |")
    w("|---|---|---|---|---|---|---|")
    res = {}
    for nm, caps in forms:
        for s0 in (5000, 7300):
            cg, mm, rm, ii, oo = [], [], [], [], []
            for k in range(50):
                rc = []
                g, m = port(s0 + k, days[0], days[-1], caps, rcurve=rc)
                pk, r = 0.0, 0.0
                for x in rc:
                    pk = max(pk, x)
                    r = max(r, 1 - x / pk)
                cg.append(g); mm.append(m); rm.append(r)
                ii.append(port(s0 + k, days[0], is_hi, caps)[0]); oo.append(port(s0 + k, oos_lo, days[-1], caps)[0])
            res[(nm, s0)] = (med(ii), med(oo))
            w(f"| {nm} | {'1組目' if s0 == 5000 else '2組目'} | {pct(med(cg))} | {pct(med(mm))}／{pct(max(mm))} | {pct(med(rm))}／{pct(max(rm))} | {pct(med(ii))} | {pct(med(oo))} |")
            print(nm, s0, file=sys.stderr)
    w("\n両方の組で、2015〜2021年・2022年〜の両方とも今のルールを上回った形: " +
      ("、".join(nm for nm, _ in forms[1:] if all(res[(nm, s)][0] > res[(forms[0][0], s)][0] and res[(nm, s)][1] > res[(forms[0][0], s)][1] for s in (5000, 7300))) or "なし") + "\n")
    w("- 後知恵なしの監視銘柄は全業種から選ばれる。実際の監視銘柄（87銘柄）はAI・半導体のテーマに絞っているため、実際の運用ではこの表より同じテーマに固まりやすい。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "同じテーマ・セクターに固まったとき.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def etf_up_days(cache, sym="SPY"):
    """案1（2026-10-13 採用）の局面: S&P500（SPY）の終値が100日線（20週線）より上かつ線が20取引日前より上の日。
    買う日の前の取引日（引け後に判定する日）がこの集合に入っていれば2倍ETFで買う。(上昇の日の集合, 前の取引日を返す関数)
    sym="^SOX" で半導体指数の同じ局面（2026-10-23「2倍ETFはSOXも上昇のときだけ」の形）"""
    from backtest_lib import load_prices
    g = load_prices(cache, sym)
    c, ds = g["c"], g["date"]
    up = set()
    for i in range(120, len(c)):
        m = sum(c[i - 99:i + 1]) / 100
        m20 = sum(c[i - 119:i - 19]) / 100
        if c[i] > m and m > m20:
            up.add(ds[i])
    k = {d: i for i, d in enumerate(ds)}
    return up, (lambda d: ds[k[d] - 1] if k.get(d, 0) > 0 else None)


def actual_stage(base, data, sim, port, days, ind, watch87, cache):
    """実際の運用に近い条件での今のルールの成績（2026-10-14 ユーザーの指示）。
    今のルール: 4銘柄・1銘柄25%、同じ業種2銘柄まで、50日線の傾きが小さい順、2倍ETF（実測の目減り）、損切りは全部のルールで日中の逆指値15%。
    watch87=False: 後知恵なしの監視銘柄で ①全業種（今までの基準） ②AI・半導体・データセンター関連の業種を先に買う ③その業種だけ。
    watch87=True : 監視銘柄を今のテーマ監視銘柄（87銘柄）に固定（後知恵あり）。結果は同じファイルの後ろに足す"""
    import json
    from backtest_caps import THEME
    DC = {"Electrical Equipment & Parts", "Specialty Industrial Machinery", "Engineering & Construction", "Building Products & Equipment",
          "Utilities—Independent Power Producers", "REIT—Specialty"}   # backtest_theme_only.DC と同じ
    AI = set(THEME) | DC
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {s for s, d in drag.items() if d < 0.15}
    def to2x(trs, reg=None):   # reg=(上昇の日, 前の取引日) なら案1（上昇の局面の日に買う売買だけ2倍ETF）
        out = []
        for t in trs:
            if t["sym"] not in HAS or (reg and reg[1](t["in"]) not in reg[0]):
                out.append(t)
                continue
            fee = drag[t["sym"]] / 252
            e, prev, pv = 1 - COST, 1 - COST, {}
            for d in sorted(t["path"]):
                g_ = t["path"][d]
                e = max(0.0, e * (1 + 2 * (g_ / prev - 1)) * (1 - fee))
                prev = g_
                pv[d] = e
            out.append({**t, "path": pv})
        return out
    def intraday(b):   # 損切りを日中の逆指値15%に（押し目は元から）。stopcheck_stage.restop と同じ
        if b["rule"] == "B":
            return b
        s = data[b["sym"]]
        floor = b["px"] * (1 - STOP)
        for j in range(b["i0"], b["i1"]):
            if s["l"][j] <= floor:
                return {**b, "i1": j, "xp": min(s["o"][j] if j > b["i0"] else b["px"], floor)}
        return b
    stock = []
    for b in base:
        b2 = intraday(b)
        p = sim(b2, half=xc.c1)
        stock.append({"sym": b2["sym"], "in": data[b2["sym"]]["date"][b2["i0"]], "out": max(p), "path": p,
                      "s50": s50(b2), "rule": b2["rule"], "w": 1.0, "ai": ind.get(b2["sym"]) in AI})
    reg = etf_up_days(cache)
    trs0 = to2x(stock)        # 2倍ETFをいつでも使う（案1の前）
    trs = to2x(stock, reg)    # 案1（今のルール）
    last3 = (dt.date.fromisoformat(days[-1]) - dt.timedelta(days=365 * 3)).isoformat()
    l3 = min(d for d in days if d >= last3)
    is_hi = max(d for d in days if d <= cb.IS_END)
    oos_lo = min(d for d in days if d >= cb.OOS_START)
    med = lambda xs: sorted(xs)[len(xs) // 2]
    if watch87:
        forms = [("③ 監視銘柄を今の87銘柄に固定（後知恵あり）・案1", [{**t, "prio": t["s50"]} for t in trs]),
                 ("③ 監視銘柄を今の87銘柄に固定（後知恵あり）・2倍ETFをいつでも使う（案1の前）", [{**t, "prio": t["s50"]} for t in trs0])]
    else:
        forms = [("① 後知恵なしの監視銘柄・全業種（今までの基準）・案1", [{**t, "prio": t["s50"]} for t in trs]),
                 ("② 後知恵なしの監視銘柄・AI・半導体・データセンター関連を先に買う（実際の運用に近い）・案1", [{**t, "prio": (0 if t["ai"] else 1, t["s50"])} for t in trs]),
                 ("②' 後知恵なしの監視銘柄・AI・半導体・データセンター関連だけ（参考）・案1", [{**t, "prio": t["s50"]} for t in trs if t["ai"]]),
                 ("① 全業種・2倍ETFをいつでも使う（案1の前）", [{**t, "prio": t["s50"]} for t in trs0]),
                 ("② AI・半導体を先に買う・2倍ETFをいつでも使う（案1の前）", [{**t, "prio": (0 if t["ai"] else 1, t["s50"])} for t in trs0])]
    L = []
    w = L.append
    path = OUTDIR + "実際の運用に近い条件での成績" + os.environ.get("OUT_SUFFIX", "") + ".md"
    if watch87:
        w("\n## ③ 監視銘柄を今の87銘柄に固定（`--watch87`、後知恵あり）\n")
        w("| 形 | 組 | 2015年〜 年率 | 含み損込みの最大下落率（中央値／最悪） | 確定した損益だけの最大下落率（中央値／最悪） | 2015〜2021年 | 2022年〜 | **直近3年 年率** | 直近3年 含み損込みの最大下落率 |")
        w("|---|---|---|---|---|---|---|---|---|")
    else:
        w(f"---\ntype: backtest\ntitle: 実際の運用に近い条件での成績\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage actual（③は --watch87）\n---\n")
        w("# 実際の運用に近い条件での今のルールの成績\n")
        w("2026-10-14、ユーザーの指摘「実際と同じ状況でないとバックテストの意味がない」（バックテストの監視銘柄は全業種から選ぶ後知恵なしの一覧で、実際は87銘柄のAI・半導体が中心）を受けて確かめた。"
          "今のルール: 4銘柄・1銘柄25%、同じ業種2銘柄まで、同じ日の候補は50日線の傾きが小さい順、2倍ETFがある銘柄は2倍ETF（実測の目減り）、"
          "**損切りは全部のルールで日中の逆指値15%（実際の運用どおり）**、手じまい・半分売りは今のとおり。"
          "**案1（2026-10-13 採用）: 2倍ETFは、買う日の前の取引日にS&P500（SPY）が100日線（20週線）より上かつ線が20取引日前より上（上昇の局面）のときだけ。それ以外は元の株**。"
          "比べるため、案1の前（2倍ETFをいつでも使う）も載せる。片道0.1%込み。乱数50通り×2組の中央値。\n")
        w("- ①②: 後知恵なしの監視銘柄（毎週その時点のS&P500の構成銘柄から、その時点の数値で最大100銘柄を選び直す）。"
          "②は実際の毎朝のスキャン（87銘柄＝AI・半導体を中心に、空き枠があるときだけテーマの外も買う）に近づけた形で、同じ日の候補はAI・半導体・データセンター関連の業種"
          "（`backtest_caps.THEME` と `backtest_theme_only.DC`）を先に買う。②'はその業種だけを買う参考。")
        w("- ③: 監視銘柄を今のテーマ監視銘柄（87銘柄、S&P500の構成銘柄かどうかを問わない）に固定。**今の時点で伸びた銘柄を選んでいるので後知恵があり、実際より良く出る上限の目安。**"
          "新高値V2の「RS上位10」は87銘柄の中での順位。テーマの外の銘柄は買わない。\n")
        w(f"直近3年 = {l3}〜{days[-1]}。\n")
        w("| 形 | 組 | 2015年〜 年率 | 含み損込みの最大下落率（中央値／最悪） | 確定した損益だけの最大下落率（中央値／最悪） | 2015〜2021年 | 2022年〜 | **直近3年 年率** | 直近3年 含み損込みの最大下落率 |")
        w("|---|---|---|---|---|---|---|---|---|")
    for nm, tr_ in forms:
        for s0 in (5000, 7300):
            cg, mm, rm, ii, oo, g3, m3 = [], [], [], [], [], [], []
            for k in range(50):
                rc = []
                g, m = port(tr_, s0 + k, days[0], days[-1], rcurve=rc)
                pk, r = 0.0, 0.0
                for x in rc:
                    pk = max(pk, x)
                    r = max(r, 1 - x / pk)
                cg.append(g); mm.append(m); rm.append(r)
                ii.append(port(tr_, s0 + k, days[0], is_hi)[0]); oo.append(port(tr_, s0 + k, oos_lo, days[-1])[0])
                a3, b3 = port(tr_, s0 + k, l3, days[-1])
                g3.append(a3); m3.append(b3)
            w(f"| {nm} | {'1組目' if s0 == 5000 else '2組目'} | {pct(med(cg))} | {pct(med(mm))}／{pct(max(mm))} | {pct(med(rm))}／{pct(max(rm))} | {pct(med(ii))} | {pct(med(oo))} | **{pct(med(g3))}** | {pct(med(m3))} |")
            print(nm, s0, file=sys.stderr)
    w("")
    w("| 形 | 合図の数（2015年〜、年あたり） | うち直近3年 | 勝率 | 1回平均（株） |")
    w("|---|---|---|---|---|")
    yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    for nm, tr_ in forms:
        st = [t for t in stock if not nm.startswith("②'") or t["ai"]]
        rr = [t["path"][t["out"]] - 1 for t in st]
        w(f"| {nm} | {len(st)}（{len(st) / yrs:.0f}） | {sum(1 for t in st if t['in'] >= l3)} | {sum(x > 0 for x in rr) / max(1, len(rr)) * 100:.0f}% | {pct(sum(rr) / max(1, len(rr)))} |")
    if watch87:
        w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
        open(path, "a", encoding="utf-8").write("\n".join(L) + "\n")
    else:
        open(path, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


W87G = None   # --watch87 のときのテーマ監視銘柄（main が入れる）


def opt_stage(base, data, sim, days, ind, cache, part):
    """直した数え方（--keep-open --overlap）で、年率を上げる形を探す（2026-10-16 ユーザーの指示「年率が下がるならきちんと上がるルールを作って」）。
    part: 1 = 決まりを1つずつ変える、2 = 良かった形の組み合わせ（環境変数 OPT_COMBO に形の名前をカンマ区切り）。
    判定: 乱数30通り×2組の中央値で、2015〜2021年・2022年〜の両方とも、2組とも今のルールを上回ったら「上回った」"""
    import json
    from backtest_caps import THEME
    DC = {"Electrical Equipment & Parts", "Specialty Industrial Machinery", "Engineering & Construction", "Building Products & Equipment",
          "Utilities—Independent Power Producers", "REIT—Specialty"}
    AI = set(THEME) | DC
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {s for s, d in drag.items() if d < 0.15}
    up, prev = etf_up_days(cache)
    DDSPLIT_ = bool(os.environ.get("OPT_DDSPLIT"))
    up_sox = etf_up_days(cache, "^SOX")[0]   # 2026-10-23: テーマだけが崩れた今回（S&P500は上昇の局面）も2倍ETFで買っていた
    # 2026-10-31: 毎朝のツールの「早めの警告」（S3: AI関連の業種のS&P500構成銘柄のうち50日線より上が40%未満、かつその等金額平均が50日線より下。
    # themedrop_stage と同じ。後知恵なし）か「テーマ全体の急落」（S2: SOXが直近60取引日の最高値から−10%以上）の日。合図の日の引けで判定
    from backtest_lib import load_prices as _lp2, load_members as _lm2, is_member as _im2
    _sxp = _lp2(cache, "^SOX")
    WARN = {_sxp["date"][i] for i in range(60, len(_sxp["c"])) if _sxp["c"][i] / max(_sxp["c"][i - 59:i + 1]) - 1 <= -0.10}
    _mem2 = _lm2(cache)
    _ais = [s_ for s_ in data if ind.get(s_) in AI and s_ in _mem2]
    _pos2 = {s_: {d: k for k, d in enumerate(data[s_]["date"])} for s_ in _ais}
    _iv = []
    for d in days:
        n_up = n_all = 0
        rets_ = []
        for s_ in _ais:
            k = _pos2[s_].get(d)
            if k is None or k < 50 or not _im2(_mem2[s_], d):
                continue
            c_ = data[s_]["c"]
            n_all += 1
            n_up += c_[k] > sum(c_[k - 49:k + 1]) / 50
            rets_.append(c_[k] / c_[k - 1] - 1)
        _iv.append((_iv[-1] if _iv else 1.0) * (1 + (sum(rets_) / len(rets_) if rets_ else 0.0)))
        if len(_iv) >= 50 and n_all >= 10 and n_up / n_all < 0.40 and _iv[-1] < sum(_iv[-50:]) / 50:
            WARN.add(d)
    # 2026-11-02: テーマ（AI関連の業種のS&P500構成銘柄の等金額平均）の30週線（150日線）の局面。上昇＝線より上かつ線が20日前より上、下落＝線より下かつ下向き
    THEME_REG = {}
    for k in range(170, len(_iv)):
        m_ = sum(_iv[k - 149:k + 1]) / 150
        mp_ = sum(_iv[k - 169:k - 19]) / 150
        THEME_REG[days[k]] = "上昇" if _iv[k] > m_ > mp_ else "下落" if _iv[k] < m_ < mp_ else "横ばい"
    # 2026-11-02 ユーザーの指示「明らかに下落局面で今エントリーしても下落するだけ。私の感覚との違いを数値化してバックテストして」
    TH50, THTURN, SOXDN = set(), set(), set()
    for k in range(60, len(_iv)):
        m50_ = sum(_iv[k - 49:k + 1]) / 50
        if _iv[k] < m50_:
            TH50.add(days[k])
            if _iv[k] < sum(_iv[k - 4:k + 1]) / 5:
                THTURN.add(days[k])   # テーマが50日線より下で、まだ5日線も上回っていない（下げ止まっていない）
    _sxc = dict(zip(_sxp["date"], _sxp["c"]))
    _sxl = [_sxc.get(d) for d in days]
    for k in range(70, len(days)):
        if None in _sxl[k - 59:k + 1]:
            continue
        m_ = sum(_sxl[k - 49:k + 1]) / 50
        mp_ = sum(_sxl[k - 59:k - 9]) / 50
        if _sxl[k] < m_ and m_ < mp_:
            SOXDN.add(days[k])
    _spos = {}
    def stock_dn(sym, d):   # その銘柄が合図の日に50日線より下で、50日線が10取引日前より下
        s_ = data.get(sym)
        if not s_:
            return False
        pos = _spos.setdefault(sym, {x: i for i, x in enumerate(s_["date"])})
        k = pos.get(d)
        if k is None or k < 60:
            return False
        c_ = s_["c"]
        m_ = sum(c_[k - 49:k + 1]) / 50
        return c_[k] < m_ and m_ < sum(c_[k - 59:k - 9]) / 50
    SKIPSET = {"th50": TH50, "thturn": THTURN, "soxdn": SOXDN, "warn": WARN}
    # 2026-11-05 ユーザーの指示「下落相場などがわかるのにそれに沿ったエントリーをすれば良いのでは」: 銘柄の局面を3つに分ける
    # 上昇相場＝終値＞50日線＞200日線・50日線が20取引日前より2%以上高い・ADX(14)≧20（毎朝の表と同じ）、下落相場＝その逆（終値＜50日線＜200日線・2%以上低い・ADX≧20）、それ以外＝レンジ
    def stock_regime(sym, d):
        s_ = data.get(sym)
        if not s_:
            return "range"
        pos = _spos.setdefault(sym, {x: i for i, x in enumerate(s_["date"])})
        k = pos.get(d)
        if k is None or k < 220:
            return "range"
        c_ = s_["c"]
        m50, m200, m50p = sum(c_[k - 49:k + 1]) / 50, sum(c_[k - 199:k + 1]) / 200, sum(c_[k - 69:k - 19]) / 50
        a_ = (s_.get("adx14") or [None] * len(c_))[k]
        adx_ok = a_ is None or a_ >= 20
        if c_[k] > m50 > m200 and m50 >= m50p * 1.02 and adx_ok:
            return "up"
        if c_[k] < m50 < m200 and m50 <= m50p * 0.98 and adx_ok:
            return "down"
        return "range"
    def regime_shorts(kind, universe_fn):
        """下落相場の銘柄の空売り（2026-11-05）。kind="rally": RSI(2)≧90（戻り）の翌日の寄り付きで空売り、終値が5日線を下回った翌日の寄り付きで買い戻す（最長20取引日）。
        "breakdown": 終値が直前20取引日の最安値（終値）を下回った翌日の寄り付きで空売り、終値が20日線を上回った翌日の寄り付きで買い戻す（最長60取引日）。
        どちらも損切り15%（日中の高値が空売りの値段の15%上）。2015年〜"""
        out_ = []
        for sym, s_ in data.items():
            c_, o_, h_ = s_["c"], s_["o"], s_["h"]
            n_ = len(c_)
            k = 220
            while k < n_ - 2:
                d = s_["date"][k]
                if d < "2015-01-01" or not universe_fn(sym, d) or stock_regime(sym, d) != "down":
                    k += 1
                    continue
                if kind == "rally":
                    up_ = [max(c_[j] - c_[j - 1], 0) for j in range(k - 9, k + 1)]
                    dn_ = [max(c_[j - 1] - c_[j], 0) for j in range(k - 9, k + 1)]
                    au, ad = up_[0], dn_[0]
                    for u_, v_ in zip(up_[1:], dn_[1:]):
                        au, ad = (au + u_) / 2, (ad + v_) / 2
                    sig = ad == 0 or 100 - 100 / (1 + au / ad) >= 90
                else:
                    sig = c_[k] < min(c_[k - 20:k])
                if not sig:
                    k += 1
                    continue
                i0, px = k + 1, o_[k + 1]
                if not px:
                    k += 1
                    continue
                pv_, j, xd = {}, i0, None
                while j < n_:
                    if h_[j] >= px * 1.15:   # 損切り
                        xp = max(o_[j] if j > i0 else px, px * 1.15)
                        pv_[s_["date"][j]] = (1 - COST) * (1 - (xp / px - 1)) * (1 - COST)
                        xd, stp = s_["date"][j], True
                        break
                    pv_[s_["date"][j]] = (1 - COST) * (1 - (c_[j] / px - 1))
                    lim_ = 20 if kind == "rally" else 60
                    cov = (c_[j] < sum(c_[j - 4:j + 1]) / 5) if kind == "rally" else (c_[j] > sum(c_[j - 19:j + 1]) / 20)
                    if (cov or j - i0 >= lim_) and j + 1 < n_:
                        pv_[s_["date"][j + 1]] = (1 - COST) * (1 - (o_[j + 1] / px - 1)) * (1 - COST)
                        xd, stp = s_["date"][j + 1], False
                        break
                    j += 1
                if xd is None:
                    xd, stp = s_["date"][n_ - 1], False
                out_.append({"sym": sym, "in": s_["date"][i0], "out": xd, "path": pv_, "rule": "R", "ret": pv_[xd] - 1, "s50": 0.0, "rs": -1000,
                             "ai": False, "first": True, "s2": False, "sd": d, "x": None, "stopped": stp, "ichi": True, "reg": 0.0,
                             "dh20": 0.0, "dh60": 0.0, "dh252": 0.0})
                k = max(k + 1, s_["date"].index(xd) if xd in s_["date"] else k + 1)
        return out_
    _rsh = {}
    SKIPSET["thyoko"] = {d for d, g_ in THEME_REG.items() if g_ == "横ばい"}   # 2026-11-03: テーマの30週線が横ばいの日
    # 2026-11-04 ユーザーの指示「この結果を元に対策を考えて」→「テストして」: 7〜9月（SOXが200日線の12〜30%上）は押し目が戻り、
    # 10月（SOXが200日線まで下げて割り込んだ）は押し目が損切りになった。SOXの200日線で、テーマの押し目・急落の底を止める日
    for nm_ in ("sox200", "sox200n5", "sox200dn"):
        SKIPSET[nm_] = set()
    for k in range(210, len(days)):
        x_ = _sxl[k - 199:k + 1]
        if None in x_ or None in _sxl[k - 59:k + 1]:
            continue
        m200_ = sum(x_) / 200
        m50_, m50p_ = sum(_sxl[k - 49:k + 1]) / 50, sum(_sxl[k - 59:k - 9]) / 50
        if _sxl[k] < m200_:
            SKIPSET["sox200"].add(days[k])
            if m50_ < m50p_:
                SKIPSET["sox200dn"].add(days[k])
        if _sxl[k] < m200_ * 1.05:
            SKIPSET["sox200n5"].add(days[k])
    print("SOXの200日線: " + "、".join(f"{k_} 2015年〜の{sum(1 for d in SKIPSET[k_] if d >= '2015-01-01') / max(1, sum(1 for d in days if d >= '2015-01-01')):.0%}の日"
                                     for k_ in ("sox200", "sox200n5", "sox200dn")), file=sys.stderr)
    # 2026-11-03 ユーザーの指示「弱いグループの押し目・急落の底は買わない形をバックテストして」: グループ＝テーマ監視銘柄.md の7グループ（87銘柄）、
    # それ以外の銘柄はYahooの業種。グループの等金額平均（毎日の騰落の平均）で、①直近21取引日の騰落がグループの中で一番弱い（業種は下位1/7）
    # ②平均が50日線より下で50日線が10取引日前より下（グループの下げの局面）
    import re as _re
    _TG, _cur = {}, None
    _md = open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "テーマ監視銘柄.md"), encoding="utf-8").read()
    for _ln in _md.splitlines():
        _m = _re.match(r"^## (.+?)（", _ln)
        if _ln.startswith("## "):
            _cur = None if (not _m or _ln.startswith("## 指数に入っていない")) else _m.group(1)
            continue
        _m = _re.match(r"^\| ([A-Z][A-Z0-9.\-]*) \|", _ln)
        if _m and _cur and _m.group(1) != "ティッカー":
            _TG[_m.group(1)] = _cur
    # 2026-11-22 ユーザーの指示「全て検証して」（相場に下げの傾向が出たら守り、下げ止まったら攻めに切り替える）:
    # 87銘柄のうち50日線・200日線より上の銘柄の割合と、60取引日の安値（終値）の銘柄の割合で「守りの間」の日の集合を作る。
    # その日の引けで分かる値だけを使う（合図の日 t["sd"] の引けで判定し、買うのは翌日以降）。全業種の監視銘柄の検証でも同じ87銘柄の割合を使う
    #   b50: 50日線より上が30%未満の日／b50h: 30%未満で守りに入り、50%以上に戻ったら攻めに戻す
    #   b50nl: 30%未満で守りに入り、60日安値の銘柄が2%以下の日が5日続き、かつ50日線より上が40%以上で戻す
    #   b200h: 200日線より上が40%未満で守りに入り、55%以上で戻す
    #   b50w30: 30%未満で守りに入り、SOXが上向きの150日線（30週線）の上に出たら戻す（ワインスタインのステージ2）
    _T87 = [s_ for s_ in _TG if s_ in data]
    _br50, _br200, _brnl = [None] * len(days), [None] * len(days), [None] * len(days)
    _p87 = {s_: {x: i for i, x in enumerate(data[s_]["date"])} for s_ in _T87}
    _cs87 = {}
    for s_ in _T87:
        cs_ = [0.0]
        for v_ in data[s_]["c"]:
            cs_.append(cs_[-1] + v_)
        _cs87[s_] = cs_
    for k, d in enumerate(days):
        a50 = a200 = nl = n_ = 0
        for s_ in _T87:
            i = _p87[s_].get(d)
            if i is None or i < 200:
                continue
            c_, cs_ = data[s_]["c"], _cs87[s_]
            n_ += 1
            a50 += c_[i] > (cs_[i + 1] - cs_[i - 49]) / 50
            a200 += c_[i] > (cs_[i + 1] - cs_[i - 199]) / 200
            nl += c_[i] <= min(c_[i - 59:i + 1])
        if n_ >= 20:
            _br50[k], _br200[k], _brnl[k] = a50 / n_, a200 / n_, nl / n_
    def _hyst(enter, leave):
        out_, on_ = set(), False
        for k in range(len(days)):
            if not on_ and enter(k):
                on_ = True
            elif on_ and leave(k):
                on_ = False
            if on_:
                out_.add(days[k])
        return out_
    def _w30s(k):
        if k < 160 or None in _sxl[k - 159:k + 1]:
            return False
        m_, mp_ = sum(_sxl[k - 149:k + 1]) / 150, sum(_sxl[k - 159:k - 9]) / 150
        return _sxl[k] > m_ and m_ >= mp_
    _nlq = lambda k: k >= 4 and all(_brnl[j] is not None and _brnl[j] <= 0.02 for j in range(k - 4, k + 1))
    _e50 = lambda k: _br50[k] is not None and _br50[k] < 0.30
    SKIPSET["b50"] = {days[k] for k in range(len(days)) if _e50(k)}
    SKIPSET["b50h"] = _hyst(_e50, lambda k: _br50[k] is not None and _br50[k] >= 0.50)
    SKIPSET["b50nl"] = _hyst(_e50, lambda k: _nlq(k) and _br50[k] is not None and _br50[k] >= 0.40)
    SKIPSET["b200h"] = _hyst(lambda k: _br200[k] is not None and _br200[k] < 0.40, lambda k: _br200[k] is not None and _br200[k] >= 0.55)
    SKIPSET["b50w30"] = _hyst(_e50, _w30s)
    BREADTH = {"days": days, "b50": _br50, "b200": _br200, "nl": _brnl}
    print("87銘柄の割合の守りの間: " + "、".join(f"{k_} 2015年〜の{sum(1 for d in SKIPSET[k_] if d >= '2015-01-01') / max(1, sum(1 for d in days if d >= '2015-01-01')):.0%}の日"
                                     for k_ in ("b50", "b50h", "b50nl", "b200h", "b50w30")), file=sys.stderr)
    if os.environ.get("OPT_GROUP_IND"):   # 全業種の監視銘柄では、今の87銘柄のグループ（後知恵）を使わず業種だけで分ける
        _TG = {}
    def group_of(sym):
        return ("T:" + _TG[sym]) if sym in _TG else ("I:" + str(ind.get(sym)))
    _gm = {}
    for s_ in data:
        _gm.setdefault(group_of(s_), []).append(s_)
    _gpos = {s_: {d: k for k, d in enumerate(data[s_]["date"])} for s_ in data}
    GIDX = {}
    for g_, mem_ in _gm.items():
        iv_, lv_ = [], 1.0
        for d in days:
            r_ = []
            for s_ in mem_:
                k = _gpos[s_].get(d)
                if k and data[s_]["c"][k - 1]:
                    r_.append(data[s_]["c"][k] / data[s_]["c"][k - 1] - 1)
            lv_ *= 1 + (sum(r_) / len(r_) if len(r_) >= (2 if g_.startswith("T:") else 3) else 0.0)
            iv_.append(lv_ if r_ else None)
        GIDX[g_] = iv_
    GW = {"rank": {}, "trend": {}}
    for k in range(60, len(days)):
        r21 = {}
        for g_, iv_ in GIDX.items():
            if iv_[k] is None or iv_[k - 21] is None:
                continue
            r21[g_] = iv_[k] / iv_[k - 21] - 1
            win_ = iv_[k - 59:k + 1]
            if None not in win_:
                m_ = sum(win_[10:]) / 50
                mp_ = sum(win_[:50]) / 50
                if iv_[k] < m_ < mp_:
                    GW["trend"].setdefault(g_, set()).add(days[k])
        th_ = [g_ for g_ in r21 if g_.startswith("T:")]
        if th_:
            GW["rank"].setdefault(min(th_, key=lambda g_: r21[g_]), set()).add(days[k])
        in_ = sorted((g_ for g_ in r21 if g_.startswith("I:") and len(_gm[g_]) >= 3), key=lambda g_: r21[g_])
        for g_ in in_[:max(1, len(in_) // 7)]:
            GW["rank"].setdefault(g_, set()).add(days[k])
    def gweak(kind, sym, d):
        return d in GW[kind].get(group_of(sym), ())
    # 2026-11-04 ユーザーの指示「上昇しているテーマをエントリーすれば良いだけ」→「バックテストして」: グループの直近 n 取引日の騰落の順位
    # （テーマの7グループの中、業種は3銘柄以上の業種の中で。0＝一番強い、件数で割った値）
    GRANK = {21: {}, 63: {}}
    for n_ in (21, 63):
        for k in range(n_, len(days)):
            th_, in_ = [], []
            for g_, iv_ in GIDX.items():
                if iv_[k] is None or iv_[k - n_] is None:
                    continue
                r_ = iv_[k] / iv_[k - n_] - 1
                if g_.startswith("T:"):
                    th_.append((r_, g_))
                elif len(_gm[g_]) >= 3:
                    in_.append((r_, g_))
            m_ = {}
            for lst_ in (th_, in_):
                lst_.sort(reverse=True)
                for i_, (_, g_) in enumerate(lst_):
                    m_[g_] = i_ / len(lst_)
            GRANK[n_][days[k]] = m_
    def grank(sym, d, n):
        return GRANK[n].get(d, {}).get(group_of(sym), 0.5)
    print("テーマのグループ: " + "、".join(f"{g_[2:]} {len(m_)}" for g_, m_ in _gm.items() if g_.startswith("T:"))
          + f"。2026-10-01〜の一番弱いグループ: " + "、".join(f"{d}:{next((g_[2:] for g_ in GW['rank'] if g_.startswith('T:') and d in GW['rank'][g_]), '—')}" for d in days if d >= "2026-10-01"), file=sys.stderr)
    print("下げの局面の日（2015年〜）: " + "、".join(f"{k} {sum(1 for d in days if d >= '2015-01-01' and d in v) / max(1, sum(1 for d in days if d >= '2015-01-01')):.0%}"
                                          for k, v in SKIPSET.items()), file=sys.stderr)
    _dd = {d: k for k, d in enumerate(days)}
    WARN_BUY = {days[_dd[d] + 1] for d in WARN if d in _dd and _dd[d] + 1 < len(days)}   # 合図の日（前の取引日）が警告・S2で、翌日に買った日
    print(f"早めの警告・S2の日: 2015年〜の {sum(1 for d in days if d >= '2015-01-01' and d in WARN) / max(1, sum(1 for d in days if d >= '2015-01-01')):.0%}、"
          f"2026-10: {' '.join(d[5:] for d in days if d >= '2026-10-01' and d in WARN)}", file=sys.stderr)
    # 2026-10-25: AIを先に買うのを切り替える合図 (a) SOX÷SPY（終値の比）がその150日線より上の日
    from backtest_lib import load_prices as _lp
    _sx, _sp = _lp(cache, "^SOX"), _lp(cache, "SPY")
    _spm = dict(zip(_sp["date"], _sp["c"]))
    _rd = [d for d in _sx["date"] if d in _spm]
    _rv = [c / _spm[d] for d, c in zip(_sx["date"], _sx["c"]) if d in _spm]
    SOXREL = {_rd[k] for k in range(149, len(_rv)) if _rv[k] > sum(_rv[k - 149:k + 1]) / 150}
    di = {d: k for k, d in enumerate(days)}
    # 同じ銘柄・同じルールの合図が、前の取引日にも出ていたか（続けての合図）
    sig = {(b["sym"], b["rule"], data[b["sym"]]["date"][b["i0"]]) for b in base}
    def streak_first(b):
        d = data[b["sym"]]["date"][b["i0"]]
        k = di.get(d)
        return not (k and (b["sym"], b["rule"], days[k - 1]) in sig)

    from backtest_lib import load_prices
    g_ = load_prices(cache, "^SOX")
    sm = dict(zip(g_["date"], g_["c"]))
    sox, last = [], None
    for d in days:
        last = sm.get(d, last)
        sox.append(last)
    sdd20 = {d: (sox[i] / max(x for x in sox[max(0, i - 19):i + 1] if x) - 1) if sox[i] else 0.0 for i, d in enumerate(days)}
    sdd60 = {d: (sox[i] / max(x for x in sox[max(0, i - 59):i + 1] if x) - 1) if sox[i] else 0.0 for i, d in enumerate(days)}
    # 2026-11-04 ユーザーの指示「悪いニュースが続いたりテーマ全体に影響するなら、様子見・もっと下がってから・違うテーマ・空売りの中で最善策を」:
    # テーマ全体の悪い流れの引き金。s2＝SOXが直近60取引日の最高値から−10%以上（テーマ全体の急落、2015年〜で確かめられる）、
    # warn＝早めの警告かS2（毎朝のツールと同じ）、news＝テーマの7グループの悪いニュースの見出しの合計が、前の8週の中央値の2倍以上の週の次の週
    # （tools/group_news_weekly.py の結果。2026年6月〜しかない）
    SKIPSET["s2"] = {d for d, v in sdd60.items() if v <= -0.10}
    SKIPSET["news"] = set()
    _nw = os.environ.get("OPT_NEWSW")
    if _nw and os.path.exists(_nw):
        _W = json.load(open(_nw))
        _wk = sorted(_W)
        _tot = {w: sum(len(v or []) for v in _W[w].values()) for w in _wk}
        for i_, w in enumerate(_wk):
            prev_ = [_tot[x] for x in _wk[max(0, i_ - 8):i_]]
            if len(prev_) >= 3 and _tot[w] >= 2 * sorted(prev_)[len(prev_) // 2]:
                m_ = dt.date.fromisoformat(w) + dt.timedelta(days=7)
                SKIPSET["news"] |= {(m_ + dt.timedelta(days=j)).isoformat() for j in range(5)}
        print("悪いニュースが広がった週の次の週: " + "、".join(sorted({d[:10] for d in SKIPSET["news"] if dt.date.fromisoformat(d).weekday() == 0})), file=sys.stderr)
    # 空売り（2026-11-04）: 引き金の日の翌日の寄り付きで SOXX を空売り（1枠＝資金の1/4）、引き金が終わった翌日の寄り付きで買い戻す。
    # 空売りの値動きは毎日の逆（−1倍）、借りる費用 年0.5%、売買の手数料は片道0.1%。損切りは15%（終値で判定し翌日の寄り付き）。
    # 引き金の始めの5取引日のうちに空き枠があれば入る
    _sxx = _lp2(cache, "SOXX")
    _so, _sc = dict(zip(_sxx["date"], _sxx["o"])), dict(zip(_sxx["date"], _sxx["c"]))
    SOXVOL = {}
    for k in range(21, len(days)):
        x_ = _sxl[k - 20:k + 1]
        if None in x_:
            continue
        r_ = [x_[i] / x_[i - 1] - 1 for i in range(1, len(x_))]
        mu_ = sum(r_) / len(r_)
        SOXVOL[days[k]] = (sum((v - mu_) ** 2 for v in r_) / (len(r_) - 1)) ** 0.5 * 252 ** 0.5
    # 2026-11-06 ユーザーの指示「底の判定は世の中には様々な判定方法があるのでは？…全て実行して。目的は年率を上げて、下落率を下げられるような対策」:
    # 市場の底の合図（NotebookLMの本の回答＋よく使われる方法）。どれも合図の日の引けで判定する。市場の広がりはS&P500のその日の構成銘柄で数える
    BOTTOM = {}
    nD = len(days)
    _adv, _dec, _upv, _dnv, _ab50, _n50, _nh, _nl, _nn = ([0] * nD for _ in range(9))
    _mem2 = _lm2(cache)
    for sym_, s_ in data.items():
        spans_ = _mem2.get(sym_)
        if not spans_:
            continue
        dts_, c_, v_ = s_["date"], s_["c"], s_["v"]
        acc_ = 0.0
        from collections import deque as _dq
        qmax_, qmin_ = _dq(), _dq()
        for i in range(len(c_)):
            if i >= 50:
                acc_ -= c_[i - 50]
            acc_ += c_[i]
            while qmax_ and c_[qmax_[-1]] <= c_[i]:
                qmax_.pop()
            qmax_.append(i)
            while qmin_ and c_[qmin_[-1]] >= c_[i]:
                qmin_.pop()
            qmin_.append(i)
            while qmax_[0] <= i - 252:
                qmax_.popleft()
            while qmin_[0] <= i - 252:
                qmin_.popleft()
            k = di.get(dts_[i])
            if k is None or i == 0 or not _im2(spans_, dts_[i]):
                continue
            if c_[i] > c_[i - 1]:
                _adv[k] += 1
                _upv[k] += v_[i] or 0
            elif c_[i] < c_[i - 1]:
                _dec[k] += 1
                _dnv[k] += v_[i] or 0
            if i >= 50:
                _n50[k] += 1
                _ab50[k] += 1 if c_[i] > acc_ / 50 else 0
            if i >= 252:
                _nn[k] += 1
                _nh[k] += 1 if qmax_[0] == i else 0
                _nl[k] += 1 if qmin_[0] == i else 0
    def _ema(x, n):
        out_, e_ = [None] * len(x), None
        a_ = 2 / (n + 1)
        for i, v in enumerate(x):
            if v is None:
                out_[i] = e_
                continue
            e_ = v if e_ is None else e_ + a_ * (v - e_)
            out_[i] = e_
        return out_
    def _sma(x, k, n):
        w_ = x[k - n + 1:k + 1] if k >= n - 1 else []
        return sum(w_) / n if len(w_) == n and None not in w_ else None
    def _rsi(x, n):
        out_, ag, al = [None] * len(x), None, None
        for i in range(1, len(x)):
            if x[i] is None or x[i - 1] is None:
                continue
            ch = x[i] - x[i - 1]
            g, l = max(ch, 0.0), max(-ch, 0.0)
            if ag is None:
                ag, al = g, l
            else:
                ag, al = (ag * (n - 1) + g) / n, (al * (n - 1) + l) / n
            out_[i] = 100.0 if al == 0 else 100 - 100 / (1 + ag / al)
        return out_
    def _ser2(sym, key="c"):
        g = _lp2(cache, sym)
        m = dict(zip(g["date"], g[key])) if g else {}
        out_, last_ = [], None
        for d in days:
            last_ = m.get(d, last_ if key == "c" else None)
            out_.append(last_)
        return out_
    _ix, _qv, _sv = _ser2("^IXIC"), _ser2("QQQ", "v"), _ser2("SOXX", "v")
    _sh, _sl = _ser2("^SOX", "h"), _ser2("^SOX", "l")
    _vx = _ser2("^VIX")
    def _first(cond, cool=20):   # 条件がはじめて成り立った日（cool 取引日のあいだは1回だけ）
        out_, last_ = set(), -999
        for k in range(1, nD):
            if cond(k) and not cond(k - 1) and k - last_ > cool:
                out_.add(days[k])
                last_ = k
        return out_
    def _ftd(P, V, corr, up_):   # オニールのフォロースルー・デー（本の回答）: 調整（60日の高値から corr 以上の下げ）の安値の後、上げて引けた日を1日目とし、
        out_, st_, low_, d1_ = set(), "none", None, None   # 4日目以降（25日目まで）に指数が up_ 以上上げ、出来高が前日と50日平均を上回る日。安値を割ったらやり直し
        for k in range(60, nD):
            if P[k] is None or P[k - 1] is None:
                continue
            hi_ = max(x for x in P[k - 60:k + 1] if x)
            if st_ == "none":
                if P[k] <= hi_ * (1 - corr):
                    st_, low_, d1_ = "corr", P[k], None
                continue
            if P[k] < low_:
                low_, d1_ = P[k], None
                continue
            if d1_ is None:
                if P[k] > P[k - 1]:
                    d1_ = k
                continue
            n_ = k - d1_ + 1
            av_ = _sma(V, k - 1, 50)
            if 4 <= n_ <= 25 and P[k] / P[k - 1] - 1 >= up_ and V[k] and V[k - 1] and av_ and V[k] > V[k - 1] and V[k] > av_:
                out_.add(days[k])
                st_ = "none"
            elif n_ > 25:
                d1_ = None
        return out_
    BOTTOM["FTD_N"] = _ftd(_ix, _qv, 0.08, 0.015)
    BOTTOM["FTD_S"] = _ftd(_sxl, _sv, 0.10, 0.02)
    _ar = [(_adv[k] / (_adv[k] + _dec[k])) if _adv[k] + _dec[k] else None for k in range(nD)]
    _ez = _ema(_ar, 10)
    BOTTOM["ZBT"] = _first(lambda k: k >= 10 and _ez[k] is not None and _ez[k] > 0.615 and min(x for x in _ez[k - 10:k] if x is not None) < 0.40, 20)
    _p50 = [(_ab50[k] / _n50[k]) if _n50[k] else None for k in range(nD)]
    BOTTOM["P50"] = _first(lambda k: k >= 20 and _p50[k] is not None and _p50[k] >= 0.30 and min(x for x in _p50[k - 20:k] if x is not None) <= 0.15, 20)
    _us = [(_upv[k] / (_upv[k] + _dnv[k])) if _upv[k] + _dnv[k] else None for k in range(nD)]
    BOTTOM["D90"] = _first(lambda k: k >= 10 and _us[k] is not None and _us[k] >= 0.90 and any(x is not None and x <= 0.10 for x in _us[k - 10:k]), 20)
    _nlr = [(_nl[k] / _nn[k]) if _nn[k] else None for k in range(nD)]
    def _nlpk(k):
        if k < 10 or _nlr[k] is None:
            return False
        pk_ = max(x for x in _nlr[k - 10:k] if x is not None)
        return pk_ >= 0.10 and _nlr[k] <= 0.3 * pk_
    BOTTOM["NLPK"] = _first(_nlpk, 30)
    _na = [((_adv[k] - _dec[k]) / (_adv[k] + _dec[k]) * 1000) if _adv[k] + _dec[k] else None for k in range(nD)]
    _e19, _e39 = _ema(_na, 19), _ema(_na, 39)
    _mo = [(a - b) if a is not None and b is not None else None for a, b in zip(_e19, _e39)]
    BOTTOM["MCC"] = _first(lambda k: k >= 20 and _mo[k] is not None and _mo[k] > 0 and min(x for x in _mo[k - 20:k] if x is not None) < -100, 20)
    BOTTOM["VIXPK"] = _first(lambda k: k >= 20 and _vx[k] is not None and _sma(_vx, k, 20) is not None and _vx[k] < _sma(_vx, k, 20)
                              and max(x for x in _vx[k - 20:k] if x is not None) >= 30, 20)
    _r14 = _rsi(_sxl, 14)
    BOTTOM["RSI_S"] = _first(lambda k: k >= 20 and _r14[k] is not None and _r14[k] >= 50 and min(x for x in _r14[k - 20:k] if x is not None) <= 30, 20)
    _m12, _m26 = _ema(_sxl, 12), _ema(_sxl, 26)
    _mac = [(a - b) if a is not None and b is not None else None for a, b in zip(_m12, _m26)]
    _msg = _ema(_mac, 9)
    BOTTOM["MACD0"] = _first(lambda k: k >= 60 and _mac[k] is not None and _msg[k] is not None and _mac[k] > 0 and _msg[k] > 0
                              and min(x for x in _msg[k - 60:k] if x is not None) < 0, 40)
    def _maup(k):
        if k < 80:
            return False
        m5, m25, m75 = _sma(_sxl, k, 5), _sma(_sxl, k, 25), _sma(_sxl, k, 75)
        p5, p25, p75 = _sma(_sxl, k - 1, 5), _sma(_sxl, k - 1, 25), _sma(_sxl, k - 1, 75)
        return None not in (m5, m25, m75, p5, p25, p75) and _sxl[k] > m5 > m25 > m75 and m5 > p5 and m25 > p25 and m75 > p75
    BOTTOM["MAUP"] = _first(_maup, 40)
    def _w30(k):
        m_, mp_ = _sma(_sxl, k, 150), _sma(_sxl, k - 10, 150)
        return m_ is not None and mp_ is not None and _sxl[k] > m_ and m_ >= mp_
    BOTTOM["W30"] = _first(_w30, 60)
    _nr = [(_adv[k] - _dec[k]) if _adv[k] + _dec[k] else None for k in range(nD)]
    BOTTOM["MI"] = _first(lambda k: _sma(_nr, k, 200) is not None and _sma(_nr, k, 200) > 0, 40)
    _hl = [(_nh[k] - _nl[k]) if _nn[k] else None for k in range(nD)]
    BOTTOM["NHNL"] = _first(lambda k: k >= 10 and _hl[k] is not None and _hl[k] > 0 and all(x is not None and x < 0 for x in _hl[k - 10:k]), 20)
    def _pb(k):
        m_ = _sma(_sxl, k, 20)
        if m_ is None:
            return None
        sd_ = (sum((x - m_) ** 2 for x in _sxl[k - 19:k + 1]) / 20) ** 0.5
        return (_sxl[k] - (m_ - 2 * sd_)) / (4 * sd_) if sd_ else None
    _PB = [_pb(k) for k in range(nD)]
    _tr = [((_sh[k] or 0) - (_sl[k] or 0)) if _sh[k] and _sl[k] else None for k in range(nD)]
    def _wb(k):   # ボリンジャーのW型（本の回答）: 1番底で %b<0、その後の2番底で %b>0（値は1番底の5%以内）、そして値幅・出来高の大きい上げの日
        if k < 60 or None in (_sxl[k], _sxl[k - 1], _tr[k], _sv[k]):
            return False
        if not (_sxl[k] > _sxl[k - 1] and _sma(_tr, k - 1, 10) and _tr[k] > _sma(_tr, k - 1, 10) and _sma(_sv, k - 1, 50) and _sv[k] > _sma(_sv, k - 1, 50)):
            return False
        for k1 in range(k - 40, k - 4):
            if _PB[k1] is not None and _PB[k1] < 0:
                seg_ = range(k1 + 3, k)
                k2 = min(seg_, key=lambda j: _sxl[j]) if len(seg_) else None
                if k2 is not None and _PB[k2] is not None and _PB[k2] > 0 and _sxl[k2] <= _sxl[k1] * 1.05:
                    return True
        return False
    BOTTOM["WB"] = _first(_wb, 30)
    # コナーズ（本の回答）: 200日線より上で RSI(2)≦5、または VIX が10日線の5%上に3日以上 → 指数を空き枠で買う形に使う
    _r2 = _rsi(_sxl, 2)
    BOTTOM["CONR2"] = {days[k] for k in range(200, nD) if _r2[k] is not None and _r2[k] <= 5 and _sma(_sxl, k, 200) and _sxl[k] > _sma(_sxl, k, 200)}
    BOTTOM["VIXS"] = {days[k] for k in range(210, nD) if all(_vx[j] is not None and _sma(_vx, j, 10) and _vx[j] >= 1.05 * _sma(_vx, j, 10) for j in range(k - 2, k + 1))
                      and _sma(_sxl, k, 200) and _sxl[k] > _sma(_sxl, k, 200)}
    print("底の合図（2015年〜の回数）: " + "、".join(f"{k_} {sum(1 for d in v if d >= '2015-01-01')}" for k_, v in BOTTOM.items()), file=sys.stderr)
    for nm_, sg_ in BOTTOM.items():
        # 待つ形: SOXが下向きの50日線の下（soxdn）になったら、その後に合図が出るまでテーマを買わない（5取引日続けて soxdn でなくなったら終わり）
        w_, waiting_, out_n = set(), False, 99
        for k in range(nD):
            d = days[k]
            in_ = d in SOXDN
            if in_:
                if out_n >= 5:   # 5取引日以上 soxdn でなかった後の、新しい下げの局面の始まり
                    waiting_ = True
                out_n = 0
            else:
                out_n += 1
                if out_n >= 5:
                    waiting_ = False
            if waiting_ and d in sg_:   # 底の合図が出たら、この局面ではもう待たない
                waiting_ = False
            if waiting_ and in_:
                w_.add(d)
        SKIPSET["wait_" + nm_] = w_
        b_ = set()   # 2倍ETFで買う形: 合図の翌日から40取引日のあいだの合図
        for d in sg_:
            k = di[d]
            b_ |= set(days[k + 1:k + 41])
        SKIPSET["boost_" + nm_] = b_
    # 2026-11-07 ユーザーの指示「底の可能性が高い確率がわかったら打診買いから始めて、上昇相場の確率が高くなるにつれて買い増して利益を伸ばす」:
    # 日ごとの市場の段階。down＝SOXが下向きの50日線の下、upx＝SOXが上向きの50日線と上向きの30週線（150日線）の上、
    # nsig＝直近40取引日に出た底の合図の種類の数（早い合図 early と確認の合図 conf に分けても数える）
    _EARLY = ("FTD_N", "FTD_S", "ZBT", "P50", "D90", "NLPK", "MCC", "VIXPK", "RSI_S")
    _CONF = ("MACD0", "MAUP", "W30", "MI", "NHNL", "WB")
    _sigk = {nm_: sorted(di[d] for d in BOTTOM[nm_]) for nm_ in _EARLY + _CONF}
    import bisect as _bs2
    LAD = {}
    for k in range(nD):
        d = days[k]
        def _n(names):
            return sum(1 for nm_ in names if (lambda ks: (lambda j: j > 0 and ks[j - 1] >= k - 39)(_bs2.bisect_right(ks, k)))(_sigk[nm_]))
        m50, m50p, m150, m150p = _sma(_sxl, k, 50), _sma(_sxl, k - 10, 50), _sma(_sxl, k, 150), _sma(_sxl, k - 10, 150)
        upx = None not in (m50, m50p, m150, m150p, _sxl[k]) and _sxl[k] > m50 > m50p and _sxl[k] > m150 and m150 > m150p
        LAD[d] = (d in SOXDN, upx, _n(_EARLY), _n(_CONF))
    def ladder_m(d, kind, base):
        dn_, upx_, ne_, nc_ = LAD.get(d, (False, False, 0, 0))
        if not dn_ or kind == "none":
            return 1.0
        if kind == "flat":
            return base
        n_ = ne_ + nc_
        if kind == "cnt":   # 半分→1つで3/4→2つ以上で全額
            return 1.0 if n_ >= 2 else 0.75 if n_ == 1 else base
        if kind == "cnt4":   # 1/4→1つで1/2→2つで3/4→3つ以上で全額
            return min(1.0, base + 0.25 * n_)
        if kind == "ec":   # 半分→早い合図で3/4→確認の合図で全額
            return 1.0 if nc_ >= 1 else 0.75 if ne_ >= 1 else base
        return 1.0
    if os.environ.get("OPT_SIGDUMP"):
        json.dump({"days": days, "sox": _sxl, "bottom": {k_: sorted(v) for k_, v in BOTTOM.items()},
                   "wait": {k_: len([d for d in SKIPSET["wait_" + k_] if d >= "2015-01-01"]) for k_ in BOTTOM}},
                  open(os.environ["OPT_SIGDUMP"], "w"))
        print("底の合図を書き出し", os.environ["OPT_SIGDUMP"], file=sys.stderr)
        return
    TAXON, TAX_R, QFEE = os.environ.get("OPT_TAX") == "1", 0.20315, 0.00132
    IDLE = {}   # 待っている現金を置く指数ETF: (前の日の引け→寄り付きの倍率, 寄り付き→引けの倍率)
    for sym_ in ("QQQ", "SPY", "BTAL", "PSQ"):   # BTAL（反ベータ: 低ベータ株を買い・高ベータ株を売る）・PSQ（ナスダック100の逆）は 2026-12-12 に足した
        g_ = _lp2(cache, sym_)
        if g_:
            o_, c_ = dict(zip(g_["date"], g_["o"])), dict(zip(g_["date"], g_["c"]))
            gap_, intra_ = {}, {}
            for k in range(1, nD):
                d, dp = days[k], days[k - 1]
                if d in o_ and dp in c_ and c_[dp] and o_[d]:
                    gap_[d], intra_[d] = o_[d] / c_[dp], c_[d] / o_[d]
            IDLE[sym_] = (gap_, intra_)
    # 2026-12-04 ユーザーの指示「どんどん検証して」: 待っている現金を、上げ相場のときだけ指数ETFに置く（前の日の引けで判定。置く・やめるの日に手数料0.1%）
    def _idle_trend(sym_, ref_, n_):
        g_, r_ = _lp2(cache, sym_), _lp2(cache, ref_)
        if not g_ or not r_ or sym_ not in IDLE:
            return None
        rc_ = r_["c"]
        ma_ = {}
        for i in range(n_ - 1, len(rc_)):
            w_ = rc_[i - n_ + 1:i + 1]
            if None not in w_:
                ma_[r_["date"][i]] = (rc_[i], sum(w_) / n_)
        gap0, intra0 = IDLE[sym_]
        gap_, intra_, prev_on = {}, {}, False
        for k in range(1, nD):
            d, dp = days[k], days[k - 1]
            x_ = ma_.get(dp)
            on_ = bool(x_ and x_[0] > x_[1])
            f_ = (1 - COST) if on_ != prev_on else 1.0
            prev_on = on_
            gap_[d] = (gap0.get(d, 1.0) if on_ else 1.0) * f_
            intra_[d] = intra0.get(d, 1.0) if on_ else 1.0
        return gap_, intra_
    if "QQQ" in IDLE:   # 2026-12-13（答え合わせ）: 待っているQQQの売り買いの両方に片道0.1%（その日のQQQの増減に手数料。port の qf2_）
        IDLE["QQQ_F2"] = IDLE["QQQ"]
    for key_, sym_, ref_, n_ in (("QQQ200", "QQQ", "QQQ", 200), ("QQQ50", "QQQ", "QQQ", 50), ("QQQS50", "QQQ", "^SOX", 50), ("SPY200", "SPY", "SPY", 200)):
        v_ = _idle_trend(sym_, ref_, n_)
        if v_:
            IDLE[key_] = v_
    def index_trades(sig, exit_="ma50", maxhold=120, top=True, stop=0.15):
        """底の合図（またはコナーズの指数の押し目）の翌日の寄り付きで SOXX を1枠買う。exit_="ma50": SOXの終値が50日線を下回ったら（10取引日たってから）、
        "ma5": 終値が5日線を上回ったら、翌日の寄り付きで売る。最長 maxhold 取引日、損切り stop（終値で判定し翌日の寄り付き）。top=True なら一番先に買う"""
        out_ = []
        for d in sorted(BOTTOM[sig]):
            k = di[d]
            i0_ = k + 1
            if i0_ >= nD - 1 or days[i0_] not in _so:
                continue
            v_, pv_, out_d = (1 - COST) * (_sc[days[i0_]] / _so[days[i0_]]), {}, None
            pv_[days[i0_]] = v_
            for j in range(i0_ + 1, min(nD, i0_ + maxhold + 1)):
                d_, dp_ = days[j], days[j - 1]
                if d_ not in _sc or dp_ not in _sc:
                    continue
                kp = j - 1
                if exit_ == "ma50":
                    ex_ = j - 1 - i0_ >= 10 and _sma(_sxl, kp, 50) is not None and _sxl[kp] < _sma(_sxl, kp, 50)
                else:
                    ex_ = _sma(_sxl, kp, 5) is not None and _sxl[kp] > _sma(_sxl, kp, 5)
                if ex_ or v_ <= (1 - COST) * (1 - stop) or j == min(nD - 1, i0_ + maxhold):
                    v_ = v_ * (_so[d_] / _sc[dp_]) * (1 - COST)
                    pv_[d_], out_d = v_, d_
                    break
                v_ = v_ * (_sc[d_] / _sc[dp_])
                pv_[d_] = v_
            if out_d is None:
                out_d = max(pv_)
            out_.append({"sym": f"SOXX買い{sig}", "in": days[i0_], "out": out_d, "path": dict(pv_), "rule": "S", "ret": pv_[out_d] - 1,
                         "s50": 0.0, "rs": 999 if top else -999, "ai": top, "first": True, "s2": False, "sd": d, "x": None,
                         "stopped": min(pv_.values()) <= (1 - COST) * (1 - stop), "ichi": True, "reg": 0.0, "dh20": 0.0, "dh60": 0.0, "dh252": 0.0})
        return out_
    # 決算の日（決算の5営業日前からは買わない形）
    _earn = {}
    try:
        for sym_, lst_ in json.load(open(os.path.join(cache, "earnings.json"), encoding="utf-8")).items():
            _earn[sym_] = sorted({di[x[0]] for x in lst_ if x[0] in di})
    except Exception:
        pass
    def earn_soon(sym, d, n):
        ks_, k = _earn.get(sym), di.get(d)
        if not ks_ or k is None:
            return False
        import bisect as _bs
        j = _bs.bisect_left(ks_, k)
        return j < len(ks_) and ks_[j] - k <= n
    def short_trades(trig, nslot=1, lev_=-1.0, fee=0.005):
        out_, k = [], 1
        on_ = [d in SKIPSET[trig] for d in days]
        while k < len(days) - 1:
            if not on_[k] or on_[k - 1]:
                k += 1
                continue
            e_ = next((j for j in range(k, len(days)) if not on_[j]), len(days) - 1)   # 引き金が終わった日（引けで判定）→ 翌日の寄り付きで買い戻す
            for off_ in range(min(5, e_ - k)):
                i0_ = k + 1 + off_
                if i0_ >= len(days) - 1 or days[i0_] not in _so:
                    continue
                v_, pv_, out_d = (1 - COST) * (1 + lev_ * (_sc[days[i0_]] / _so[days[i0_]] - 1)), {}, None
                pv_[days[i0_]] = v_
                for j in range(i0_ + 1, len(days)):
                    d_, dp_ = days[j], days[j - 1]
                    if d_ not in _sc or dp_ not in _sc:
                        continue
                    if j == min(e_ + 1, len(days) - 1) or v_ <= 0.85:   # 引き金が終わった翌日か損切りの翌日の寄り付き
                        v_ = v_ * (1 + lev_ * (_so[d_] / _sc[dp_] - 1)) * (1 - COST)
                        pv_[d_], out_d = v_, d_
                        break
                    v_ = v_ * (1 + lev_ * (_sc[d_] / _sc[dp_] - 1)) * (1 - fee / 252)
                    pv_[d_] = v_
                if out_d is None:
                    out_d = max(pv_)
                for n_ in range(nslot):
                    out_.append({"sym": f"SOXX空売り{n_ + 1}", "in": days[i0_], "out": out_d, "path": dict(pv_), "rule": "S", "ret": pv_[out_d] - 1,
                                 "s50": 0.0, "rs": 999, "ai": True, "first": True, "s2": False, "sd": days[i0_ - 1], "x": None,
                                 "stopped": min(pv_.values()) <= 0.85, "ichi": True, "reg": 0.0, "dh20": 0.0, "dh60": 0.0, "dh252": 0.0})
            k = e_ + 1
        return out_

    # 信用の材料（2026-10-17 ユーザーの指示「テストして」）: 社債ETFの値動きで信用の悪化を判定する。FREDのハイイールド債の利回り差は2023-10より前がないので、
    # 同じくらいの年限の国債ETFとの比（金利の動きを打ち消す）を使う。HYG/IEI＝ハイイールド債、LQD/IEF＝投資適格債、BKLN＝ローン（どれも配当調整済み）
    def _ser(sym):
        g = load_prices(cache, sym)
        m = dict(zip(g["date"], g["c"])) if g else {}
        out, last = [], None
        for d in days:
            last = m.get(d, last)
            out.append(last)
        return out
    _h, _iei, _lq, _ief, _bk = (_ser(x) for x in ("HYG", "IEI", "LQD", "IEF", "BKLN"))
    hy = [a / b if a and b else None for a, b in zip(_h, _iei)]
    ig = [a / b if a and b else None for a, b in zip(_lq, _ief)]
    def _dd(x, i, n):
        w_ = [v for v in x[max(0, i - n + 1):i + 1] if v]
        return x[i] / max(w_) - 1 if x[i] and w_ else 0.0
    def _ch(x, i, n):
        return x[i] / x[i - n] - 1 if i >= n and x[i] and x[i - n] else 0.0
    KD = {k: set() for k in ("K1", "K2", "K3", "K4", "K5")}
    for i, d in enumerate(days):
        if i < 60:
            continue
        if _ch(hy, i, 5) <= -0.015:
            KD["K1"].add(d)
        if _dd(hy, i, 20) <= -0.02:
            KD["K2"].add(d)
        if _dd(ig, i, 60) <= -0.02:
            KD["K3"].add(d)
        if sdd20[d] <= -0.07 and _dd(hy, i, 20) <= -0.01:
            KD["K4"].add(d)
        if _dd(_bk, i, 20) <= -0.015:
            KD["K5"].add(d)
    # K4 の数値をずらした形の確かめ（2026-10-17）: K4_s{SOXの下げ%}_h{HYG/IEIの下げ‰}。s0 は SOX の条件なし、h0 は社債の条件なし
    K4G = {}
    for sv_ in (0.0, 0.05, 0.07, 0.10):
        for hv_ in (0.0, 0.005, 0.01, 0.015):
            if (sv_ == 0.0 and hv_ == 0.0) or (sv_ == 0.0 and hv_ != 0.01) or (hv_ == 0.0 and sv_ != 0.07):
                continue
            K4G[f"K4_s{round(sv_ * 100)}_h{round(hv_ * 1000)}"] = (sv_, hv_)
    for k_, (sv_, hv_) in K4G.items():
        KD[k_] = {d for i, d in enumerate(days) if i >= 60 and (sv_ == 0.0 or sdd20[d] <= -sv_) and (hv_ == 0.0 or _dd(hy, i, 20) <= -hv_)}
    KN = {"K1": "ハイイールド債の急な下げ（HYG/IEI が5取引日で−1.5%以上）",
          "K2": "ハイイールド債のじわじわ下げ（HYG/IEI が直近20取引日の最高値から−2%以上）",
          "K3": "投資適格債も下げる（LQD/IEF が直近60取引日の最高値から−2%以上）",
          "K4": "株と社債が一緒に下げる（SOXが直近20取引日の最高値から−7%以上、かつ HYG/IEI が直近20取引日の最高値から−1%以上）",
          "K5": "ローンの下げ（BKLN が直近20取引日の最高値から−1.5%以上）"}
    for k_, (sv_, hv_) in K4G.items():
        KN[k_] = "K4の数値違い: " + "、かつ".join(([f"SOXが直近20取引日の最高値から−{sv_ * 100:g}%以上"] if sv_ else []) + ([f"HYG/IEI が直近20取引日の最高値から−{hv_ * 100:g}%以上"] if hv_ else []))
    MAC = macro_sets(days, cache)   # 金利・インフレの局面（2026-10-25）
    MACN = {"M_rate": "10年金利が上昇局面（終値が50日線より上で、50日線が上向き）",
            "M_cpi": "物価の伸びの再加速（CPI前年比が3か月前より高い。発表後の数字）",
            "M_stag": "物価の伸びの再加速＋雇用の伸び（3か月平均）が10万人未満",
            "M_rate100": "10年金利が上昇局面（終値が100日線より上で、100日線が上向き。数値違い）",
            "M_rate20d": "10年金利が20取引日前より高い（数値違い）",
            "M_cpi35": "物価（CPI前年比）が3.5%以上で再加速",
            "M_pay100": "雇用の伸び（3か月平均）が10万人未満"}
    for k_, v_ in MAC.items():
        KD[k_] = v_
        KN[k_] = MACN[k_]
    # 2026-11-03 ユーザーの指示「今回のような特殊な下落局面で対策して欲しい」: 特殊な下げ＝SOXが直近60取引日の最高値から−X%以下、かつ
    # ①下げの前の1年（60取引日前までの250取引日）のSOXの上げが+80%以上 ②雇用の伸びが10万人未満 ③物価3.5%以上で再加速 のうち2つ以上。
    # 一度なったら、SOXの終値が50日線より上で50日線が10取引日前より上になるまで続く。1994年〜のSOXでは、この形の後に長い下げが多かった
    # 2026-11-03 ユーザーの指示「途中でトレンド転換を感知したらテーマの外を売って87銘柄に戻せば年率上がるのでは？」: 戻す合図の速さを変える。
    #   x50: 終値が50日線より上で50日線が10取引日前より上で終わる（最初の形）。x20・x5: 終値が20日線・5日線より上で終わり、
    #   終値がその線より下で、特殊な下げの条件（SOXの下げと条件2つ以上）がそろうと、また始まる。SPEND は特殊な下げが終わった日（引けで判定）
    SPEND = {}
    SPIX = {d: k for k, d in enumerate(days)}
    for th_, x_n in ((0.15, 50), (0.20, 50), (0.15, 20), (0.15, 5)):
        on_, sp_, end_ = False, set(), set()
        for k in range(320, len(days)):
            x_ = _sxl[k - 310:k + 1]
            if None in x_:
                continue
            m_ = sum(_sxl[k - x_n + 1:k + 1]) / x_n
            mp_ = sum(_sxl[k - 59:k - 9]) / 50
            if not on_:
                n_ = int(_sxl[k - 60] / _sxl[k - 310] - 1 >= 0.8) + int(days[k] in MAC["M_pay100"]) + int(days[k] in MAC["M_cpi35"])
                if _sxl[k] / max(_sxl[k - 59:k + 1]) - 1 <= -th_ and n_ >= 2 and (x_n == 50 or _sxl[k] < m_):
                    on_ = True
            elif (_sxl[k] > m_ > mp_) if x_n == 50 else (_sxl[k] > m_):
                on_ = False
                end_.add(days[k])
            if on_:
                sp_.add(days[k])
        nm_ = f"sp{int(th_ * 100)}" + ("" if x_n == 50 else f"x{x_n}")
        SKIPSET[nm_] = sp_
        SPEND[nm_] = end_
        print(f"特殊な下げ（SOX −{th_:.0%}、戻す: {x_n}日線）の日: 2015年〜 {sum(1 for d in sp_ if d >= '2015-01-01')}日、" + "・".join(sorted({d[:7] for d in sp_}))
              + f"、終わった日 {sorted(d for d in end_ if d >= '2026-01-01')}", file=sys.stderr)
    KD["NOT_ETFUP"] = {d for d in days if d not in up}   # S&P500（SPY）が100日線で「上昇」でない日（案1で2倍ETFを使わない日）
    KN["NOT_ETFUP"] = "S&P500（SPY）が20週線（100日線）で上昇の局面でない日"
    _gvx = bl.load_prices(cache, "^VIX")
    VIXC, _lv = {}, None
    _vm = dict(zip(_gvx["date"], _gvx["c"]))
    for d in days:
        _lv = _vm.get(d, _lv)
        VIXC[d] = _lv
    def k_until(k):
        """判定の日から、HYG/IEI の終値が10日線を上回る日（判定の日でない）まで（その日を含まない）の日の集合"""
        out, on = set(), False
        for i, d in enumerate(days):
            if d in KD[k]:
                on = True
            if on:
                w_ = [v for v in hy[max(0, i - 9):i + 1] if v]
                if d not in KD[k] and hy[i] and len(w_) == 10 and hy[i] > sum(w_) / 10:
                    on = False
                else:
                    out.add(d)
        return out
    KU = {k: k_until(k) for k in KD}
    # 2026-11-08 ユーザーの指示「7月の下げと今の下げは同じ扱いなのですか？…厳密に検証して」→「全て検証して」（tools/episode_features.py）:
    # SOXの大きな下げの種類。警報の日＝SOXが直近60取引日の最高値から−15%以下になった最初の日（前の警報の後、−5%以内まで戻ってからを新しい回とする）。
    # 警報の日の引けで種類を決め、当てはまれば、SOXの終値が50日線より上で50日線が10取引日前より上になるまで続く（特殊な下げと同じ終わり方）。
    #   epall: すべての下げ、epcalm: 静かな下げ（VIX 25未満・S&P500（SPY）の60取引日の高値からの下げが−6%より浅い）、
    #   epcred: 信用の悪化（HYG/IEI が20取引日の高値から−1.5%以下）、ep2nd: 前の警報から126取引日以内の2回目の下げ
    _spl = [_spm.get(d) for d in days]
    for d_i in range(1, len(days)):
        if _spl[d_i] is None:
            _spl[d_i] = _spl[d_i - 1]
    EPALERT = {}
    _armed, _alerts = True, []
    for k in range(70, len(days)):
        if None in _sxl[k - 59:k + 1]:
            continue
        x_ = _sxl[k] / max(_sxl[k - 59:k + 1]) - 1
        if x_ > -0.05:
            _armed = True
        if x_ <= -0.15 and _armed:
            _armed = False
            w_ = [v for v in hy[k - 19:k + 1] if v]
            hdd_ = hy[k] / max(w_) - 1 if hy[k] and len(w_) == 20 else None
            sw_ = [v for v in _spl[k - 59:k + 1] if v]
            sdd_ = _spl[k] / max(sw_) - 1 if _spl[k] and sw_ else 0.0
            vx_ = VIXC.get(days[k]) or 0.0
            up1_ = _sxl[k - 60] / _sxl[k - 310] - 1 if k >= 310 and _sxl[k - 310] and _sxl[k - 60] else 0.0
            EPALERT[days[k]] = {"all": True, "calm": vx_ < 25 and sdd_ > -0.06, "cred": hdd_ is not None and hdd_ <= -0.015,
                                "2nd": any(k - j <= 126 for j in _alerts), "big50": up1_ >= 0.5 and vx_ < 25, "big80": up1_ >= 0.8 and vx_ < 25}
            _alerts.append(k)
    #   big50・big80: 大きな上げの後の静かな下げ（警報の日の60取引日前までの250取引日のSOXの上げが+50%・+80%以上、VIX 25未満）。
    #   1995年〜のSOXでは、+80%以上の4回すべてで120取引日後も下（大きな上げの後は50日線がずっと下にあるので、
    #   いったん50日線を下回ってから上向きの50日線を上回るまで続ける）
    for g_ in ("all", "calm", "cred", "2nd", "big50", "big80"):
        on_, set_, below_ = False, set(), False
        for k in range(70, len(days)):
            if None in _sxl[k - 59:k + 1]:
                continue
            m_ = sum(_sxl[k - 49:k + 1]) / 50
            mp_ = sum(_sxl[k - 59:k - 9]) / 50
            if on_ and _sxl[k] < m_:
                below_ = True
            if days[k] in EPALERT and EPALERT[days[k]][g_]:
                on_, below_ = True, False   # 警報の日の後に50日線を下回ってから（指数で数えたときと同じ）
            elif on_ and _sxl[k] > m_ > mp_ and (below_ or not g_.startswith("big")):
                on_ = False
            if on_:
                set_.add(days[k])
        SKIPSET["ep" + g_] = set_
        print(f"SOXの下げの種類 {g_}: 警報の日 " + "・".join(d for d, v in EPALERT.items() if v[g_] and d >= "2015-01-01")
              + f"、2015年〜 {sum(1 for d in set_ if d >= '2015-01-01')}日", file=sys.stderr)
    # 2026-11-08 ユーザーの指示「はいテストして」（7月と今の違い＝ツールが買う強い銘柄そのものが崩れたか）: 主導株＝その日のRSの上位10銘柄
    # （87銘柄ならテーマ監視銘柄、全業種ならAI関連の業種のS&P500構成銘柄）。L50＝そのうち50日線より下の割合、LDD＝20取引日の高値からの下げの中央値。
    # 引けで判定。ldr50＝L50が50%以上の日、epldr50＝SOXの下げの間（epall）でL50が50%以上の日、epldd10＝SOXの下げの間でLDDが−10%以下の日
    _lu = sorted(W87G) if W87G else _ais
    _lpos = {s_: {d: k for k, d in enumerate(data[s_]["date"])} for s_ in _lu}
    L50, LDD = {}, {}
    for d in days:
        rk_ = []
        for s_ in _lu:
            k = _lpos[s_].get(d)
            if k is None or k < 50 or (not W87G and not _im2(_mem2[s_], d)):
                continue
            r_ = data[s_]["rs"][k]
            if r_ is not None:
                rk_.append((r_, s_, k))
        rk_.sort(reverse=True)
        top_ = rk_[:10]
        if len(top_) < 10:
            continue
        b_, dd_ = 0, []
        for _, s_, k in top_:
            c_ = data[s_]["c"]
            b_ += c_[k] < sum(c_[k - 49:k + 1]) / 50
            dd_.append(c_[k] / max(c_[k - 19:k + 1]) - 1)
        L50[d], LDD[d] = b_ / 10, sorted(dd_)[4:6][0] / 2 + sorted(dd_)[4:6][1] / 2
    # 2026-11-11 ユーザーの指示「2バックテストして」（SOXが大きく下げた後に急に戻ったら、戻りの強いテーマ株を買う）:
    # 引き金＝SOXが直近60取引日の最高値から dd 以下の安値（直近10取引日の最安値）をつけ、nd 取引日以内にその安値から +up 以上戻った日（前の引き金から40取引日以上）。
    # その日の引けで、テーマの銘柄（87銘柄ならテーマ監視銘柄、全業種ならAI関連の業種のS&P500構成銘柄。株価5ドル以上）を
    # SOXの安値の日からの上昇率（rank="reb"）かRS（rank="rs"、比べる用）の高い順に ntop 銘柄選び、翌取引日の寄り付きで一番先に買う。
    # 売り: 日中に買値の −stop で損切り、exit_="ma20"（5取引日たってから終値が20日線の下）・"ma50"（10取引日たってから50日線の下）なら翌日の寄り付き、
    # "none" なら maxhold 取引日目の寄り付き。最長 maxhold 取引日
    def _reb_trig(dd_th, up_th, nd):
        out, last = [], -999
        for k in range(60, nD - 1):
            w_ = _sxl[k - 59:k + 1]
            if None in w_:
                continue
            if _sxl[k] / max(w_) - 1 <= dd_th and _sxl[k] == min(x for x in _sxl[max(0, k - 10):k + 1] if x):
                j = next((j for j in range(k + 1, min(k + 1 + nd, nD)) if _sxl[j] and _sxl[j] >= _sxl[k] * (1 + up_th)), None)
                if j is not None and k - last > 40:
                    out.append((k, j))
                    last = k
        return out
    REBT = {"A": _reb_trig(-0.25, 0.10, 3), "B": _reb_trig(-0.20, 0.08, 5), "C": _reb_trig(-0.15, 0.07, 5)}
    for k_, v_ in REBT.items():
        print(f"戻りの引き金 {k_}: " + "・".join(days[j] for _, j in v_ if days[j] >= "2015-01-01"), file=sys.stderr)
    _rebc = {}
    def rebound_trades(key, ntop, exit_, maxhold, rank="reb", stop=0.15):
        ck_ = (key, ntop, exit_, maxhold, rank, stop)
        if ck_ in _rebc:
            return _rebc[ck_]
        out_ = []
        for kl, j in REBT[key]:
            d, dl = days[j], days[kl]
            cand = []
            for s_ in _lu:
                p_ = _lpos[s_]
                a_, b_ = p_.get(dl), p_.get(d)
                if a_ is None or b_ is None or b_ + 1 >= len(data[s_]["date"]) or (not W87G and not _im2(_mem2[s_], d)):
                    continue
                c_ = data[s_]["c"]
                if c_[b_] < 5:
                    continue
                m_ = c_[b_] / c_[a_] - 1 if rank == "reb" else (data[s_]["rs"][b_] or 0)
                cand.append((m_, s_, b_))
            cand.sort(reverse=True)
            for m_, s_, b_ in cand[:ntop]:
                S_ = data[s_]
                i0 = b_ + 1
                o0 = S_["o"][i0]
                if not o0:
                    continue
                pv_, out_d, stp = {}, None, False
                for i in range(i0, min(len(S_["date"]), i0 + maxhold + 1)):
                    dd_ = S_["date"][i]
                    if i > i0:
                        held_ = i - 1 - i0
                        c20 = sum(S_["c"][i - 20:i]) / 20 if i >= 20 else None
                        c50 = sum(S_["c"][i - 50:i]) / 50 if i >= 50 else None
                        ex_ = (exit_ == "ma20" and held_ >= 5 and c20 and S_["c"][i - 1] < c20) or (exit_ == "ma50" and held_ >= 10 and c50 and S_["c"][i - 1] < c50) \
                            or i == i0 + maxhold
                        if ex_:
                            pv_[dd_] = (1 - COST) * S_["o"][i] / o0 * (1 - COST)
                            out_d = dd_
                            break
                    if S_["l"][i] <= o0 * (1 - stop):
                        px_ = min(S_["o"][i], o0 * (1 - stop)) if i > i0 else o0 * (1 - stop)
                        pv_[dd_] = (1 - COST) * px_ / o0 * (1 - COST)
                        out_d, stp = dd_, True
                        break
                    pv_[dd_] = (1 - COST) * S_["c"][i] / o0
                if out_d is None:
                    out_d = max(pv_)
                out_.append({"sym": s_, "in": S_["date"][i0], "out": out_d, "path": dict(pv_), "rule": "Y", "ret": pv_[out_d] - 1,
                             "s50": 0.0, "rs": 999, "ai": True, "first": True, "s2": False, "sd": d, "x": None,
                             "stopped": stp, "ichi": True, "reg": 0.0, "dh20": 0.0, "dh60": 0.0, "dh252": 0.0})
        if W87G is not None or True:
            print(f"戻りの買い {ck_}: " + "、".join(f"{t['in']} {t['sym']} {t['ret'] * 100:+.0f}%" for t in out_ if t["in"] >= "2015-01-01"), file=sys.stderr)
        _rebc[ck_] = out_
        return out_
    # 2026-11-12 ユーザーの指示「上昇相場だけではなく、上昇相場の時も買うです。また今回のAMDのような一人勝ちを狙うべきです。臨機応変に対応して。
    # …その時々の状況に応じて最善のルールを選択できるようなルールにしてテストして」: 新しい買いの合図（テーマの銘柄）
    #   J: 銘柄が上昇相場（終値 > 50日線 > 200日線・50日線が20取引日前より2%以上高い・ADX≧20）に入った日（前の取引日は上昇相場でない）
    #   Z1: 一人勝ち（逆行高）。SOXが50日線より下の日に、銘柄は50日線より上で50日線が10取引日前より上、終値が20取引日の最高値
    #   Z2: 一人勝ち（短い期間）。直近10取引日でSOXが0%以下、銘柄が+10%以上かつSOXより15ポイント以上強く、終値が10取引日の最高値
    # 翌取引日の寄り付きで買う。売り: 日中に買値の−15%で損切り、J・Z1は終値が50日線の下（5取引日たってから）、Z2は20日線の下で翌日の寄り付き。最長120取引日
    _sxs = [sum(x for x in _sxl[max(0, k - 49):k + 1] if x) / 50 if k >= 49 and None not in _sxl[k - 49:k + 1] else None for k in range(nD)]
    _NH = {}
    def news_flag(sym, d):
        """(個別の悪材料, 業界全体の悪材料)。合図の日を含む7日（暦日）の見出し。業界全体＝その7日に悪材料の見出しがある87銘柄の数が、その年の日の上位20%"""
        if not _NH:
            h_ = json.load(open(os.path.expanduser("~/.cache/stock_backtest/news/history_87.json")))
            _NH["bad"] = {s_: sorted(v) for s_, v in h_["bad"].items()}
            _NH["start"] = h_["weeks"][0]
            per_day = {}
            for s_, ds in _NH["bad"].items():
                for x in ds:
                    per_day.setdefault(x, set()).add(s_)
            import datetime as _dt2
            d0, d1 = _dt2.date.fromisoformat(h_["weeks"][0]), _dt2.date.fromisoformat(h_["weeks"][-1]) + _dt2.timedelta(days=6)
            cnt, cur = {}, d0 + _dt2.timedelta(days=6)
            while cur <= d1:
                ss = set()
                for k in range(7):
                    ss |= per_day.get((cur - _dt2.timedelta(days=k)).isoformat(), set())
                cnt[cur.isoformat()] = len(ss)
                cur += _dt2.timedelta(days=1)
            thy_ = {}   # 年ごとの上位20%（見出しの取れ方が新しい年ほど多いため、年ごとに線を引く）
            for y_ in {d_[:4] for d_ in cnt}:
                v_ = sorted(c_ for d_, c_ in cnt.items() if d_[:4] == y_)
                thy_[y_] = max(1, v_[int(len(v_) * 0.8)])
            _NH["cnt"], _NH["thy"] = cnt, thy_
            print(f"見出しの悪材料: 業界全体の悪材料の線（年ごと、7日に何銘柄以上）{dict(sorted(thy_.items()))}", file=sys.stderr)
        if d < _NH["start"]:
            return (False, False)
        import datetime as _dt2, bisect as _bs3
        lo = (_dt2.date.fromisoformat(d) - _dt2.timedelta(days=6)).isoformat()
        ds = _NH["bad"].get(sym, [])
        i = _bs3.bisect_left(ds, lo)
        ind_ = i < len(ds) and ds[i] <= d
        return (ind_, _NH["cnt"].get(d, 0) >= _NH["thy"].get(d[:4], 99))
    _sigc, _BOOK = {}, {}
    def sig_trades(kind, prio_hi=True):
        ck_ = (kind, prio_hi)
        if ck_ in _sigc:
            return _sigc[ck_]
        out_ = []
        for s_ in _lu:
            S_ = data[s_]
            c_, n_ = S_["c"], len(S_["c"])
            cs_ = [0.0]
            for x in c_:
                cs_.append(cs_[-1] + (x or 0.0))
            ma = lambda k, n: (cs_[k + 1] - cs_[k + 1 - n]) / n if k + 1 - n >= 0 else None
            adx_ = S_.get("adx14") or [None] * n_
            def up_(k):
                if k < 220:
                    return False
                m50, m200, m50p = ma(k, 50), ma(k, 200), ma(k - 20, 50)
                return c_[k] > m50 > m200 and m50 >= m50p * 1.02 and (adx_[k] is None or adx_[k] >= 20)
            busy = -1
            if kind == "AV":   # アンカードVWAP（典型価格×出来高の累計 ÷ 出来高の累計）を作るための累計
                h_a, l_a, v_a = S_["h"], S_["l"], S_.get("v") or [0] * n_
                ctv_, cvv_ = [0.0], [0.0]
                for i in range(n_):
                    vv_ = v_a[i] or 0
                    ctv_.append(ctv_[-1] + ((h_a[i] or 0) + (l_a[i] or 0) + (c_[i] or 0)) / 3 * vv_)
                    cvv_.append(cvv_[-1] + vv_)
                avw = lambda a, k: (ctv_[k + 1] - ctv_[a]) / (cvv_[k + 1] - cvv_[a]) if cvv_[k + 1] - cvv_[a] > 0 else None
                rs_a = S_.get("rs") or [None] * n_
            anc_ = None
            for k in range(221, n_ - 1):
                if k <= busy:
                    continue
                d = S_["date"][k]
                kd = di.get(d)
                if kd is None or d < "2014-06-01" or c_[k] < 5 or (not W87G and not _im2(_mem2[s_], d)):
                    continue
                if kind == "J":
                    hit = up_(k) and not up_(k - 1)
                elif kind == "AV":
                    # 2026-12-12 ユーザーの指示「全て検証してみて」（案4）: マーティン・ルック（全米投資選手権）の押し目の買い方を、日足で決めた形。
                    # 上昇トレンドの強い銘柄（終値＞50日線＞200日線・50日線が20取引日前より上・RS≧80・直近20取引日に60日の高値）が、
                    # 直近20取引日の最高値から5%以上押し、直近60取引日の一番安い日（15取引日以上前）から引いたアンカードVWAPに
                    # 安値で1%以内まで近づき、終値はその上で引けた日。翌日の寄り付きで買う
                    m50, m200, m50p = ma(k, 50), ma(k, 200), ma(k - 20, 50)
                    hit = False
                    if m50 and m200 and m50p and c_[k] > m50 > m200 and m50 >= m50p and (rs_a[k] or 0) >= 80 \
                            and max(h_a[k - 19:k + 1]) >= max(h_a[k - 59:k + 1]) and c_[k] <= max(c_[k - 19:k + 1]) * 0.95:
                        a_ = min(range(k - 59, k + 1), key=lambda j: l_a[j])
                        av_ = avw(a_, k) if k - a_ >= 15 else None
                        hit = bool(av_ and l_a[k] <= av_ * 1.01 and c_[k] >= av_)
                        anc_ = a_
                elif kind == "Z1":
                    hit = _sxs[kd] is not None and _sxl[kd] < _sxs[kd] and c_[k] > ma(k, 50) > ma(k - 10, 50) and c_[k] >= max(c_[k - 19:k + 1])
                else:
                    if kd < 10 or not _sxl[kd] or not _sxl[kd - 10]:
                        continue
                    sx10, st10 = _sxl[kd] / _sxl[kd - 10] - 1, c_[k] / c_[k - 10] - 1
                    hit = sx10 <= 0 and st10 >= 0.10 and st10 - sx10 >= 0.15 and c_[k] >= max(c_[k - 9:k + 1])
                if not hit:
                    continue
                i0 = k + 1
                o0 = S_["o"][i0]
                if not o0:
                    continue
                pv_, out_d, stp = {}, None, False
                for i in range(i0, min(n_, i0 + 121)):
                    dd_ = S_["date"][i]
                    if i > i0:
                        held_ = i - 1 - i0
                        mm = ma(i - 1, 20 if kind == "Z2" else 50)
                        # AV: 終値がアンカードVWAP（買った合図と同じ起点）の3%下を割ったら、翌日の寄り付きで売る（損を小さく抑える、ルックの考え方）
                        av_brk = kind == "AV" and (lambda x_: x_ is not None and c_[i - 1] < x_ * 0.97)(avw(anc_, i - 1))
                        if av_brk or (held_ >= 5 and mm and c_[i - 1] < mm) or i == i0 + 120:
                            pv_[dd_] = (1 - COST) * S_["o"][i] / o0 * (1 - COST)
                            out_d = dd_
                            break
                    if S_["l"][i] <= o0 * 0.85:
                        px_ = min(S_["o"][i], o0 * 0.85) if i > i0 else o0 * 0.85
                        pv_[dd_] = (1 - COST) * px_ / o0 * (1 - COST)
                        out_d, stp = dd_, True
                        break
                    pv_[dd_] = (1 - COST) * c_[i] / o0
                if out_d is None:
                    out_d = max(pv_)
                busy = S_["date"].index(out_d) if out_d in S_["date"][i0:i0 + 125] else k
                out_.append({"sym": s_, "in": S_["date"][i0], "out": out_d, "path": dict(pv_), "rule": {"J": "J", "Z1": "Z", "Z2": "Z", "AV": "AV"}[kind], "ret": pv_[out_d] - 1,
                             "s50": 0.0, "rs": (999 if prio_hi else (S_["rs"][k] or 0)), "ai": True if prio_hi else (ind.get(s_) in AI), "first": True, "s2": False,
                             "sd": d, "x": None, "stopped": stp, "ichi": True, "reg": 0.0, "dh20": 0.0, "dh60": 0.0, "dh252": 0.0})
        rr_ = [t["ret"] for t in out_ if t["sd"] >= "2015-01-01"]
        print(f"新しい合図 {kind}: 2015年〜 {len(rr_)}件、勝ち {sum(1 for x in rr_ if x > 0)}、1回平均 {sum(rr_) / max(1, len(rr_)) * 100:+.2f}%", file=sys.stderr)
        _sigc[ck_] = out_
        return out_
    # 状況に応じてルールを選ぶ（後知恵なし: その合図の日より前に売り終わった売買だけを使う）。合図の日のSOXの局面＝50日線より上か下 × 50日線が10取引日前より上か下
    def sox_reg(d):
        k = di.get(d)
        if k is None or k < 60 or _sxs[k] is None or _sxs[k - 10] is None or not _sxl[k]:
            return "?"
        return ("上" if _sxl[k] > _sxs[k] else "下") + ("↑" if _sxs[k] > _sxs[k - 10] else "↓")
    def adapt_filter(trs, mode, n_, keep_prio=False):
        """mode="roll": そのルールの、合図の日より前の n_ 取引日に売り終わった売買の平均がプラスなら買う（10件未満なら買う）。
        mode="reg": そのルールの、同じSOXの局面で出て合図の日より前に売り終わった全部の売買の平均がプラスなら買う（n_ 件未満なら買う）。
        keep_prio=True なら買うのは止めず、平均の高いルールを先に買う（t["aprio"]）"""
        import bisect as _bs
        hist = {}
        for t in trs:
            if t.get("ghost") or t["rule"] in ("S", "R"):
                continue
            key = (t["rule"], sox_reg(t["sd"])) if mode == "reg" else t["rule"]
            hist.setdefault(key, []).append((t["out"], t["ret"]))
        if mode == "reg" and not _sigc.get("_regshown"):   # 確かめる用: ルール×SOXの局面ごとの、2015年〜の合図の1回平均（全部の期間。後知恵ありの表示だけ）
            _sigc["_regshown"] = True
            rows_ = {}
            for (r_, g_), v in hist.items():
                vv = [x for o, x in v if o >= "2015-01-01"]
                if vv:
                    rows_.setdefault(r_, {})[g_] = (len(vv), sum(vv) / len(vv))
            print("ルール×SOXの局面（上・下＝50日線より上・下、↑↓＝50日線の向き）の1回平均: " + "／".join(
                f"{r_}: " + "、".join(f"{g_} {m_ * 100:+.1f}%（{n_}件）" for g_, (n_, m_) in sorted(v.items())) for r_, v in sorted(rows_.items())), file=sys.stderr)
        cum = {}
        for key, v in hist.items():
            v.sort()
            outs = [o for o, _ in v]
            cs = [0.0]
            for _, r_ in v:
                cs.append(cs[-1] + r_)
            cum[key] = (outs, cs)
        res = []
        for t in trs:
            if t["rule"] in ("S", "R"):
                res.append(t)
                continue
            key = (t["rule"], sox_reg(t["sd"])) if mode == "reg" else t["rule"]   # 約定しなかった指値（ghost）も同じ判定で注文を出すかを決める
            outs, cs = cum.get(key, ([], [0.0]))
            j = _bs.bisect_left(outs, t["sd"])   # 合図の日より前に売り終わった売買
            if mode == "roll":
                k0 = di.get(t["sd"], 0)
                lo_d = days[max(0, k0 - n_)]
                i = _bs.bisect_left(outs, lo_d)
                cnt, sm = j - i, cs[j] - cs[i]
                ok = cnt < 10 or sm > 0
            else:
                cnt, sm = j, cs[j]
                ok = cnt < n_ or sm > 0
            if keep_prio:
                res.append({**t, "aprio": -(sm / cnt) if cnt else 0.0})
            elif ok:
                res.append(t)
        return res
    SKIPSET["ldr50"] = {d for d, v in L50.items() if v >= 0.5}
    SKIPSET["epldr50"] = {d for d in SKIPSET["ldr50"] if d in SKIPSET["epall"]}
    SKIPSET["epldd10"] = {d for d, v in LDD.items() if v <= -0.10 and d in SKIPSET["epall"]}
    LDRSELL = {}
    for k_ in ("epldr50", "epldd10"):   # なった日（前の取引日はなっていない）の翌取引日の寄り付きで、持っているテーマ株を売る
        st_ = [i for i in range(1, len(days)) if days[i] in SKIPSET[k_] and days[i - 1] not in SKIPSET[k_]]
        LDRSELL[k_] = {days[i + 1] for i in st_ if i + 1 < len(days)}
    for k_ in ("ldr50", "epldr50", "epldd10"):
        print(f"主導株 {k_}: 2015年〜 {sum(1 for d in SKIPSET[k_] if d >= '2015-01-01')}日", file=sys.stderr)
    # 2026-12-04 ユーザーの指示「どんどん検証して」: 強かった銘柄（60取引日前にRS80以上）のうち50日線の下の割合（後知恵なし。RSはその日の順位）
    _cols = {}
    for s_, S_ in data.items():
        if not S_.get("rs"):
            continue
        c_ = S_["c"]
        csum, m50_ = 0.0, []
        for k_ in range(len(c_)):
            csum += c_[k_] or 0.0
            if k_ >= 50:
                csum -= c_[k_ - 50] or 0.0
            m50_.append(csum / 50 if k_ >= 49 else None)
        _cols[s_] = {d_: (c_[k_], m50_[k_], S_["rs"][k_]) for k_, d_ in enumerate(S_["date"]) if d_ >= "2014-01-01"}
    _L80, _L80T = {}, {}
    for k_ in range(60, len(days)):
        d_, d60 = days[k_], days[k_ - 60]
        n1 = b1 = n2 = b2 = 0
        for s_, mp in _cols.items():
            a0, a1 = mp.get(d60), mp.get(d_)
            if not a0 or not a1 or a0[2] is None or a0[2] < 80 or a1[0] is None or a1[1] is None:
                continue
            bl_ = a1[0] < a1[1]
            n1 += 1
            b1 += bl_
            if ind.get(s_) in AI:
                n2 += 1
                b2 += bl_
        if n1 >= 20:
            _L80[d_] = b1 / n1
        if n2 >= 10:
            _L80T[d_] = b2 / n2
    _sxp = bl.load_prices(cache, "^SOX")
    _sxc = _sxp["c"]
    _sxm = [sum(_sxc[i - 49:i + 1]) / 50 if i >= 49 else None for i in range(len(_sxc))]
    _sx50dn = {_sxp["date"][i] for i in range(60, len(_sxc)) if _sxm[i] and _sxm[i - 10] and _sxc[i] < _sxm[i] < _sxm[i - 10]}
    SKIPSET["l80sox"] = {d for d, v in _L80.items() if v >= 0.6 and d in _sx50dn}
    SKIPSET["l80th"] = {d for d, v in _L80T.items() if v >= 0.6}
    SKIPSET["l80thsox"] = {d for d in SKIPSET["l80th"] if d in _sx50dn}
    for k_ in ("l80sox", "l80th", "l80thsox"):
        st_ = [i for i in range(1, len(days)) if days[i] in SKIPSET[k_] and days[i - 1] not in SKIPSET[k_]]
        LDRSELL[k_] = {days[i + 1] for i in st_ if i + 1 < len(days)}
        print(f"強かった銘柄の崩れ {k_}: 2015年〜 {sum(1 for d in SKIPSET[k_] if d >= '2015-01-01')}日", file=sys.stderr)
    # 2026-11-08 ユーザーの指示「テストして」（7月は大手の決算が下げを止め、今回は大手の決算が下げの原因になった）:
    # 大手4社（MSFT・GOOGL・AMZN・META）の決算の翌取引日の値動き（決算の日の終値→翌日の終値。4社とも引け後に発表）。
    # 決算の季節＝前の決算から20取引日以上あいたら新しい季節。e2n＝その季節で2社目が−5%以下になった日、
    # eavg＝4社がそろった日に4社の平均が−3%以下。その日の引けで判定し、その日から20・60取引日
    _ej = json.load(open(os.path.join(cache, "earnings.json")))
    _rx = []
    for s_ in ("MSFT", "GOOGL", "AMZN", "META"):
        g_ = load_prices(cache, s_)
        gp_ = {d: k for k, d in enumerate(g_["date"])}
        for d0, _ in _ej.get(s_, []):
            if d0 < "2014-06-01" or d0 not in gp_ or gp_[d0] + 1 >= len(g_["date"]):
                continue
            k = gp_[d0]
            d1 = g_["date"][k + 1]
            if d1 in di:
                _rx.append((d1, s_, g_["c"][k + 1] / g_["c"][k] - 1))
    _rx.sort()
    _seas, _cur = [], []
    for r_ in _rx:
        if _cur and di[r_[0]] - di[_cur[-1][0]] > 20:
            _seas.append(_cur)
            _cur = []
        _cur.append(r_)
    if _cur:
        _seas.append(_cur)
    E2N, EAVG = set(), set()
    for sz_ in _seas:
        bad_ = [r_ for r_ in sz_ if r_[2] <= -0.05]
        if len(bad_) >= 2:
            E2N.add(bad_[1][0])
        if len({r_[1] for r_ in sz_}) == 4 and sum(r_[2] for r_ in sz_) / len(sz_) <= -0.03:
            EAVG.add(sz_[-1][0])
    # 線と長さを変えた確かめ（平均 −2%・−4%、10・40取引日）
    EAVGT = {}
    for th_ in (0.02, 0.03, 0.04):
        EAVGT[th_] = {sz_[-1][0] for sz_ in _seas if len({r_[1] for r_ in sz_}) == 4 and sum(r_[2] for r_ in sz_) / len(sz_) <= -th_}
    for nm_, src_, n_ in (("e2n20", E2N, 20), ("eavg20", EAVG, 20), ("eavg60", EAVG, 60), ("eavg2_20", EAVGT[0.02], 20), ("eavg4_20", EAVGT[0.04], 20),
                          ("eavg10", EAVG, 10), ("eavg40", EAVG, 40),
                          # 2026-12-05: 決算㉘の線と長さの近くを確かめる（たまたまの数字かどうか）
                          ("eavg2_40", EAVGT[0.02], 40), ("eavg4_40", EAVGT[0.04], 40), ("eavg2_60", EAVGT[0.02], 60), ("eavg4_60", EAVGT[0.04], 60),
                          ("eavg30", EAVG, 30), ("eavg50", EAVG, 50)):
        SKIPSET[nm_] = {days[j_] for d in src_ for j_ in range(di[d], min(len(days), di[d] + n_))}
        LDRSELL[nm_] = {days[di[d] + 1] for d in src_ if di[d] + 1 < len(days)}
    # 2026-12-05 ユーザーの指示「検証して」: 最大下落率を決めている2つの下げ（2020年春・2025年春）の始まりに出る合図を探す。
    # どれもその日の引け（FREDは前の日）までに分かる値。「…から10取引日」は合図の日から10取引日の間
    try:
        def _hold(on_days, n_):
            out_ = set()
            for d in on_days:
                if d in di:
                    out_ |= {days[j_] for j_ in range(di[d], min(len(days), di[d] + n_))}
            return out_
        _vx = bl.load_prices(cache, "^VIX")
        _vxm = dict(zip(_vx["date"], _vx["c"]))
        _vv = [_vxm.get(d) for d in days]
        SKIPSET["vix30"] = {d for d, v in zip(days, _vv) if v and v >= 30}
        SKIPSET["vix25"] = {d for d, v in zip(days, _vv) if v and v >= 25}
        SKIPSET["vixj10"] = _hold([days[k] for k in range(5, len(days)) if _vv[k] and _vv[k - 5] and _vv[k] / _vv[k - 5] - 1 >= 0.5], 10)
        for th_ in (40, 50, 60):   # 2026-12-05: VIXの急上昇の線と、その後の日数を変えて確かめる
            on_ = [days[k] for k in range(5, len(days)) if _vv[k] and _vv[k - 5] and _vv[k] / _vv[k - 5] - 1 >= th_ / 100]
            for n_ in (5, 10, 15, 20, 30):   # 20・30 は 2026-12-07（守りを長く持って早めに解く形の確かめ）
                SKIPSET[f"vixj{th_}_{n_}"] = _hold(on_, n_)
        _baa = []
        for r_ in csv.reader(open(os.path.join(os.path.expanduser("~/.cache/stock_backtest/long/index"), "BAA10Y.csv"))):
            try:
                _baa.append((r_[0], float(r_[1])))
            except (ValueError, IndexError):
                pass
        _bd = [x[0] for x in _baa]
        def _baa_at(d, lag=1):
            k_ = bisect.bisect_left(_bd, d) - lag
            return _baa[k_][1] if k_ >= 0 else None
        _bv = [_baa_at(d) for d in days]
        SKIPSET["baa20"] = _hold([days[k] for k in range(20, len(days)) if _bv[k] is not None and _bv[k - 20] is not None and _bv[k] - _bv[k - 20] >= 0.25], 10)
        _sxm = dict(zip(_sxp["date"], _sxc))
        _sv = [_sxm.get(d) for d in days]
        SKIPSET["sox10"] = _hold([days[k] for k in range(10, len(days)) if _sv[k] and _sv[k - 10] and _sv[k] / _sv[k - 10] - 1 <= -0.10], 10)
        SKIPSET["sox15h"] = {days[k] for k in range(60, len(days)) if _sv[k] and max(x for x in _sv[k - 59:k + 1] if x) and _sv[k] / max(x for x in _sv[k - 59:k + 1] if x) - 1 <= -0.15}
        _qq = bl.load_prices(cache, "QQQ")
        _qm = dict(zip(_qq["date"], _qq["c"]))
        _qv = [_qm.get(d) for d in days]
        _q50 = [sum(_qv[k - 49:k + 1]) / 50 if k >= 49 and None not in _qv[k - 49:k + 1] else None for k in range(len(days))]
        SKIPSET["qqq50dn"] = {days[k] for k in range(60, len(days)) if _q50[k] and _q50[k - 10] and _qv[k] < _q50[k] < _q50[k - 10]}
        # 2026-12-12 ユーザーの指示「全て検証してみて」（案3）: オニールのディストリビューション・デー。QQQの終値が前の日より0.2%以上下げ、
        # 出来高が前の日より多い日。25取引日たつか、その日の終値から5%以上上げたら数えない。数が N 以上の日を distN とする（その日の引けで分かる）。
        # 2015年〜で dist5 は約半分の日になる（QQQの出来高は日ごとの増減が大きい）ので、厳しい側（7・8）と、ナスダック総合指数で数える distN も作る
        # dist は QQQ（ETF）の出来高、distI はナスダック総合指数（^IXIC、オニールの元の数え方）の出来高で数える
        for pre_, src_ in (("dist", _qq), ("distI", bl.load_prices(cache, "^IXIC"))):
            _cm = dict(zip(src_["date"], src_["c"]))
            _cv = [_cm.get(d) for d in days]
            _qvol = dict(zip(src_["date"], src_.get("v") or [0] * len(src_["date"])))
            _qvv = [_qvol.get(d) or 0 for d in days]
            _ddset = {k for k in range(1, len(days)) if _cv[k] and _cv[k - 1] and _cv[k] <= _cv[k - 1] * 0.998 and _qvv[k] > _qvv[k - 1] > 0}
            _dcnt = [0] * len(days)
            for k in range(len(days)):
                n_ = 0
                for j_ in range(max(1, k - 24), k + 1):
                    if j_ in _ddset and not any(_cv[x] and _cv[x] >= _cv[j_] * 1.05 for x in range(j_ + 1, k + 1)):
                        n_ += 1
                _dcnt[k] = n_
            for n_ in (4, 5, 6, 7, 8):
                SKIPSET[f"{pre_}{n_}"] = {days[k] for k in range(len(days)) if _dcnt[k] >= n_}
                print(f"守りの合図 {pre_}{n_}: 2015年〜 {sum(1 for d in SKIPSET[f'{pre_}{n_}'] if d >= '2015-01-01')}日", file=sys.stderr)
        SKIPSET["sox50dn"] = set(_sx50dn)
        # 2026-12-07 ユーザーの指示「1と2を検証して」: 守りを早めに解く条件（その日の引けで分かる値）。守りの合図の日と重ねて（&）使う
        _s50 = [sum(_sv[k - 49:k + 1]) / 50 if k >= 49 and None not in _sv[k - 49:k + 1] else None for k in range(len(days))]
        _s20 = [sum(_sv[k - 19:k + 1]) / 20 if k >= 19 and None not in _sv[k - 19:k + 1] else None for k in range(len(days))]
        SKIPSET["soxb50"] = {days[k] for k in range(len(days)) if _s50[k] and _sv[k] < _s50[k]}   # SOXの終値が50日線より下
        SKIPSET["soxb20"] = {days[k] for k in range(len(days)) if _s20[k] and _sv[k] < _s20[k]}   # SOXの終値が20日線より下
        SKIPSET["qqqb50"] = {days[k] for k in range(len(days)) if _q50[k] and _qv[k] < _q50[k]}   # QQQの終値が50日線より下
        SKIPSET["vix20"] = {d for d, v in zip(days, _vv) if v and v >= 20}   # VIXが20以上
        for k_ in ("vix30", "vix25", "vixj10", "baa20", "sox10", "sox15h", "qqq50dn"):
            print(f"守りの合図 {k_}: 2015年〜 {sum(1 for d in SKIPSET[k_] if d >= '2015-01-01')}日", file=sys.stderr)
    except Exception as e_:
        print("守りの合図を作れなかった", e_, file=sys.stderr)
    for spec_ in [x for x in os.environ.get("OPT_FLAGUNION", "").split(";") if "=" in x]:   # 例 "u1=vix30|eavg30"
        nm_, ks_ = spec_.split("=", 1)
        if "&" in ks_:   # 2026-12-07: 重なる日だけ（例 "r1=V60d10e20&soxb50" ＝守りの日のうちSOXが50日線より下の日）
            SKIPSET[nm_] = set.intersection(*[set(SKIPSET[k_]) for k_ in ks_.split("&")])
        else:
            SKIPSET[nm_] = set().union(*[SKIPSET[k_] for k_ in ks_.split("|")])
        print(f"合図の組 {nm_}: 2015年〜 {sum(1 for d in SKIPSET[nm_] if d >= '2015-01-01')}日", file=sys.stderr)
    # 2026-12-12 ユーザーの指示「全て検証してみて」（案1・案2）: 待っている現金の置き場所を、前の日の引けの状態で QQQ・BTAL・現金に切り替える。
    # 置き換える日は、売る分と買う分の手数料（片道0.1%ずつ）を引く。choose(前の日) → "QQQ" | "BTAL" | None（現金）
    FLAGSELL = {}
    def _idle_switch(choose):
        gap_, intra_, prev_ = {}, {}, None
        for k in range(1, nD):
            d, dp = days[k], days[k - 1]
            cur_ = choose(dp)
            if cur_ is not None and cur_ not in IDLE:
                cur_ = None
            f_ = (1 - COST) ** ((prev_ is not None) + (cur_ is not None)) if cur_ != prev_ else 1.0
            gap_[d] = (IDLE[cur_][0].get(d, 1.0) if cur_ else 1.0) * f_
            intra_[d] = IDLE[cur_][1].get(d, 1.0) if cur_ else 1.0
            prev_ = cur_
        return gap_, intra_
    if "BTAL" in IDLE:
        for nm_ in [x for x in os.environ.get("OPT_IDLEFLAG", "").split(",") if x and x in SKIPSET]:   # 守りの日（合図の名前）だけBTAL
            fs_ = SKIPSET[nm_]
            IDLE[f"QQQ_BTAL@{nm_}"] = _idle_switch(lambda dp, fs_=fs_: "BTAL" if dp in fs_ else "QQQ")
            IDLE[f"CASH_BTAL@{nm_}"] = _idle_switch(lambda dp, fs_=fs_: "BTAL" if dp in fs_ else None)
            if "PSQ" in IDLE:   # 2026-12-12 ユーザーの指示「臨機応変に対応できるように検証して」: 守りの日だけ待っている現金をPSQ（ナスダック100の逆）
                IDLE[f"CASH_PSQ@{nm_}"] = _idle_switch(lambda dp, fs_=fs_: "PSQ" if dp in fs_ else None)
        _qq2 = bl.load_prices(cache, "QQQ")
        _q2c = _qq2["c"]
        _q200 = {_qq2["date"][i]: _q2c[i] > sum(_q2c[i - 199:i + 1]) / 200 for i in range(199, len(_q2c))}
        IDLE["QQQ200_BTAL"] = _idle_switch(lambda dp: "QQQ" if _q200.get(dp) else "BTAL")   # 上げ相場（QQQが200日線の上）はQQQ、下げ相場はBTAL
        print(f"待っている現金のBTAL: {len([1 for d in days if d >= '2015-01-01' and not _q200.get(d)])}日（QQQが200日線の下、2015年〜）", file=sys.stderr)
    try:   # 2026-12-12 ユーザーの指示「両方検証して」（案オ）: QQQの終値（下げが続いたかを見る）
        _qq5 = bl.load_prices(cache, "QQQ")
        _qc5 = dict(zip(_qq5["date"], _qq5["c"]))
    except Exception:
        _qc5 = {}
    for nm_ in [x for x in os.environ.get("OPT_IDLEFLAG", "").split(",") if x and x in SKIPSET]:
        # 守りの合図が始まった日（前の取引日は合図なし）の翌取引日の寄り付きで、持っている株を全部売る（port の sell_on）
        fs_ = SKIPSET[nm_]
        FLAGSELL[nm_] = {days[k + 1] for k in range(1, nD - 1) if days[k] in fs_ and days[k - 1] not in fs_}
        print(f"守りの合図 {nm_}: 始まった回数 2015年〜 {sum(1 for d in FLAGSELL[nm_] if d >= '2015-01-01')}回", file=sys.stderr)
        # 案オ: 合図が始まった日 s から5取引日後（s+5）も合図が続き、QQQの終値が s の終値より下なら、s+6 の寄り付きで減らす（すぐに戻った下げでは売らない）
        FLAGSELL[f"{nm_}@続く5"] = {days[k + 6] for k in range(1, nD - 6) if days[k] in fs_ and days[k - 1] not in fs_ and days[k + 5] in fs_
                                    and _qc5.get(days[k]) and _qc5.get(days[k + 5]) and _qc5[days[k + 5]] < _qc5[days[k]]}
        print(f"守りの合図 {nm_}: 5取引日後も続きQQQが下だった回数 2015年〜 {sum(1 for d in FLAGSELL[f'{nm_}@続く5'] if d >= '2015-01-01')}回 "
              + "・".join(sorted(d for d in FLAGSELL[f"{nm_}@続く5"] if d >= "2015-01-01")), file=sys.stderr)
    if os.environ.get("OPT_DUMPFLAGS"):
        json.dump({k_: sorted(d for d in v_ if isinstance(d, str) and d >= "2014-06-01") for k_, v_ in SKIPSET.items() if isinstance(v_, (set, frozenset))},
                  open(os.environ["OPT_DUMPFLAGS"], "w"))
        print("合図の日を書き出した", os.environ["OPT_DUMPFLAGS"], file=sys.stderr)
        sys.exit(0)
    # 2026-11-13 ユーザーの指示「上昇相場でRSIとMACDの関係、MACDだけ、これに良いニュースを混ぜた時にどうなるか…ニュースも業界全体か個別銘柄かで影響力が違う」→「お願いします」:
    # 合図の日の引けの状況（13の切り口）。どれも合図の日の引けまでに分かる値
    _B4 = sorted((sz_[-1][0], sum(r_[2] for r_ in sz_) / len(sz_)) for sz_ in _seas if len({r_[1] for r_ in sz_}) >= 3)
    _B4d = [x[0] for x in _B4]
    _fc, _ec = {}, {}
    def _arrs(sym):
        if sym in _fc:
            return _fc[sym]
        S_ = data[sym]
        c_, h_, l_, v_ = S_["c"], S_["h"], S_["l"], S_.get("v") or [0] * len(S_["c"])
        n_ = len(c_)
        cs_ = [0.0]
        for x in c_:
            cs_.append(cs_[-1] + (x or 0.0))
        ma = lambda k, n: (cs_[k + 1] - cs_[k + 1 - n]) / n if k + 1 - n >= 0 else None
        def ema(x, n):
            out, a, e = [None] * len(x), 2 / (n + 1), None
            for i, y in enumerate(x):
                if y is None:
                    continue
                e = y if e is None else e + a * (y - e)
                out[i] = e
            return out
        e12, e26 = ema(c_, 12), ema(c_, 26)
        mac = [a - b if a is not None and b is not None else None for a, b in zip(e12, e26)]
        sig = ema(mac, 9)
        tr, pdm, mdm = [0.0], [0.0], [0.0]
        for i in range(1, n_):
            tr.append(max(h_[i] - l_[i], abs(h_[i] - c_[i - 1]), abs(l_[i] - c_[i - 1])))
            up, dn = h_[i] - h_[i - 1], l_[i - 1] - l_[i]
            pdm.append(up if up > dn and up > 0 else 0.0)
            mdm.append(dn if dn > up and dn > 0 else 0.0)
        adx = [None] * n_
        if n_ > 30:
            atr, pp, mm, dxs = sum(tr[1:15]), sum(pdm[1:15]), sum(mdm[1:15]), []
            for i in range(15, n_):
                atr, pp, mm = atr - atr / 14 + tr[i], pp - pp / 14 + pdm[i], mm - mm / 14 + mdm[i]
                pdi, mdi = (100 * pp / atr, 100 * mm / atr) if atr else (0, 0)
                dxs.append(100 * abs(pdi - mdi) / (pdi + mdi) if pdi + mdi else 0)
                if len(dxs) >= 14:
                    adx[i] = sum(dxs[-14:]) / 14
        vs_ = [0.0]
        for x in v_:
            vs_.append(vs_[-1] + (x or 0.0))
        ev_ = {}
        S2 = {d: k for k, d in enumerate(S_["date"])}
        for d0, _ in _ej.get(sym, []):
            k = S2.get(d0)
            if k is not None and 1 <= k < n_ - 1 and c_[k - 1]:
                ev_[k + 1] = c_[k + 1] / c_[k - 1] - 1   # 決算の日の前日の終値→翌日の終値（引け後・寄り付き前のどちらの発表も入る）
        _fc[sym] = (c_, ma, mac, sig, _rsi(c_, 2), _rsi(c_, 14), adx, vs_, S2, sorted(ev_.items()))
        return _fc[sym]
    def trade_feats(sym, d):
        key = (sym, d)
        if key in _ec:
            return _ec[key]
        c_, ma, mac, sig, r2, r14, adx, vs_, S2, ev_ = _arrs(sym)
        k = S2.get(d)
        f = {}
        if k is None or k < 220:
            _ec[key] = None
            return None
        m50, m200, m50p20, m50p10 = ma(k, 50), ma(k, 200), ma(k - 20, 50), ma(k - 10, 50)
        a_ = adx[k]
        if c_[k] > m50 > m200 and m50 >= m50p20 * 1.02 and (a_ or 0) >= 20:
            f["PH"] = "上昇相場"
        elif c_[k] < m50 < m200 and m50 <= m50p20 * 0.98 and (a_ or 0) >= 20:
            f["PH"] = "下落相場"
        else:
            t20, t20p = ma(k, 20), ma(k - 5, 20)
            f["PH"] = "上げ" if c_[k] > m50 and (m50 > m50p10 or t20 > t20p) else "下げ" if c_[k] < m50 and (m50 < m50p10 or t20 < t20p) else "レンジ"
        f["SX"] = sox_reg(d)
        x = r2[k] or 50
        f["R2"] = "≦10" if x <= 10 else "10〜30" if x <= 30 else "30〜70" if x < 70 else "70〜90" if x < 90 else "≧90"
        x = r14[k] or 50
        f["R14"] = "<30" if x < 30 else "30〜50" if x < 50 else "50〜70" if x < 70 else "≧70"
        mc, sg = mac[k], sig[k]
        f["MACD"] = ("シグナルの上" if mc > sg else "シグナルの下") + ("・0の上" if mc > 0 else "・0の下")
        f["MX"] = "3日以内に上抜け" if any(mac[j] > sig[j] and mac[j - 1] <= sig[j - 1] for j in range(k - 2, k + 1)) else "上抜けなし"
        f["HIST"] = "ヒストグラムが増えた" if (mc - sg) > (mac[k - 1] - sig[k - 1]) else "ヒストグラムが減った"
        e_ = [(kk, r_) for kk, r_ in ev_ if k - 10 <= kk <= k]
        f["EARN"] = "なし" if not e_ else ("良い決算（+5%以上）" if e_[-1][1] >= 0.05 else "悪い決算（−5%以下）" if e_[-1][1] <= -0.05 else "決算後（普通）")
        va = (vs_[k - 2] - vs_[k - 52]) / 50 if k >= 52 else None
        mv = ""
        for j in range(k - 2, k + 1):
            vj = vs_[j + 1] - vs_[j]
            if va and vj >= 3 * va and c_[j - 1]:
                rj = c_[j] / c_[j - 1] - 1
                if rj >= 0.05:
                    mv = "個別の材料で急騰（出来高3倍）"
                elif rj <= -0.05:
                    mv = "個別の材料で急落（出来高3倍）"
        f["VOL"] = mv or "なし"
        kd = di.get(d)
        sx1 = _sxl[kd] / _sxl[kd - 1] - 1 if kd and _sxl[kd] and _sxl[kd - 1] else 0.0
        sx5 = _sxl[kd] / _sxl[kd - 5] - 1 if kd and kd >= 5 and _sxl[kd] and _sxl[kd - 5] else 0.0
        f["IND1"] = "業界の急騰（SOX +3%以上）" if sx1 >= 0.03 else "業界の急落（SOX −3%以下）" if sx1 <= -0.03 else "業界は普通"
        f["IND5"] = "業界が5日で+5%以上" if sx5 >= 0.05 else "業界が5日で−5%以下" if sx5 <= -0.05 else "業界の5日は普通"
        import bisect as _bs2
        j = _bs2.bisect_right(_B4d, d) - 1
        f["BIG4"] = "大手4社の決算なし"
        if j >= 0 and di.get(_B4d[j]) is not None and kd is not None and kd - di[_B4d[j]] <= 20:
            f["BIG4"] = "大手4社の決算が良い（平均+2%以上）" if _B4[j][1] >= 0.02 else "大手4社の決算が悪い（平均−2%以下）" if _B4[j][1] <= -0.02 else "大手4社の決算は普通"
        vx = VIXC.get(d) or 0.0
        vx5 = VIXC.get(days[kd - 5]) if kd and kd >= 5 else None
        f["VIX"] = "VIXが5日で+30%以上" if vx5 and vx >= vx5 * 1.3 else "VIX 30以上" if vx >= 30 else "VIXは普通"
        w_ = [v for v in hy[max(0, kd - 19):kd + 1] if v] if kd else []
        f["CRED"] = "信用の悪化（HYG/IEI −1.5%）" if w_ and len(w_) == 20 and hy[kd] / max(w_) - 1 <= -0.015 else "信用は普通"
        # 2026-11-26 ユーザーの指示「RSIやMACD…デッドクロス・ゴールデンクロス・出来高などで様々な組み合わせで検証したと思います…検証してください」で足した切り口:
        #   GC: 50日線と200日線の交わり（20取引日前と比べる）、VR: 合図の日の出来高÷その前の50日の平均、ST: 強さの条件（150日線が20取引日前より上でRS≧90）
        m50p, m200p = ma(k - 20, 50), ma(k - 20, 200)
        f["GC"] = ("20日以内にゴールデンクロス" if m50 > m200 and m50p is not None and m200p is not None and m50p <= m200p
                   else "20日以内にデッドクロス" if m50 < m200 and m50p is not None and m200p is not None and m50p >= m200p
                   else "50日線が200日線の上" if m50 > m200 else "50日線が200日線の下")
        v0, va50 = vs_[k + 1] - vs_[k], (vs_[k] - vs_[k - 50]) / 50 if k >= 50 else None
        f["VR"] = "出来高は普通" if not va50 else "出来高1.5倍以上" if v0 >= 1.5 * va50 else "出来高0.7倍未満" if v0 < 0.7 * va50 else "出来高は普通"
        rs_k = (data[sym].get("rs") or [None] * (k + 1))[k] if k < len(data[sym].get("rs") or []) else None
        f["ST"] = "強い（150日線↑・RS≧90）" if k >= 170 and ma(k, 150) > ma(k - 20, 150) and (rs_k or 0) >= 90 else "弱い"
        _ec[key] = f
        return f
    print("大手4社の決算の平均 −2%以下: " + "・".join(sorted(d for d in EAVGT[0.02] if d >= "2015-01-01")) + "、−4%以下: "
          + "・".join(sorted(d for d in EAVGT[0.04] if d >= "2015-01-01")), file=sys.stderr)
    print("大手4社の決算: 2社以上−5% " + "・".join(sorted(d for d in E2N if d >= "2015-01-01")) + "、平均−3%以下 "
          + "・".join(sorted(d for d in EAVG if d >= "2015-01-01")), file=sys.stderr)
    for d, v in EPALERT.items():
        if d >= "2015-01-01":
            k = di[d]
            w_ = [days[j_] for j_ in (k, k + 5, k + 10, k + 20) if j_ < len(days)]
            print(f"主導株 警報の日 {d}: L50 " + "・".join(f"{L50.get(x, float('nan')):.0%}" for x in w_)
                  + "、LDD " + "・".join(f"{LDD.get(x, float('nan')):+.0%}" for x in w_) + "（警報の日・5・10・20取引日後）", file=sys.stderr)

    # 市場全体の状態（2026-10-17、見送った候補を今の形で確かめ直す）。S_名前＝その状態の日、T_名前＝その状態に変わった日（前の取引日は違った）。
    # 元: backtest_market_signal.py（MACDの線が0より下・VIX≧20）、backtest_regime_filter.py（S&P500の150日線の局面）、backtest_b3_stopouts.py
    import backtest_market_signal as _ms
    import backtest_regime_filter as _rf
    def _ffill(m):
        out, last = {}, None
        for d in days:
            last = m.get(d, last)
            out[d] = last
        return out
    def _add_state(name, st, desc):
        KD["S_" + name] = {d for d in days if st.get(d)}
        KD["T_" + name] = {d for i, d in enumerate(days) if i > 0 and st.get(d) and not st.get(days[i - 1])}
        KN["S_" + name], KN["T_" + name] = desc, desc + "に変わった日"
    for nm_, sym_, lab_ in (("spx_macd", "^GSPC", "S&P500"), ("ndx_macd", "^NDX", "NASDAQ100")):
        _add_state(nm_, _ffill(_ms.macd_states(load_prices(cache, sym_), 12, 26, 9)[1]), f"{lab_}の日足のMACDの線（12日と26日の指数平均の差）が0より下")
    _gv = load_prices(cache, "^VIX")
    _add_state("vix20", _ffill({d: c_ >= 20 for d, c_ in zip(_gv["date"], _gv["c"])}), "VIXが20以上")
    _gs = load_prices(cache, "^GSPC")
    _reg5, _reg1 = _ffill(_rf.regimes(_gs, 5)), _ffill(_rf.regimes(_gs, 1))
    _add_state("reg5_crash", {d: _reg5[d] == "崩れ始め" for d in days}, "S&P500の局面（150日線、5日続いたら切り替え）が崩れ始め")
    _add_state("reg5_side", {d: _reg5[d] in ("崩れ始め", "回復途中") for d in days}, "S&P500の局面（150日線、5日続いたら切り替え）が横ばい（崩れ始め・回復途中）")
    _add_state("reg1_crash", {d: _reg1[d] == "崩れ始め" for d in days}, "S&P500の局面（150日線、1日で切り替え）が崩れ始め")
    _SECT = {}
    def sector_of(sym):
        if not _SECT:
            _SECT.update({k: (v or {}).get("sector") for k, v in json.load(open(os.path.join(cache, "universe.json"))).items()})
        return _SECT.get(sym)
    _IR = {}
    def ind_rank(sym, d):
        """業種の3カ月（63取引日）の強さの順位の百分位（0＝最強）。backtest_industry.industry_ranks と同じ（S&P500の構成銘柄・業種ごとの中央値・3銘柄以上）"""
        if not _IR:
            import backtest_industry as _bi
            from backtest_lib import load_members as _lm
            for x in data:
                data[x]["ind"] = ind.get(x)
            mem_ = dict(_lm(cache))
            for x in data:   # 2026-11-12: --watch87 で足した S&P500 でない銘柄（ALAB など）は構成銘柄でないとして数える（KeyError を直した）
                mem_.setdefault(x, [])
            _IR.update(_bi.industry_ranks(data, mem_))
        r = _IR.get(d, {}).get(ind.get(sym))
        return 9.9 if r is None else r

    import math as _math
    def reg60(s, j):
        """60日の終値の対数の回帰の傾き×252（--stage slope の reg と同じ。トレンドラインの角度）"""
        if j < 59:
            return 0.0
        y = [_math.log(v) for v in s["c"][j - 59:j + 1]]
        xm, ym = 29.5, sum(y) / 60
        return sum((k - xm) * (v - ym) for k, v in enumerate(y)) / sum((k - xm) ** 2 for k in range(60)) * 252

    cache_tr = {}
    cache_bs, last_bs = {}, [set()]   # 2026-12-14（次C）: 遅らせた押し目の元の合図（銘柄, 合図の日）。買えなかった合図も入れる
    def ddh(s, j):   # 合図の日の終値が、直近20・60・252取引日の高値（日中の高値）からどれだけ下か（2026-10-20 ユーザーの指示「直近の高値からより多く下落している順」）
        return {f"dh{n}": (s["c"][j] / max(s["h"][max(0, j - n + 1):j + 1]) - 1) if j >= 0 else 0.0 for n in (20, 60, 252)}
    def gem_trade(b, s, mode, stop):
        """Geminiの手順（2026-10-20 ユーザーの指示）で、押し目・急落の底の合図の後の買い方・売り方を置き換える。
        mode = (買い方, 売り方)。買い方 "g3": 合図の日から10取引日以内の反転の足（陽線で、前日の高値を終値で上抜くか、下ヒゲが実体の2倍以上で終値が値幅の上半分か、陽の抱き線）の翌日の寄り付きで30%、
        その後に終値が20日線を上回った翌日の寄り付きで40%、終値が直近20取引日の高値（戻り高値）を上回った翌日の寄り付きで30%。20日線の上抜けが合図の日から25取引日以内に来なければ、その翌日の寄り付きで売る。
        "ma2": 合図の日から20取引日以内に終値が20日線を2日続けて上回ったら、翌日の寄り付きで100%。
        売り方 "ma20": 20日線を上回った後に終値が20日線を下回った翌日の寄り付き／"band": 日中の高値がボリンジャーの上のバンドに届いたらそこで売る（押し目と同じ）。
        どちらも、平均の買値の15%下で日中の逆指値、最初の買いから60取引日で手じまう。買えなかった分は枠の中の現金"""
        o, h, l, c, n = s["o"], s["h"], s["l"], s["c"], len(s["c"])
        sig = b["i0"] - 1
        buy, ex = mode
        ma = lambda j: sum(c[j - 19:j + 1]) / 20 if j >= 19 else None
        def rev(j):
            if j < 1 or c[j] <= o[j]:
                return False
            body, lo_sh = c[j] - o[j], min(o[j], c[j]) - l[j]
            return c[j] > h[j - 1] or (lo_sh >= 2 * body and c[j] >= (h[j] + l[j]) / 2) or (c[j - 1] < o[j - 1] and o[j] <= c[j - 1] and c[j] >= o[j - 1])
        plan = []   # (判定の日, 割合)
        if buy == "g3":
            j1 = next((j for j in range(sig, min(sig + 11, n - 1)) if rev(j)), None)
            if j1 is None:
                return None
            plan = [(j1, 0.3)]
        else:
            j1 = next((j for j in range(sig + 1, min(sig + 21, n - 1)) if ma(j) and ma(j - 1) and c[j] > ma(j) and c[j - 1] > ma(j - 1)), None)
            if j1 is None:
                return None
            plan = [(j1, 1.0)]
        i0 = j1 + 1
        if i0 >= n - 1:
            return None
        cash, sh, cost_in, done2, done3, above = 1.0, 0.0, 0.0, buy != "g3", buy != "g3", buy != "g3"
        def do_buy(j, f):
            nonlocal cash, sh, cost_in
            sh += f * (1 - COST) / o[j]
            cost_in += f
            cash -= f
        do_buy(i0, plan[0][1])
        path, pend, xp, i1 = {}, None, None, None
        for j in range(i0, n):
            if j > i0 and pend:
                if pend == "sell":
                    xp, i1 = o[j], j
                    break
                do_buy(j, pend)
                pend = None
            avg = cost_in / (sh / (1 - COST)) if sh else o[i0]
            floor = avg * (1 - stop)
            if l[j] <= floor:
                xp, i1 = (min(o[j], floor) if j > i0 else floor), j
                break
            if ex == "band" and j > i0 and s["bb_up"][j - 1] is not None and h[j] >= s["bb_up"][j - 1]:
                xp, i1 = max(o[j], s["bb_up"][j - 1]), j
                break
            path[s["date"][j]] = cash + sh * c[j]
            if j + 1 >= n:
                xp, i1 = (c[j], j) if bl.KEEP_OPEN else (None, None)
                break
            m_ = ma(j)
            if j - i0 >= 60:
                pend = "sell"
                continue
            if not done2:
                if m_ and c[j] > m_:
                    done2, above, pend = True, True, 0.4
                elif j - sig >= 25:
                    pend = "sell"
                continue
            if not done3 and c[j] > max(h[j - 20:j]):
                done3, pend = True, 0.3
                continue
            if ex == "ma20" and above and m_ and c[j] < m_:
                pend = "sell"
        if i1 is None:
            return None
        path[s["date"][i1]] = cash + sh * xp * (1 - COST)
        return {**b, "i0": i0, "i1": i1, "px": o[i0], "xp": xp}, path

    def rr_trade(b, s, mode):
        """リスクリワードで売る（2026-10-25 ユーザーの指示。ペトラリア氏・ミネルヴィニ・オニールの本の売り方）。順張りの売買の手じまいを置き換える。
        mode = (損切り, 1回目の利益確定, 1回目に売る割合, 残りの売り方)。損切り・利益確定は日中の値（逆指値・指値。同じ日に両方届いたら損切りを先）。
        1回目の利益確定の後は、残りの損切りを買値（建値）に上げる。残りの売り方 ("t", x): 買値の+x で売る／("ma20",): 終値が20日線を割った翌日の寄り付き／None: 1回目で全部。
        どの形も、それまでに終値が50日線を割ったら翌日の寄り付きで全部売る（今のルールの手じまい）。最長500取引日。かぶせ線・半分売りは使わない"""
        o, h, l, c, n = s["o"], s["h"], s["l"], s["c"], len(s["c"])
        i0, px = b["i0"], b["px"]
        sl, t1, f1, fin = mode
        stop, T1 = px * (1 - sl), px * (1 + t1)
        sh, rem, cash, done1 = (1 - COST) / px, 1.0, 0.0, False
        path, pend, i1, xp = {}, None, None, None
        for j in range(i0, n):
            if j > i0 and pend:
                cash += rem * sh * o[j] * (1 - COST)
                rem, i1, xp = 0.0, j, o[j]
                break
            oj = o[j] if j > i0 else px
            if l[j] <= stop:
                xp = min(oj, stop)
                cash += rem * sh * xp * (1 - COST)
                rem, i1 = 0.0, j
                break
            if not done1 and h[j] >= T1:
                pr = max(oj, T1)
                cash += f1 * sh * pr * (1 - COST)
                rem -= f1
                done1, stop = True, max(stop, px)
                if rem <= 1e-9:
                    i1, xp = j, pr
                    break
            if done1 and fin and fin[0] == "t" and h[j] >= px * (1 + fin[1]):
                xp = max(oj, px * (1 + fin[1]))
                cash += rem * sh * xp * (1 - COST)
                rem, i1 = 0.0, j
                break
            path[s["date"][j]] = cash + rem * sh * c[j]
            if j + 1 >= n:
                if not bl.KEEP_OPEN:
                    return None
                cash += rem * sh * c[j] * (1 - COST)
                rem, i1, xp = 0.0, j, c[j]
                break
            if done1 and fin and fin[0] == "ma20" and j >= 19 and c[j] < sum(c[j - 19:j + 1]) / 20:
                pend = True
            elif s["ma50"][j] is not None and c[j] < s["ma50"][j]:
                pend = True
            elif j - i0 >= 500:
                pend = True
        if i1 is None:
            return None
        path[s["date"][i1]] = cash
        return {**b, "i1": i1, "xp": xp}, path

    def stage_trade(b, s, mode, stop, p_full):
        """ムームー証券のAIの「3段階」（2026-10-25 ユーザーの指示）: 合図で枠の20%だけ買い、底を確かめたら買い足す。
        mode = (買い方, 売り方)。買い方 "m3": 合図（今のルールどおり翌日の寄り付き）で20%、その後に「陽線で前日の高値を上回って引け、出来高が50日平均の1.5倍以上」の日の
        翌日の寄り付きで40%、「終値が20日線を2日続けて上回った」日の翌日の寄り付きで残り全部（出来高の反転より先なら80%）。"m2": 合図で20%、20日線を2日続けて上回ったら残り80%。
        売り方 "rule": 今のルールの手じまい（p_full＝全部を合図で買った場合の推移の最後の日と値段）のまま。買い足しはそれより前だけ。
        "ma20": 平均の買値の15%下で日中の逆指値、20日線を2日続けて上回った後に終値が20日線を下回った翌日の寄り付き、合図の日から25取引日以内に20日線を2日続けて
        上回らなければ翌日の寄り付き、最初の買いから60取引日で手じまう。買っていない分は枠の中の現金（枠は使ったまま）"""
        o, h, l, c, v, n = s["o"], s["h"], s["l"], s["c"], s["v"], len(s["c"])
        buy, ex = mode
        i0, sig = b["i0"], b["i0"] - 1
        ma = lambda j: sum(c[j - 19:j + 1]) / 20 if j >= 19 else None
        def revv(j):
            vb = s["vol50"][j]
            return j >= 1 and c[j] > o[j] and c[j] > h[j - 1] and vb and v[j] >= 1.5 * vb
        def ma2(j):
            a_, b_ = ma(j), ma(j - 1)
            return a_ is not None and b_ is not None and c[j] > a_ and c[j - 1] > b_
        if ex == "rule":
            dl = sorted(p_full)
            E = s["date"].index(dl[-1])
            xp_eff = p_full[dl[-1]] / ((1 - COST) / b["px"]) / (1 - COST)
        else:
            E = n
        cash, sh, cost_in = 1.0, 0.0, 0.0
        def do_buy(px_, f):
            nonlocal cash, sh, cost_in
            f = min(f, cash)
            if f <= 1e-9:
                return
            sh += f * (1 - COST) / px_
            cost_in += f
            cash -= f
        do_buy(b["px"], 0.2)
        st2, st3 = buy == "m2", False
        path, pend, xp, i1 = {}, None, None, None
        for j in range(i0, n):
            if ex == "rule" and j == E:
                xp, i1 = xp_eff, j
                break
            if j > i0 and pend:
                if pend == "sell":
                    xp, i1 = o[j], j
                    break
                do_buy(o[j], pend)
                pend = None
            if ex == "ma20":
                avg = cost_in / (sh / (1 - COST))
                floor = avg * (1 - stop)
                if l[j] <= floor:
                    xp, i1 = (min(o[j], floor) if j > i0 else floor), j
                    break
            path[s["date"][j]] = cash + sh * c[j]
            if j + 1 >= n:
                xp, i1 = (c[j], j) if bl.KEEP_OPEN else (None, None)
                break
            m_ = ma(j)
            if ex == "ma20" and j - i0 >= 60:
                pend = "sell"
                continue
            if not st3 and ma2(j) and j + 1 < E:
                st2 = st3 = True
                pend = 1.0   # 残り全部
                continue
            if not st2 and revv(j) and j + 1 < E:
                st2, pend = True, 0.4
                continue
            if ex == "ma20":
                if not st3 and j - sig >= 25:
                    pend = "sell"
                elif st3 and m_ and c[j] < m_:
                    pend = "sell"
        if i1 is None:
            return None
        path[s["date"][i1]] = cash + sh * xp * (1 - COST)
        return {**b, "i1": i1, "xp": xp}, path

    def mid_exit(b, s):
        """押し目の利益確定をボリンジャーの中央線（20日線）にする（2026-10-26、ちょる子氏の「利確の第1目標は25日線（中央線）」）。
        買った日の夜から、前の日の中央線に売りの指値。届かずに終値が中央線以上なら翌日の寄り付き。損切り15%（日中）・最長は今の押し目と同じ"""
        o, h, l, c, n = s["o"], s["h"], s["l"], s["c"], len(s["c"])
        i0, px = b["i0"], b["px"]
        floor, pend = px * (1 - STOP), False
        for j in range(i0, n):
            if pend:
                return j, o[j]
            if l[j] <= floor:
                return j, min(o[j] if j > i0 else px, floor)
            if j > i0 and s["bb_mid"][j - 1] is not None and h[j] >= s["bb_mid"][j - 1]:
                return j, max(o[j], s["bb_mid"][j - 1])
            if j + 1 >= n:
                return (j, c[j]) if bl.KEEP_OPEN else None
            if j - i0 >= bs.MAX_HOLD or (s["bb_mid"][j] is not None and c[j] >= s["bb_mid"][j]):
                pend = True
        return None

    def stock_trades(stop, rel8=False, xsell=None, close_stop=False, hotwait=False, c10=False, kx=None, tstop=None, pstop=None, m30=False, lim2=False, hadd=None, gem=None, stg=None, rr=None,
                     bmid=False, c20=False, delay=None):
        key_ = (stop, rel8, xsell, close_stop, hotwait, c10, kx, tstop, pstop, m30, lim2, hadd, gem, stg, rr, bmid, c20, delay)
        if key_ in cache_tr:
            last_bs[0] = cache_bs.get(key_, set())
            return cache_tr[key_]
        out = []
        seen_g = set()
        delays_ = delay if delay and isinstance(delay[0], tuple) else ((delay,) if delay else ())   # 2026-12-14（次C）: 2つ並べると押し目と急落の底の両方を遅らせる
        bsig_ = set()   # 遅らせた押し目の元の合図。同じ日・同じ銘柄の急落の底は、押し目の指値が約定しなくても買わない（押し目を先にする決まり。合図の日に押し目の注文を出す）
        for b in base:
            s = data[b["sym"]]
            g_ = None
            if bmid and b["rule"] == "B":   # 押し目の利益確定を中央線に（mid_exit）
                x_ = mid_exit(b, s)
                if not x_:
                    continue
                b = {**b, "i1": x_[0], "xp": x_[1]}
            if c20 and b["rule"] == "C":   # 急落の底の手じまいを、終値が20日線を上回った翌日の寄り付きにする（今は5日線）。損切りは下の共通の処理
                for j in range(b["i0"], len(s["c"]) - 1):
                    if (j >= 19 and s["c"][j] > sum(s["c"][j - 19:j + 1]) / 20) or j - b["i0"] >= 60:   # 今の急落の底と同じく最長60取引日
                        b = {**b, "i1": j + 1, "xp": s["o"][j + 1]}
                        break
                else:
                    if bl.KEEP_OPEN:
                        b = {**b, "i1": len(s["c"]) - 1, "xp": s["c"][-1]}
            sdx_ = days[di[s["date"][b["i0"]]] - 1] if di.get(s["date"][b["i0"]]) else s["date"][b["i0"]]
            if rr and b["rule"] in rr[1] and (len(rr) < 3 or sdx_ in KD[rr[2]]):   # リスクリワードで売る（rr_trade）。rr[2] があれば、その局面の日の合図だけ
                g_ = rr_trade(b, s, rr[0])
                if not g_:
                    continue
            if g_:
                b, p = g_
                sd = days[di[s["date"][b["i0"]]] - 1] if di.get(s["date"][b["i0"]]) else s["date"][b["i0"]]
                out.append({"sym": b["sym"], "in": s["date"][b["i0"]], "out": max(p), "path": p, "rule": b["rule"], "ret": p[max(p)] - 1,
                            "s50": s50(b), "rs": s["rs"][b["i0"] - 1] or 0, "ai": ind.get(b["sym"]) in AI, "first": streak_first(b),
                            "s2": sdd60.get(sd, 0.0) <= -0.10, "sd": sd, "x": b.get("x"), "stopped": False, "ichi": True,
                            "reg": reg60(s, b["i0"] - 1), **ddh(s, b["i0"] - 1)})
                continue
            if gem and b["rule"] in gem[1]:   # Geminiの手順（gem_trade）。同じ銘柄・同じ買いの日になった合図は1つにまとめる
                g_ = gem_trade(b, s, gem[0], stop)
                if not g_ or (b["sym"], g_[0]["i0"]) in seen_g:
                    continue
                seen_g.add((b["sym"], g_[0]["i0"]))
                b, p = g_
                sd = days[di[s["date"][b["i0"]]] - 1] if di.get(s["date"][b["i0"]]) else s["date"][b["i0"]]
                out.append({"sym": b["sym"], "in": s["date"][b["i0"]], "out": max(p), "path": p, "rule": b["rule"], "ret": p[max(p)] - 1,
                            "s50": s50(b), "rs": s["rs"][b["i0"] - 1] or 0, "ai": ind.get(b["sym"]) in AI, "first": streak_first(b),
                            "s2": sdd60.get(sd, 0.0) <= -0.10, "sd": sd, "x": b.get("x"), "stopped": False, "ichi": True,
                            "reg": reg60(s, b["i0"] - 1), **ddh(s, b["i0"] - 1)})
                continue
            if lim2 and b["rule"] in ("B", "C"):   # 押し目・急落の底を寄り付きの2%下の指値で買う（backtest_execution.py）。約定しなければその日の枠を1つ使ったまま見送る（ghost）
                i0_ = b["i0"]
                lim_ = s["o"][i0_] * 0.98
                if s["l"][i0_] > lim_:
                    sd_ = days[di[s["date"][i0_]] - 1] if di.get(s["date"][i0_]) else s["date"][i0_]
                    out.append({"sym": b["sym"], "in": s["date"][i0_], "out": s["date"][i0_], "path": {s["date"][i0_]: 1.0}, "rule": b["rule"], "ret": 0.0,
                                "s50": s50(b), "rs": s["rs"][i0_ - 1] or 0, "ai": ind.get(b["sym"]) in AI, "first": streak_first(b), "s2": sdd60.get(sd_, 0.0) <= -0.10,
                                "sd": sd_, "x": b.get("x"), "ghost": True, "ichi": True, "reg": 0.0})
                    continue
                if b["rule"] == "B":   # 押し目の手じまい（損切りは約定した値段の15%下）を計算し直す
                    x_ = sim.b3x({"sym": b["sym"], "in": s["date"][i0_], "px": lim_})
                    if not x_:
                        continue
                    b = {**b, "px": lim_, "i1": x_[0], "xp": x_[1]}
                else:
                    b = {**b, "px": lim_}
            delay_ = next((x for x in delays_ if x[0] == b["rule"]), None)
            if delay_:   # 2026-11-03 ユーザーの指示: 押し目・急落の底を、合図から遅らせて買う（delay=(ルール, N日)）か、合図の日の終値の x 下の指値で買う（(ルール, "lim", x, 日数)）
                i0_, n_ = b["i0"], len(s["c"])
                if b["rule"] == "B":
                    bsig_.add((b["sym"], s["date"][i0_ - 1]))
                def _sold(j):   # その日までに売りの条件がそろっていたか（押し目: 上のバンドに届く・%b≧1、急落の底: 5日線を上回った翌日の寄り付き）
                    if b["rule"] == "C":
                        return j >= b["i1"]
                    return any((s["bb_up"][q - 1] is not None and s["h"][q] >= s["bb_up"][q - 1]) or (s["pctb"][q - 1] is not None and s["pctb"][q - 1] >= 1.0)
                               for q in range(i0_ + 1, j + 1))
                if delay_[1] == "lim":
                    lim_, k_ = s["c"][i0_ - 1] * (1 - delay_[2]), None
                    for j in range(i0_, min(i0_ + delay_[3], n_ - 1)):
                        if _sold(j):
                            break
                        if s["l"][j] <= lim_:
                            k_ = j
                            break
                    if k_ is None:
                        continue
                    px_ = min(s["o"][k_], lim_)
                else:
                    k_ = i0_ + delay_[1]
                    if k_ >= n_ - 1 or _sold(k_):
                        continue
                    px_ = s["o"][k_]
                if b["rule"] == "B":   # 押し目の手じまい（損切りは買った値段の15%下）を、買った日から計算し直す
                    x_ = sim.b3x({"sym": b["sym"], "in": s["date"][k_], "px": px_})
                    if not x_:
                        continue
                    b = {**b, "i0": k_, "px": px_, "i1": x_[0], "xp": x_[1], "sig0": s["date"][i0_ - 1]}   # 2026-12-14（次C）: 押し目も元の合図の日を残す
                else:   # 急落の底の手じまい（5日線）はそのまま。損切りは下の共通の処理で買った値段から
                    b = {**b, "i0": k_, "px": px_, "sig0": s["date"][i0_ - 1]}   # sig0: 元の合図の日（2026-12-13、押し目と同じ日の合図かを見る）
            if hotwait and b["rule"] in ("M", "V"):   # 過熱（合図の日の終値が+2σより上かつRSI(14)>70）の順張りは2日待って寄り付きで買う。待つ間に抜けた水準より下に戻ったら見送る（hot_stage と同じ）
                j = b["i0"] - 1
                r14 = (s.get("rsi14") or [None] * len(s["c"]))[j]
                if s["bb_up"][j] is not None and s["c"][j] > s["bb_up"][j] and r14 is not None and r14 > 70:
                    k = b["i0"] + 2
                    if k >= len(s["c"]) - 1 or k >= b["i1"]:
                        continue
                    if j > 0 and s["c"][k - 1] < max(s["c"][max(0, j - 20):j]):
                        continue
                    b = {**b, "i0": k, "px": s["o"][k]}
            if c10 and b["rule"] == "C":   # 急落の底の手じまいを、終値が10日線を上回った翌日の寄り付きにする（今は5日線）
                for j in range(b["i0"], len(s["c"]) - 1):
                    if j >= 9 and s["c"][j] > sum(s["c"][j - 9:j + 1]) / 10:
                        b = {**b, "i1": j + 1, "xp": s["o"][j + 1]}
                        break
            if m30 and b["rule"] == "M":   # ミネルヴィニの手じまいを「終値が30日線より下」にする（今は50日線。backtest_tune.py）。gen_trades と同じく買った日の引けから、終値の損切り・500日で見る
                c_, n_ = s["c"], len(s["c"])
                for j in range(b["i0"], n_):
                    if j + 1 >= n_:
                        b = {**b, "i1": j, "xp": c_[j]}   # データの最終日: 最終日の終値で数える
                        break
                    if c_[j] <= b["px"] * (1 - STOP) or (j >= 29 and c_[j] < sum(c_[j - 29:j + 1]) / 30) or j - b["i0"] >= 500:
                        b = {**b, "i1": j + 1, "xp": s["o"][j + 1]}
                        break
            if tstop and b["rule"] in tstop[1] and b["i0"] + tstop[0] < b["i1"]:   # 買った日を1日目として tstop[0] 日目の引けで判定し、翌日の寄り付きで売る（backtest_early_exit.py）
                b = {**b, "i1": b["i0"] + tstop[0], "xp": s["o"][b["i0"] + tstop[0]]}
            floor = b["px"] * (1 - stop)
            if close_stop and b["rule"] != "B":   # 押し目以外は引け値で損切り価格以下なら翌日の寄り付きで売る（2026-10-16 の計算し直しで上回った形）
                for j in range(b["i0"], b["i1"]):
                    if s["c"][j] <= floor and j + 1 < len(s["o"]):
                        b = {**b, "i1": j + 1, "xp": s["o"][j + 1]}
                        break
            elif b["rule"] != "B" or stop < STOP:
                for j in range(b["i0"], b["i1"]):
                    if s["l"][j] <= floor:
                        b = {**b, "i1": j, "xp": min(s["o"][j] if j > b["i0"] else b["px"], floor)}
                        break
            if rel8:   # P: 保有が買値から−8%以下かつSOXが20日の最高値から−5%以上下の日の翌朝に手じまう（shock_stage と同じ）。rel8=(株, SOX) で値を変えられる
                lv, sv = rel8 if isinstance(rel8, tuple) else (0.08, 0.05)
                for j in range(b["i0"], b["i1"] - 1):
                    if s["c"][j] <= b["px"] * (1 - lv) and sdd20.get(s["date"][j], 0.0) <= -sv:
                        b = {**b, "i1": j + 1, "xp": s["o"][j + 1]}
                        break
            if kx:   # 信用の悪化の日（引けで判定）に、翌朝の寄り付きで手じまう。kx=(判定, "loser" 損の出ている保有 / "rel8" 買値から−8%以下の保有 / "all" 全部)
                kk, km = kx
                for j in range(b["i0"], b["i1"] - 1):
                    if s["date"][j] not in KD[kk]:
                        continue
                    if (km == "loser" and s["c"][j] >= b["px"]) or (km == "rel8" and s["c"][j] > b["px"] * 0.92):
                        continue
                    b = {**b, "i1": j + 1, "xp": s["o"][j + 1]}
                    break
            if pstop and b["rule"] in pstop[1]:   # 終値が買値の pstop[0] 下以下なら翌日の寄り付きで売る（backtest_early_exit.py。買った日の引けから）
                # 2026-12-04: pstop[2] があれば、買った日を1日目として pstop[2] 日目の引けまでだけ判定する（買ってすぐの下げだけ早めに切る）
                for j in range(b["i0"], min(b["i1"] - 1, b["i0"] + pstop[2]) if len(pstop) > 2 else b["i1"] - 1):
                    if s["c"][j] <= b["px"] * (1 - pstop[0]):
                        b = {**b, "i1": j + 1, "xp": s["o"][j + 1]}
                        break
            # xsell: 保有に足す売りの合図。翌日の寄り付きで全部売る。"macd"・"bear"（順張りだけ）か、(合図の名前の組, ルールの組)
            import backtest_exit_signals as _xsig   # opt_stage の中では xs を年ごとの表の変数にも使うので、別の名前で
            import backtest_rebuy as _rb
            XF = {"macd": _xsig.macd_div, "rsi": _xsig.rsi_div, "island": _xsig.island_top, "crows": _xsig.three_crows, "gap2": _xsig.gap_two_black,
                  "evening": _xsig.evening_star, "bear": _rb.big_bear, "macddc": _rb.macd_dc, "mfi": mfi_div, "obv": obv_div, "chikou": chikou_down,
                  "c3": xc.c3, "c2": xc.c2}
            br_ = b["rule"] not in ("G", "U", "K", "L")   # 足した合図のうち、元の計算で出来高2倍の大陰線の売りがなかったもの
            if xsell:
                nms_, rr_ = (xsell, ("M", "V")) if isinstance(xsell, str) else xsell
                nms_ = (nms_,) if isinstance(nms_, str) else nms_
                p = sim(b, half=xc.c1, extra=tuple(XF[n_] for n_ in nms_), extra_rules=rr_, bear_rev=br_)
            else:
                p = sim(b, half=xc.c1, bear_rev=br_)
            if stg and b["rule"] in stg[1]:   # ムームー証券のAIの3段階（stage_trade）。p は合図で全部買った場合の推移
                g_ = stage_trade(b, s, stg[0], stop, p)
                if not g_:
                    continue
                b, p = g_
            if hadd and b["rule"] in hadd[2]:   # 半分は合図で買い、残り半分は買値の hadd[0] 下に hadd[1] 日間の指値（--stage halfadd）。買えなかった半分は枠の中の現金
                lim_, fj = b["px"] * (1 - hadd[0]), None
                for j in range(b["i0"] + 1, min(b["i0"] + hadd[1], b["i1"] - 1) + 1):
                    if s["l"][j] <= lim_:
                        fj, fpx = j, min(s["o"][j], lim_)
                        break
                fd = s["date"][fj] if fj is not None else None
                p = {d: (0.5 * v + (0.5 * v * b["px"] / fpx if fd is not None and d >= fd else 0.5)) for d, v in p.items()}
            sd = days[di[s["date"][b["i0"]]] - 1] if di.get(s["date"][b["i0"]]) else s["date"][b["i0"]]
            out.append({"sym": b["sym"], "in": s["date"][b["i0"]], "out": max(p), "path": p, "rule": b["rule"], "ret": p[max(p)] - 1,
                        "s50": s50(b), "rs": s["rs"][b["i0"] - 1] or 0, "ai": ind.get(b["sym"]) in AI, "first": streak_first(b),
                        "s2": sdd60.get(sd, 0.0) <= -0.10, "sd": sd, "x": b.get("x"),
                        "stopped": b["xp"] <= b["px"] * (1 - stop) * 1.000001,   # 損切りで終わった（日中の逆指値。窓を開けて下で寄った場合も）
                        "ichi": b["rule"] not in ("M", "V") or (s["ten"][b["i0"] - 1] is not None and s["kij"][b["i0"] - 1] is not None and s["ten"][b["i0"] - 1] > s["kij"][b["i0"] - 1]),
                        "reg": reg60(s, b["i0"] - 1), **ddh(s, b["i0"] - 1),
                        "px": b.get("px"), "xp": b.get("xp"), "sig": b.get("sig0") or sd})   # 2026-12-13: 答え合わせ用に買値・売値（元の株）と合図の日を残す
        if os.environ.get("OPT_LOWMEM") == "1":   # 2026-12-04: 全業種で損切りの形を足すとメモリ（約7GB）を超えるので、前の形の売買を捨てる
            cache_tr.clear()
            cache_bs.clear()
            import gc as _gc
            _gc.collect()
        cache_tr[key_] = out
        cache_bs[key_] = last_bs[0] = bsig_
        return out

    def lev(trs, mode):
        out = []
        for t in trs:
            if t.get("ghost") or t["sym"] not in HAS or t.get("no2x") or (not t.get("force2x") and (mode == "none" or (mode == "reg" and prev(t["in"]) not in up))) \
                    or (not t.get("force2x") and mode.startswith("boost_") and prev(t["in"]) not in up and t["sd"] not in SKIPSET[mode]) \
                    or (mode == "reg_season" and (prev(t["in"]) not in up or int(t["in"][5:7]) in (5, 6, 7, 8, 9, 10))) \
                    or (mode == "reg_sox" and (prev(t["in"]) not in up or prev(t["in"]) not in up_sox)) \
                    or (mode.startswith("reg_not_") and (prev(t["in"]) not in up or prev(t["in"]) in KD[mode[8:]])):
                out.append(t)
                continue
            fee = drag[t["sym"]] / 252
            e, pr, pv = 1 - COST, 1 - COST, {}
            for d in sorted(t["path"]):
                e = max(0.0, e * (1 + 2 * (t["path"][d] / pr - 1)) * (1 - fee))
                pr = t["path"][d]
                pv[d] = e
            out.append({**t, "path": pv, "L": 2})
        return out

    pos_ = {}
    def open_gap(sym, d):
        """その日の寄り付き÷前日の終値（乗り換えで売る保有の値段に使う）"""
        s_ = data[sym]
        k_ = pos_.setdefault(sym, {x: i for i, x in enumerate(s_["date"])}).get(d)
        return s_["o"][k_] / s_["c"][k_ - 1] if k_ and s_["c"][k_ - 1] else 1.0

    _RF = {"skip": 0.0, "order": False, "cblog": False, "open_ok": False}   # 始める日をずらす検証（OPT_ROLL）だけで使う切り替え（2026-11-05）

    def port(trs, seed, lo, hi, slots=4, cap=2, swap=None, abn=None, log=None):
        """abn: 保有全体の異常（2026-10-18）=(銘柄数 N か "all", 買値からの下げ X, "loser"|"all")。引けで、買値から X 以上下げた保有が N 銘柄以上
        （"all" は2銘柄以上を持っていて全部）なら、翌日の寄り付きで損の出ている保有（"all" なら全部）を売る。買いはふつうに続ける。
        log: リストを渡すと (買った日, 売った日, "stop"|"rule"|"abn"|"open", 銘柄) と ("eq", 日, 資金) を入れる"""
        by_in = {}
        for t in trs:
            if lo <= t["in"] and (t["out"] <= hi or (_RF["open_ok"] and t["in"] <= hi)):   # open_ok: 区切りの最後の日に持っている売買も入れる（その日の値段で数える）
                by_in.setdefault(t["in"], []).append(t)
        idle_ = next((t["idle"] for t in trs if t.get("idle")), None)   # 2026-11-06: 待っている現金を指数ETF（QQQ・SPY）に置く
        # 2026-11-12 ユーザーの指示「テストして」（以前「惜しかった」信用取引の形を今の土台で試し直す）:
        # mg_=(倍率 m, 年の金利 r): 資金×(m−1) まで借りて買える（現金がマイナスになる）。借りた分には毎日 r/252 の金利
        # gm_=(年の金利 r,): 良い合図（t["good"]）は枠が埋まっていても、1つだけ別の枠で借りて買える
        mg_ = next((t["margin"] for t in trs if t.get("margin")), None)
        trim_ = next((t["trim"] for t in trs if t.get("trim")), None)   # 2026-12-12（案エ）: (減らす日の組, 残す数)
        gm_ = next((t["goodm"] for t in trs if t.get("goodm")), None)
        qf2_ = bool(idle_) and str(idle_).endswith("_F2") and not TAXON   # 2026-12-13: 待っているQQQの増減（買い・売りの両方）に片道0.1%
        # 2026-12-13 ユーザーの指示「全て検証して」（案3）: OPT_NOREUSE=1 なら、日中の損切り（寄り付きより後）で空いた枠・その銘柄・その業種は、
        # その日の寄り付きの買いに使わない（翌取引日から）。窓を開けて損切りの値段より下で寄った売り（寄り付きで売る）とルールの手じまい（寄り付き）はそのまま
        # 2026-12-13 ユーザーの指示「検証して」（次1）で既定にした。以前の数え方（その日の寄り付きに使う）は OPT_NOREUSE=0
        noreuse_ = os.environ.get("OPT_NOREUSE", "1") == "1"
        tax_on = TAXON   # 2026-11-07（OPT_TAX=1）: 確定した損益に年ごとの税（20.315%、その年の中で損益を通算）。待っているQQQの売り買いも税の通算と手数料0.132%に入れる
        rz_, yr_, qb_, qh_ = 0.0, None, 0.0, 0.0
        _ig, _ii = IDLE.get(idle_, ({}, {})) if idle_ else ({}, {})
        ls_ = next((t["lossize"] for t in trs if t.get("lossize")), None)   # (続いた損の数 n, 金額の倍率 f): 損で終わった売買が n 回続いたら、勝つまで f 倍の金額で買う
        ls_hist = []
        cb_ = next((t["cb"] for t in trs if t.get("cb")), None)   # 2026-11-05: 損切りが続いたら止める (直近 w 件, うち k 件以上が損切り＝損で終わった売買, 止める取引日数)
        cb_hist, cb_until = [], -1
        cb_start, cb_on = -1, False   # 再開の合図で止める形（cb_[3]）: 止めた日の番号と、止めているかどうか
        dds_ = next((t["ddstop"] for t in trs if t.get("ddstop")), None)   # 2026-11-05: 資金（含み損込み）が最高値から x 下げたら全部売り、SOXが20日線を上回るまで止める
        dd_pk, dd_on = 1.0, False
        def cb_resume(k):   # 前の日（k）の引けで、再開の合図がそろったか（2026-11-05）
            kind_ = cb_[3]
            x_ = _sxl[k - 59:k + 1]
            if k < 60 or None in x_:
                return False
            m20 = sum(x_[-20:]) / 20
            if kind_ == "sox20":
                return _sxl[k] > m20
            if kind_ == "sox50up":
                return _sxl[k] > sum(x_[-50:]) / 50 > sum(_sxl[k - 59:k - 9]) / 50
            if kind_ == "min5_sox20":
                return k - cb_start >= 5 and _sxl[k] > m20
            return False
        rnd = random.Random(seed)
        cash, held, peak, mdd, eq = 1.0, [], 1.0, 0.0, 1.0
        dd = days[di[lo]:di[hi] + 1]
        pend = []
        for d in dd:
            ghost_n = 0   # 約定しなかった指値の注文（その日だけ枠を使う）
            ghost_r, new_n = 0, 0   # 2026-12-12: その日の急落の底の指値の注文の数（案A）・その日に新しく買った数（案B）
            if tax_on and d[:4] != yr_:   # 年が変わった: 前の年の確定した利益に税
                if yr_ is not None and rz_ > 0:
                    cash -= TAX_R * rz_
                rz_, yr_ = 0.0, d[:4]
            if (mg_ or gm_) and cash < 0:   # 借りている分の金利
                cash *= 1 + (mg_[1] if mg_ else gm_[0]) / 252
            if idle_ and cash > 0:   # 前の日の引け→今日の寄り付きの指数ETFの値動き（現金を置いている分）
                cash *= _ig.get(d, 1.0)
            if pend:   # 前の日の引けで異常と判定した保有を、その日の寄り付きで売る（その日にルールで売る保有はルールのまま）
                for h in pend:
                    if any(h is x for x in held) and h["t"]["out"] != d:
                        g_ = open_gap(h["t"]["sym"], d)
                        cash += h["size"] * h["v"] * max(0.0, 1 + h["t"].get("L", 1) * (g_ - 1)) * (1 - COST)
                        held = [x for x in held if x is not h]
                        if log is not None:
                            log.append((h["t"]["in"], d, "abn", h["t"]["sym"]))
                pend = []
            if trim_ and d in trim_[0]:   # 2026-12-12「検証して」（案エ）: 守りの合図が始まった翌朝の寄り付きで、含み損の大きい順に売って保有を trim_[1] 銘柄まで減らす
                cand_ = sorted([x for x in held if x["t"]["out"] != d and x["t"]["rule"] not in ("S", "R")], key=lambda x: x["v"])
                for h in cand_[:max(0, len(cand_) - trim_[1])]:
                    g_ = open_gap(h["t"]["sym"], d)
                    cash += h["size"] * h["v"] * max(0.0, 1 + h["t"].get("L", 1) * (g_ - 1)) * (1 - COST)
                    held = [x for x in held if x is not h]
                    if log is not None:
                        log.append((h["t"]["in"], d, "abn", h["t"]["sym"]))
            for h in [x for x in held if d in x["t"].get("sell_on", ()) and x["t"]["out"] != d]:   # 特殊な下げが終わった翌日の寄り付き（2026-11-03）
                g_ = open_gap(h["t"]["sym"], d)
                cash += h["size"] * h["v"] * max(0.0, 1 + h["t"].get("L", 1) * (g_ - 1)) * (1 - COST)
                held = [x for x in held if x is not h]
                if log is not None:
                    log.append((h["t"]["in"], d, "abn", h["t"]["sym"]))
            still, blk_ = [], []
            for h in held:
                h["vp"] = h["v"]
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                    if noreuse_ and h["t"].get("stopped") and h["t"].get("xp") is not None:   # 案3: 日中の損切りか（売値が寄り付きより下）
                        sy_ = h["t"]["sym"].rstrip("+")   # 買い増しの分（"MU+" など）は元の銘柄の寄り付きで見る（2026-12-13 次Aで直した）
                        s_ = data.get(sy_)
                        k_ = pos_.setdefault(sy_, {x: i for i, x in enumerate(s_["date"])}).get(d) if s_ else None
                        if k_ is not None and h["t"]["xp"] < s_["o"][k_] * (1 - 1e-9):
                            blk_.append(h)
                    if tax_on:
                        rz_ += h["size"] * (h["v"] - 1)
                    if log is not None:
                        log.append((h["t"]["in"], d, "stop" if h["t"].get("stopped") else "rule", h["t"]["sym"]))
                    if ls_ and h["t"]["rule"] not in ("S", "R"):
                        ls_hist.append(h["v"] < 1.0)
                    if cb_ and h["t"]["rule"] not in ("S", "R"):   # 「損切り」＝損で終わった売買すべて（ルールの手じまいの損も含む。2026-10-14 ユーザーと決めた数え方。11/05 に直した。以前は15%の損切りだけを数えていた）
                        cb_hist.append(bool(h["t"].get("stopped")) or (h["v"] < 1.0 and not (len(cb_) > 4 and cb_[4] == "stop")))   # cb_[4]="stop": 15%の損切りだけを数える（比べる用）
                else:
                    still.append(h)
            held = still
            ghost_n += len(blk_)   # 案3（OPT_NOREUSE）: 日中の損切りで空いた枠はその日の買いに使わない
            if cb_ and len(cb_hist) >= cb_[0] and sum(cb_hist[-cb_[0]:]) >= cb_[1]:   # 直近 w 件のうち k 件以上が損切り → 今日から止める
                cb_until, cb_hist = di[d] + cb_[2], []
                cb_start, cb_on = di[d], True
                if log is not None and _RF["cblog"]:
                    log.append(("cb", d, "cb", ""))
            if cb_ and cb_on and len(cb_) > 3 and cb_[3]:   # 再開の合図で止める形: 合図がそろうか、最長 cb_[2] 取引日で再開
                if di[d] - cb_start >= 1 and cb_resume(di[d] - 1):
                    cb_until, cb_on = -1, False
            eq = cash + sum(h["size"] * h["v"] for h in held)
            if dds_ and dd_on and di[d] >= 61:   # 止めている間: 前の日の引けで SOX が20日線を上回ったら再開（最高値をその日の資金に置き直す）
                x_ = _sxl[di[d] - 20:di[d]]
                if None not in x_ and _sxl[di[d] - 1] > sum(x_) / 20:
                    dd_on, dd_pk = False, eq
            for t in sorted(by_in.get(d, []), key=lambda t: (rnd.random(),) if _RF["order"] else (t["prio"], rnd.random())):
                if _RF["skip"] and rnd.random() < _RF["skip"]:   # 乱数で候補の一部を見送る（取れなかった注文の代わり。OPT_ROLL）
                    continue
                if any(h["t"]["sym"] == t["sym"] for h in held + blk_):
                    continue
                if dds_ and dd_on and t["rule"] not in ("S", "R"):
                    continue
                if cb_ and di[d] < cb_until and t["rule"] not in ("S", "R"):   # 損切りが続いたので止めている間は新しく買わない
                    continue
                if t.get("maxheld") and len(held) + ghost_n >= t["maxheld"]:   # 下げの局面では保有をこの数まで（2026-11-02）
                    continue
                if t.get("weak") and sum(1 for h in held if h["t"].get("weak")) >= t["weakcap"]:   # 弱い87銘柄は同時にこの数まで（2026-11-22）
                    continue
                # 2026-12-12（案A）: そのルール（急落の底）は同時にこの数まで。指値の注文（ghost）も数える
                if t.get("rcap") and t["rule"] in t["rcap"][0] and \
                        sum(1 for h in held if h["t"]["rule"] in t["rcap"][0]) + ghost_r >= t["rcap"][1]:
                    continue
                if t.get("daycap") and new_n >= t["daycap"]:   # 2026-12-12（案B）: 1日に新しく買うのはこの数まで
                    continue
                if t.get("ghost"):
                    if len(held) + ghost_n < slots and not (cap and sum(1 for h in held + blk_ if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= cap):
                        ghost_n += 1
                        if t.get("rcap") and t["rule"] in t["rcap"][0]:
                            ghost_r += 1
                    continue
                extra_ = gm_ and t.get("good") and len(held) + ghost_n >= slots and sum(1 for h in held if h.get("extra")) < 1
                if len(held) + ghost_n >= slots and not extra_:
                    # 乗り換え（2026-10-16）: swap=(ルール, 含み益の下限, RSの下限)。枠が埋まっていて、その合図なら、前日の終値で含み益が下限を超える保有のうち
                    # 一番大きいものを、その日の寄り付きで売って買う（2倍ETFの保有は寄り付きの値動きも2倍）
                    if not (swap and t["rule"] in swap[0] and t["rs"] >= swap[2]):
                        continue
                    gain = [h for h in held if h.get("vp") is not None and h["vp"] - 1 > swap[1]]   # その日に買ったばかりの保有は売らない
                    if not gain:
                        continue
                    h = max(gain, key=lambda h: h["vp"])
                    g_ = open_gap(h["t"]["sym"], d)
                    cash += h["size"] * h["vp"] * max(0.0, 1 + h["t"].get("L", 1) * (g_ - 1)) * (1 - COST)
                    held.remove(h)
                if cap and sum(1 for h in held + blk_ if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= cap:
                    continue
                lsm_ = ls_[1] if ls_ and len(ls_hist) >= ls_[0] and all(ls_hist[-ls_[0]:]) and t["rule"] not in ("S", "R") else 1.0
                room_ = cash + (eq * (mg_[0] - 1) if mg_ else 0.0) + (eq / slots if extra_ else 0.0)   # 借りられる分を足した、使える金額
                size = min(eq / slots * t.get("szm", 1.0) * lsm_, room_)   # szm: ボラティリティ・ターゲティングの金額の倍率（2026-11-05）
                if size <= 0:
                    break
                cash -= size
                new_n += 1   # 2026-12-12（案B）: その日に新しく買った数
                if idle_ and not tax_on and not qf2_:   # 置いていた指数ETFを売る手数料（税を入れるときは引けでまとめて計算する）
                    cash -= min(cash, size * COST)
                v0 = t["path"].get(d, 1.0)
                if t["out"] == d:
                    cash += size * v0
                    if tax_on:
                        rz_ += size * (v0 - 1)
                    if log is not None:
                        log.append((d, d, "stop" if t.get("stopped") else "rule", t["sym"]))
                    continue
                held.append({"t": t, "size": size, "v": v0, "extra": bool(extra_)})
            if abn and held:
                n_, x_, mode_ = abn
                bad_ = sum(1 for h in held if h["v"] <= 1 - x_)
                if (bad_ >= n_) if n_ != "all" else (len(held) >= 2 and bad_ == len(held)):
                    pend = [h for h in held if mode_ == "all" or h["v"] < 1]
            if idle_ and cash > 0:   # 今日の寄り付き→引けの指数ETFの値動き
                cash *= _ii.get(d, 1.0)
            if idle_ and tax_on:   # 待っているQQQの増減を買い足し・一部売りとみなし、売った分の損益を税の通算に、売り買いに手数料（恩株ツールと同じ）
                g_ = _ig.get(d, 1.0) * _ii.get(d, 1.0)
                h_exp, h_end = qh_ * g_, max(cash, 0.0)
                flow_ = h_end - h_exp
                if flow_ < -1e-9 and h_exp > 0:
                    f_ = min(1.0, -flow_ / h_exp)
                    rz_ += f_ * (h_exp - qb_)
                    qb_ *= (1 - f_)
                    cash -= QFEE * (-flow_)
                elif flow_ > 1e-9:
                    qb_ += flow_
                    cash -= QFEE * flow_
                qh_ = max(cash, 0.0)
            if qf2_:   # 2026-12-13: 前の日の引けのQQQ（値動きを入れた分）と今日の引けのQQQの差＝売り買いした分に片道0.1%
                g_ = _ig.get(d, 1.0) * _ii.get(d, 1.0)
                h_end = max(cash, 0.0)
                cash -= COST * abs(h_end - qh_ * g_)
                qh_ = max(cash, 0.0)
            eq = cash + sum(h["size"] * h["v"] for h in held)
            peak = max(peak, eq)
            mdd = max(mdd, 1 - eq / peak)
            if dds_:
                dd_pk = max(dd_pk, eq)
                if not dd_on and eq <= dd_pk * (1 - dds_) and held:   # 翌日の寄り付きで全部売る（pend）
                    pend, dd_on = list(held), True
            if log is not None:
                log.append(("eq", d, eq))
                if DDSPLIT_:   # 保有を買値で数えた資金（確定した損益だけ。2026-11-02。OPT_DDSPLIT のときだけ。ほかの集計は "eq" 以外を売買として読むため）
                    log.append(("req", d, cash + sum(h["size"] for h in held)))
        if log is not None:
            for h in held:
                log.append((h["t"]["in"], None, "open", h["t"]["sym"]))
        yrs = (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25
        return eq ** (1 / yrs) - 1, mdd

    PR = {"slope": lambda t: (0 if t["ai"] else 1, t["s50"]),
          "rs": lambda t: (0 if t["ai"] else 1, -t["rs"]),
          "rs_noai": lambda t: -t["rs"],
          "grp63": lambda t: (grank(t["sym"], t["sd"], 63), -t["rs"]),   # 2026-11-04: 直近3か月で強いグループの候補から
          "grp21": lambda t: (grank(t["sym"], t["sd"], 21), -t["rs"]),
          "first_rs": lambda t: (0 if t["ai"] else 1, 0 if t["first"] else 1, -t["rs"]),
          "trend_rs": lambda t: (0 if t["ai"] else 1, 0 if t["rule"] in ("M", "V") else 1, -t["rs"]),
          "rev_rs": lambda t: (0 if t["ai"] else 1, 0 if t["rule"] in ("B", "C") else 1, -t["rs"]),
          "slope_big": lambda t: (0 if t["ai"] else 1, -t["s50"]),
          # 2026-10-29: 同じ日・同じ銘柄に押し目（B）と急落の底（C）の両方の合図が出たとき、どちらで買うか（今までは乱数の同点解消）。RSの高い順は今のルールと同じ
          "rs_dupC": lambda t: (0 if t["ai"] else 1, -t["rs"], 0 if t["rule"] == "C" else 1),
          "rs_dupM": lambda t: (0 if t["ai"] else 1, -t["rs"], 0 if t["rule"] == "M" else 1),
          "rs_dupV": lambda t: (0 if t["ai"] else 1, -t["rs"], 0 if t["rule"] == "V" else 1),
          "rs_dupB": lambda t: (0 if t["ai"] else 1, -t["rs"], 0 if t["rule"] == "B" else 1),
          "rs_low": lambda t: (1 if t["rule"] in ("E", "G", "U", "K", "D") else 0, 0 if t["ai"] else 1, -t["rs"]),   # 足した合図は空き枠だけ（同じ日の4つのルールの後）
          "v2cbm": lambda t: (0 if t["ai"] else 1, {"V": 0, "C": 1, "B": 2, "M": 3}.get(t["rule"], 4), -t["rs"]),
          "v2cbm_noai": lambda t: ({"V": 0, "C": 1, "B": 2, "M": 3}.get(t["rule"], 4), -t["rs"]),
          "reg": lambda t: (0 if t["ai"] else 1, -t["reg"]),
          # 直近の高値からの下落率が大きい順（2026-10-20）。AI半導体を先にするのは今のルール（RSの高い順）と同じ
          # RSの高い順に並べた後に、高値からの下落率が大きい順（2026-10-21 ユーザーの指示）。rsb{b}_dh{n}: RSを b 刻みにまとめ（b=1 は整数に丸めたRS）、同じまとまりの中は n 日の高値からの下落率が大きい順
          "rsb1_dh60": lambda t: (0 if t["ai"] else 1, -int(round(t["rs"]) // 1), t.get("dh60", 0.0)),
          "rsb5_dh20": lambda t: (0 if t["ai"] else 1, -int(round(t["rs"]) // 5), t.get("dh20", 0.0)),
          "rsb5_dh60": lambda t: (0 if t["ai"] else 1, -int(round(t["rs"]) // 5), t.get("dh60", 0.0)),
          "rsb5_dh252": lambda t: (0 if t["ai"] else 1, -int(round(t["rs"]) // 5), t.get("dh252", 0.0)),
          "rsb10_dh20": lambda t: (0 if t["ai"] else 1, -int(round(t["rs"]) // 10), t.get("dh20", 0.0)),
          "rsb10_dh60": lambda t: (0 if t["ai"] else 1, -int(round(t["rs"]) // 10), t.get("dh60", 0.0)),
          "rsb10_dh252": lambda t: (0 if t["ai"] else 1, -int(round(t["rs"]) // 10), t.get("dh252", 0.0)),
          "rsb20_dh60": lambda t: (0 if t["ai"] else 1, -int(round(t["rs"]) // 20), t.get("dh60", 0.0)),
          "dh20": lambda t: (0 if t["ai"] else 1, t.get("dh20", 0.0)),
          "dh60": lambda t: (0 if t["ai"] else 1, t.get("dh60", 0.0)),
          "dh252": lambda t: (0 if t["ai"] else 1, t.get("dh252", 0.0)),
          "rs80_dh60": lambda t: (0 if t["ai"] else 1, 0 if t["rs"] >= 80 else 1, t.get("dh60", 0.0)),
          # 2026-11-09 ユーザーの指示「直近の高値から50%以上株価が下落した銘柄を優先した方が利益が見込めるのでは？」→「テストして」:
          # 高値（60日・52週）から −X% 以上下げた候補を先に、その中とほかはRSの高い順（AI半導体を先にするのは今のルールと同じ）
          "adapt": lambda t: (0 if t["ai"] else 1, t.get("aprio", 0.0), -t["rs"]),   # 2026-11-12: 直近の成績の良いルールを先に
          "dd50_60": lambda t: (0 if t["ai"] else 1, 0 if t.get("dh60", 0.0) <= -0.50 else 1, -t["rs"]),
          "dd30_60": lambda t: (0 if t["ai"] else 1, 0 if t.get("dh60", 0.0) <= -0.30 else 1, -t["rs"]),
          "dd50_252": lambda t: (0 if t["ai"] else 1, 0 if t.get("dh252", 0.0) <= -0.50 else 1, -t["rs"]),
          "dd30_252": lambda t: (0 if t["ai"] else 1, 0 if t.get("dh252", 0.0) <= -0.30 else 1, -t["rs"]),
          "dd50_60_first": lambda t: (0 if t.get("dh60", 0.0) <= -0.50 else 1, 0 if t["ai"] else 1, -t["rs"]),   # AI半導体かどうかより先に
          "rev_dh60": lambda t: (0 if t["ai"] else 1, 0 if t["rule"] in ("B", "C") else 1, t.get("dh60", 0.0) if t["rule"] in ("B", "C") else -t["rs"]),
          # 2026-10-25: AIを先に買うのを合図で切り替える（AIを先に買う形が負けた5年を避けられるか）
          "rs_soxrel": lambda t: (0 if t["ai"] and t["sd"] in SOXREL else 1, -t["rs"]),
          # 2026-10-25: 金利・インフレの局面の日は AI半導体を先にしない（RSの高い順だけ）
          "rs_not_M_rate": lambda t: (0 if t["ai"] and t["sd"] not in KD["M_rate"] else 1, -t["rs"]),
          "rs_not_M_cpi": lambda t: (0 if t["ai"] and t["sd"] not in KD["M_cpi"] else 1, -t["rs"]),
          "rs_not_M_stag": lambda t: (0 if t["ai"] and t["sd"] not in KD["M_stag"] else 1, -t["rs"]),
          "rs_aiind": lambda t: (0 if t["ai"] and (ind_rank(t["sym"], t["sd"]) or 1.0) <= 0.2 else 1, -t["rs"]),
          "rs_recent": lambda t: (0 if t["ai"] and t.get("ai_good") else 1, -t["rs"]),
          # 2026-10-31: 早めの警告・S2の日は、AI以外を先に買う（ふだんはAIを先に）
          "rs_warn_out": lambda t: (0 if (t["ai"] if t["sd"] not in WARN else not t["ai"]) else 1, -t["rs"])}
    # 形: 名前 → 決まり（変えない項目は今のルール）
    BASE = {"rules": ("B", "C", "M", "V"), "prio": "slope", "streak": None, "slots": 4, "cap": 2, "etf": "reg", "stop": STOP, "rel8": False, "swap": None, "xsell": None, "s2": False, "close_stop": False, "hotwait": False, "c10": False, "kx": None, "kb": None, "bsect": False, "indtop": None, "tstop": None, "pstop": None, "m30": False, "c15": False, "lim2": False, "hadd": None, "ichi": False, "outside": False, "abn": None, "gem": None, "resv": None, "stg": None, "rr": None, "bmid": False, "c20": False, "vixrev": None}
    V1 = {"今のルール（傾きの小さい順）": {},
          "買う順番: RSの高い順": {"prio": "rs"},
          "買う順番: RSの高い順、同じ銘柄の2ルールは急落の底で買う": {"prio": "rs_dupC"},
          "買う順番: RSの高い順、同じ銘柄の2ルールは押し目で買う": {"prio": "rs_dupB"},
          "買う順番: RSの高い順、同じ銘柄の2ルールはミネルヴィニで買う": {"prio": "rs_dupM"},
          "買う順番: RSの高い順、同じ銘柄の2ルールは新高値V2で買う": {"prio": "rs_dupV"},
          "買う順番: RSの高い順（AI半導体を先にしない）": {"prio": "rs_noai"},
          "買う順番: RSの高い順（SOX÷S&P500が150日線より上の日だけAIを先に）": {"prio": "rs_soxrel"},
          "買う順番: RSの高い順（業種の3カ月の強さが上位20%のAIだけ先に）": {"prio": "rs_aiind"},
          "買う順番: RSの高い順（直近60取引日に終わった合図の成績がAIの方が良い日だけAIを先に）": {"prio": "rs_recent"},
          "買う順番: RSの高い順（早めの警告・S2の日はAI以外を先に）": {"prio": "rs_warn_out"},
          "テーマの外を、早めの警告・S2の日だけ先に買う": {"outfirst_warn": True},
          "下げの局面では買わない①テーマ指数が50日線より下の日は全部のルールで買わない": {"skip": ("th50", "all")},
          "下げの局面では買わない②テーマ指数が50日線より下の日は逆張りで買わない": {"skip": ("th50", "rev")},
          "下げの局面では買わない③SOXが50日線より下で線が下向きの日は買わない": {"skip": ("soxdn", "all")},
          "下げの局面では買わない④銘柄が50日線より下で線が下向きなら逆張りで買わない": {"skip": ("stock", "rev")},
          "下げの局面では買わない⑤早めの警告かS2の日は買わない": {"skip": ("warn", "all")},
          "下げの局面では買わない⑥テーマ指数が50日線より下なら5日線を上回るまで買わない": {"skip": ("thturn", "all")},
          # 2026-11-02: 下げの局面では、買うのを空き枠の半分まで（保有2銘柄までになるように買う。1銘柄の金額は今と同じ資金の1/4）
          "下げの局面では半分だけ買う⑦早めの警告かS2の日は保有2銘柄まで": {"half_in": "warn"},
          "下げの局面では半分だけ買う⑧テーマ指数が50日線より下の日は保有2銘柄まで": {"half_in": "th50"},
          # 2026-11-03: 特殊な下げ（SOXの下げ＋前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち2つ以上）の間
          "特殊な下げ⑨SOX−15%の間はテーマを買わない（テーマの外だけ）": {"skip": ("sp15", "theme")},
          "特殊な下げ⑩SOX−20%の間はテーマを買わない（テーマの外だけ）": {"skip": ("sp20", "theme")},
          "特殊な下げ⑪SOX−15%の間は全部買わない": {"skip": ("sp15", "all")},
          # 2026-11-08: SOXの下げの種類ごとに、テーマを買わない（87銘柄はテーマの外だけ買う）・保有2銘柄まで（tools/episode_features.py）
          "下げの種類①すべての下げの間はテーマを買わない": {"skip": ("epall", "theme")},
          "下げの種類②静かな下げ（VIX25未満・S&P500の下げが浅い）の間はテーマを買わない": {"skip": ("epcalm", "theme")},
          "下げの種類③信用の悪化（HYG/IEI−1.5%）の下げの間はテーマを買わない": {"skip": ("epcred", "theme")},
          "下げの種類④半年以内の2回目の下げの間はテーマを買わない": {"skip": ("ep2nd", "theme")},
          "下げの種類⑤すべての下げの間は保有2銘柄まで": {"half_in": "epall"},
          "下げの種類⑥静かな下げの間は保有2銘柄まで": {"half_in": "epcalm"},
          "下げの種類⑦信用の悪化の下げの間は保有2銘柄まで": {"half_in": "epcred"},
          "下げの種類⑧半年以内の2回目の下げの間は保有2銘柄まで": {"half_in": "ep2nd"},
          "下げの種類⑨大きな上げ（+50%）の後の静かな下げの間はテーマを買わない": {"skip": ("epbig50", "theme")},
          "下げの種類⑩大きな上げ（+80%）の後の静かな下げの間はテーマを買わない": {"skip": ("epbig80", "theme")},
          "下げの種類⑪大きな上げ（+50%）の後の静かな下げの間は保有2銘柄まで": {"half_in": "epbig50"},
          "下げの種類⑫大きな上げ（+80%）の後の静かな下げの間は保有2銘柄まで": {"half_in": "epbig80"},
          # 2026-11-08: 主導株（RSの上位10銘柄）が崩れたら
          "主導株⑬上位10銘柄の半分以上が50日線より下の日はテーマを買わない": {"skip": ("ldr50", "theme")},
          "主導株⑭SOXの下げの間で上位10銘柄の半分以上が50日線より下の日はテーマを買わない": {"skip": ("epldr50", "theme")},
          "主導株⑮⑭の日は保有2銘柄まで": {"half_in": "epldr50"},
          "主導株⑯⑭になった翌日にテーマ株を売り、⑭の日は買わない": {"skip": ("epldr50", "theme"), "ldrsell": "epldr50"},
          "主導株⑰SOXの下げの間で上位10銘柄の20日の高値からの下げの中央値が−10%以下の日はテーマを買わない": {"skip": ("epldd10", "theme")},
          "主導株⑱⑰になった翌日にテーマ株を売り、⑰の日は買わない": {"skip": ("epldd10", "theme"), "ldrsell": "epldd10"},
          # 2026-11-08: 大手4社（MSFT・GOOGL・AMZN・META）の決算の翌日の値動き
          "決算⑲大手4社のうち2社以上が決算の翌日に−5%以下なら20取引日テーマを買わない": {"skip": ("e2n20", "theme")},
          "決算⑳⑲の20取引日は保有2銘柄まで": {"half_in": "e2n20"},
          "決算㉑大手4社の決算の翌日の値動きの平均が−3%以下なら20取引日テーマを買わない": {"skip": ("eavg20", "theme")},
          "決算㉒㉑の20取引日は保有2銘柄まで": {"half_in": "eavg20"},
          "決算㉓㉑になった翌日にテーマ株を売り、20取引日買わない": {"skip": ("eavg20", "theme"), "ldrsell": "eavg20"},
          # 2026-12-04: 強かった銘柄（60取引日前にRS80以上）の崩れ
          "崩れ①強かった銘柄の60%以上が50日線の下でSOXが下向きの50日線の下の日はテーマを買わない": {"skip": ("l80sox", "theme")},
          "崩れ②①になった翌日にテーマ株を売り、①の日は買わない": {"skip": ("l80sox", "theme"), "ldrsell": "l80sox"},
          "崩れ③①の日は保有2銘柄まで": {"half_in": "l80sox"},
          "崩れ④テーマの業種の強かった銘柄の60%以上が50日線の下の日はテーマを買わない": {"skip": ("l80th", "theme")},
          "崩れ⑤④になった翌日にテーマ株を売り、④の日は買わない": {"skip": ("l80th", "theme"), "ldrsell": "l80th"},
          "崩れ⑥④でSOXが下向きの50日線の下の日になった翌日にテーマ株を売り、その日は買わない": {"skip": ("l80thsox", "theme"), "ldrsell": "l80thsox"},
          "決算㉔㉑を60取引日続ける": {"skip": ("eavg60", "theme")},
          "深い下げ①60日の高値から−50%以上の候補を先に（その中とほかはRSの高い順）": {"prio": "dd50_60"},
          "深い下げ②60日の高値から−30%以上の候補を先に": {"prio": "dd30_60"},
          "深い下げ③52週の高値から−50%以上の候補を先に": {"prio": "dd50_252"},
          "深い下げ④52週の高値から−30%以上の候補を先に": {"prio": "dd30_252"},
          "深い下げ⑤60日の高値から−50%以上の候補をAI半導体かどうかより先に": {"prio": "dd50_60_first"},
          "戻り①SOX−25%から3日で+10%の日に戻りの強い2銘柄（20日線割れで売る）": {"reb": ("A", 2, "ma20", 60, "reb")},
          "戻り②SOX−20%から5日で+8%の日に戻りの強い2銘柄（20日線割れで売る）": {"reb": ("B", 2, "ma20", 60, "reb")},
          "戻り③SOX−15%から5日で+7%の日に戻りの強い2銘柄（20日線割れで売る）": {"reb": ("C", 2, "ma20", 60, "reb")},
          "戻り④②を4銘柄": {"reb": ("B", 4, "ma20", 60, "reb")},
          "戻り⑤②を50日線割れで売る（最長120日）": {"reb": ("B", 2, "ma50", 120, "reb")},
          "戻り⑥②を20取引日持つ": {"reb": ("B", 2, "none", 20, "reb")},
          "戻り⑦（比べる用）②の日にRSの高い2銘柄": {"reb": ("B", 2, "ma20", 60, "rs")},
          # 2026-11-12: 上昇相場の時も買う・一人勝ちを狙う・状況に応じてルールを選ぶ
          "新しい買い①上昇相場に入った日に買う（空き枠だけ）": {"newsig": ("J_lo",)},
          "新しい買い②上昇相場に入った日に買う（一番先に）": {"newsig": ("J",)},
          "新しい買い③一人勝ち（SOXが50日線の下で、上向きの50日線の上・20日の高値）を一番先に": {"newsig": ("Z1",)},
          "新しい買い④一人勝ち（10日でSOXが下げ、銘柄は+10%以上かつSOXより15pt強く10日の高値）を一番先に": {"newsig": ("Z2",)},
          "状況で選ぶ①直近60取引日に売り終わった売買の平均がプラスのルールだけ買う": {"adapt": ("roll", 60, False)},
          "状況で選ぶ②直近120取引日の平均がプラスのルールだけ買う": {"adapt": ("roll", 120, False)},
          "状況で選ぶ③同じSOXの局面での過去の平均がプラスのルールだけ買う": {"adapt": ("reg", 30, False)},
          "状況で選ぶ④直近60取引日の平均が高いルールを先に買う（止めない）": {"adapt": ("roll", 60, True), "prio": "adapt"},
          "状況で選ぶ⑤同じSOXの局面での過去の平均が高いルールを先に買う（止めない）": {"adapt": ("reg", 30, True), "prio": "adapt"},
          "全部入り①新しい買い①③④と戻り⑤を足し、同じSOXの局面での過去の平均がプラスのルールだけ買う": {"newsig": ("J_lo", "Z1", "Z2"), "reb": ("B", 2, "ma50", 120, "reb"), "adapt": ("reg", 30, False)},
          "全部入り②新しい買い①③④と戻り⑤を足し、直近120取引日の平均がプラスのルールだけ買う": {"newsig": ("J_lo", "Z1", "Z2"), "reb": ("B", 2, "ma50", 120, "reb"), "adapt": ("roll", 120, False)},
          "全部入り③新しい買い①③④と戻り⑤を足すだけ": {"newsig": ("J_lo", "Z1", "Z2"), "reb": ("B", 2, "ma50", 120, "reb")},
          # 2026-11-13: 局面×指標×ニュースの組み合わせで、2015〜2021年の成績だけで作った決まり（tools/combo_search.py。OPT_BOOK=決まりのjson）
          "見出し①個別の悪材料の見出しがあれば見送る（2023年〜）": {"newsbad": "ind"},
          "見出し②業界全体の悪材料の週は見送る（2023年〜）": {"newsbad": "sector"},
          "見出し③個別の悪材料だけのとき見送り、業界全体の悪材料の週は買う（2023年〜）": {"newsbad": "ind_only"},
          "見出し④業界全体の悪材料の週の合図を先に買う（2023年〜）": {"newsbad": "sector_first"},
          "両方の期間で良かった①SOXが下向きの50日線の下の日は押し目を一番先に": {"regprio": ("B", "下↓")},
          "両方の期間で良かった②SOXが50日線の下で線が上向きの日に一人勝ち（逆行高）を足す": {"regadd": ("Z1", "下↑")},
          "組み合わせの決まり①見送るだけ": {"book": (os.environ.get("OPT_BOOK", ""), ("skip",))},
          "組み合わせの決まり②先に買うだけ": {"book": (os.environ.get("OPT_BOOK", ""), ("prio",))},
          "組み合わせの決まり③良い状況で新しい買い（上昇相場に入った日・一人勝ち）を足すだけ": {"book": (os.environ.get("OPT_BOOK", ""), ("add",))},
          "組み合わせの決まり④見送る・先に買う・足すの全部": {"book": (os.environ.get("OPT_BOOK", ""), ("skip", "prio", "add"))},
          # 2026-11-26: 強さの条件＋QQQの上で使う形（tools/combo_boost.py で2015〜2021年の成績だけで作った決まり）
          "組み合わせの決まり⑤良い状況の合図は2倍ETFで買う": {"book": (os.environ.get("OPT_BOOK", ""), ("boost",))},
          "組み合わせの決まり⑥強さの条件で止める87銘柄の合図でも良い状況なら買う": {"book": (os.environ.get("OPT_BOOK", ""), ("admit",))},
          "組み合わせの決まり⑦悪い状況の合図は見送る": {"book": (os.environ.get("OPT_BOOK", ""), ("skip2",))},
          "組み合わせの決まり⑧⑤と⑥": {"book": (os.environ.get("OPT_BOOK", ""), ("boost", "admit"))},
          "組み合わせの決まり⑨⑤と⑥と⑦": {"book": (os.environ.get("OPT_BOOK", ""), ("boost", "admit", "skip2"))},
          # 2026-11-12: 以前「惜しかった」信用取引の形（10/10 の古い土台）を今の土台で試し直す。金利は年7%と仮定
          "信用①6銘柄・信用取引1.5倍（1銘柄は資金の25%のまま）": {"slots": 6, "margin": (1.5, 0.07)},
          "信用②良い合図（急落の底のうち50日線の傾きが小さい20%）だけ、枠が埋まっていても信用取引で1つ別に買う": {"goodm": (0.07,)},
          "決算㉕平均−2%以下なら20取引日は保有2銘柄まで": {"half_in": "eavg2_20"},
          "決算㉖平均−4%以下なら20取引日は保有2銘柄まで": {"half_in": "eavg4_20"},
          "決算㉗平均−3%以下なら10取引日は保有2銘柄まで": {"half_in": "eavg10"},
          "決算㉘平均−3%以下なら40取引日は保有2銘柄まで": {"half_in": "eavg40"},
          "決算㉜平均−3%以下なら60取引日は保有2銘柄まで": {"half_in": "eavg60"},
          "決算㉝平均−2%以下なら40取引日は保有2銘柄まで": {"half_in": "eavg2_40"},
          "決算㉞平均−4%以下なら40取引日は保有2銘柄まで": {"half_in": "eavg4_40"},
          "決算㉟平均−2%以下なら60取引日は保有2銘柄まで": {"half_in": "eavg2_60"},
          "決算㊱平均−4%以下なら60取引日は保有2銘柄まで": {"half_in": "eavg4_60"},
          "決算㊲平均−3%以下なら30取引日は保有2銘柄まで": {"half_in": "eavg30"},
          "決算㊳平均−3%以下なら50取引日は保有2銘柄まで": {"half_in": "eavg50"},
          "決算㊴平均−4%以下なら40取引日は保有1銘柄まで": {"half_in": "eavg4_40", "half_n": 1},
          "決算㊵平均−4%以下なら40取引日は保有3銘柄まで": {"half_in": "eavg4_40", "half_n": 3},
          "決算㊶平均−4%以下なら翌日にテーマ株を売り40取引日買わない": {"skip": ("eavg4_40", "theme"), "ldrsell": "eavg4_40"},
          "決算㊷平均−4%以下なら20取引日は保有1銘柄まで": {"half_in": "eavg4_20", "half_n": 1},
          "決算㉙平均−2%以下なら翌日にテーマ株を売り20取引日買わない": {"skip": ("eavg2_20", "theme"), "ldrsell": "eavg2_20"},
          "決算㉚平均−4%以下なら翌日にテーマ株を売り20取引日買わない": {"skip": ("eavg4_20", "theme"), "ldrsell": "eavg4_20"},
          "決算㉛平均−3%以下なら翌日にテーマ株を売り10取引日買わない": {"skip": ("eavg10", "theme"), "ldrsell": "eavg10"},
          "決算㉜平均−3%以下なら翌日にテーマ株を売り40取引日買わない": {"skip": ("eavg40", "theme"), "ldrsell": "eavg40"},
          # 2026-11-03 ユーザーの指示「全て実行して」: 底に近いところで買う
          "買い下がり①合図で半分、終値が買値から5%下げたら残りの半分（押し目・急落の底）": {"buydown": (0.05, ("B", "C"))},
          "買い下がり②合図で半分、終値が買値から8%下げたら残りの半分（押し目・急落の底）": {"buydown": (0.08, ("B", "C"))},
          "横ばいの局面①テーマの30週線が横ばいの日は押し目を買わない": {"skip": ("thyoko", "B")},
          "横ばいの局面②テーマの30週線が横ばいの日は押し目と急落の底を買わない": {"skip": ("thyoko", "rev")},
          # 2026-11-03 ユーザーの指示「急落の底は1から3日、押し目は3から1週間に分けて、年率が良くなる日数を探して」
          "遅らせて買う 急落の底1日後": {"delay": ("C", 1)},
          "遅らせて買う 急落の底2日後": {"delay": ("C", 2)},
          "遅らせて買う 急落の底3日後": {"delay": ("C", 3)},
          "遅らせて買う 急落の底 合図の日の終値の2%下の指値（3日間）": {"delay": ("C", "lim", 0.02, 3)},
          "遅らせて買う 押し目3日後": {"delay": ("B", 3)},
          "遅らせて買う 押し目4日後": {"delay": ("B", 4)},
          "遅らせて買う 押し目5日後": {"delay": ("B", 5)},
          "遅らせて買う 押し目6日後": {"delay": ("B", 6)},
          "遅らせて買う 押し目7日後": {"delay": ("B", 7)},
          "遅らせて買う 押し目 合図の日の終値の3%下の指値（10日間）": {"delay": ("B", "lim", 0.03, 10)},
          "遅らせて買う 押し目 合図の日の終値の5%下の指値（10日間）": {"delay": ("B", "lim", 0.05, 10)},
          # 2026-12-14 ユーザーの指示「検証して」（次C）: 上の2形は今のルールの「急落の底の2%下の指値」を外していた（delay の欄が1つ）。急落の底の指値を残したまま押し目も指値で買う
          "急落の底の2%下の指値はそのまま 押し目を合図の日の終値の5%下の指値（10日間）で買う": {"delay": (("C", "lim", 0.02, 3), ("B", "lim", 0.05, 10))},
          "急落の底の2%下の指値はそのまま 押し目を合図の日の終値の3%下の指値（10日間）で買う": {"delay": (("C", "lim", 0.02, 3), ("B", "lim", 0.03, 10))},
          "弱いグループ①直近1か月で一番弱いグループの押し目・急落の底は買わない": {"gskip": ("rank", "rev")},
          "弱いグループ②グループが50日線より下で線が下向きなら押し目・急落の底は買わない": {"gskip": ("trend", "rev")},
          "弱いグループ③グループが50日線より下で線が下向きなら全部のルールで買わない": {"gskip": ("trend", "all")},
          "SOX200①SOXが200日線より下の間はテーマの押し目・急落の底を買わない": {"skip": ("sox200", "theme_rev")},
          "SOX200②SOXが200日線の5%上より下の間はテーマの押し目・急落の底を買わない": {"skip": ("sox200n5", "theme_rev")},
          "SOX200③SOXが200日線より下で50日線が下向きの間はテーマの押し目・急落の底を買わない": {"skip": ("sox200dn", "theme_rev")},
          "損切りが続いたら止める①3回続いたら10取引日止める": {"cb": (3, 3, 10)},
          "資金で止める①資金が最高値から15%下げたら全部売りSOXが20日線を上回るまで止める": {"ddstop": 0.15},
          "資金で止める②資金が最高値から20%下げたら全部売りSOXが20日線を上回るまで止める": {"ddstop": 0.20},
          "損切りを近く①警告かS2の日の合図は損切り8%": {"tightstop": ("warn", 0.08)},
          "損切りを近く②警告かS2の日の合図は損切り10%": {"tightstop": ("warn", 0.10)},
          "損切りを近く③特殊な下げの日の合図は損切り8%": {"tightstop": ("sp15", 0.08)},
          "損切りが続いたら止める⑤3回続いたらSOXが20日線を上回るまで止める": {"cb": (3, 3, 120, "sox20")},
          "損切りが続いたら止める⑤'15%の損切りだけを数えて3回続いたらSOXが20日線を上回るまで止める": {"cb": (3, 3, 120, "sox20", "stop")},
          "損切りが続いたら止める⑥3回続いたらSOXが上向きの50日線を上回るまで止める": {"cb": (3, 3, 120, "sox50up")},
          "損切りが続いたら止める⑦3回続いたら5取引日以上かつSOXが20日線を上回るまで止める": {"cb": (3, 3, 120, "min5_sox20")},
          "損切りが続いたら止める②3回続いたら20取引日止める": {"cb": (3, 3, 20)},
          "損切りが続いたら止める③2回続いたら10取引日止める": {"cb": (2, 2, 10)},
          "損切りが続いたら止める④直近5件のうち3件が損切りなら10取引日止める": {"cb": (5, 3, 10)},
          "局面に沿う①下落相場の銘柄は押し目・急落の底で買わない": {"rskip": ("down", "rev")},
          "局面に沿う②下落相場の銘柄は全部のルールで買わない": {"rskip": ("down", "all")},
          "局面に沿う③上昇相場は全部・レンジは押し目と急落の底だけ・下落相場は買わない": {"rskip": ("down", "match")},
          "局面に沿う④上昇相場の銘柄だけ買う": {"rskip": ("uponly", "all")},
          "局面に沿う⑤上昇相場か上げ（50日線より上で線が上向き）の銘柄だけ買う": {"rskip": ("upish", "all")},
          "局面に沿う④下落相場の銘柄の戻り売り（RSI2が90以上で空売り）": {"rshort": "rally"},
          "局面に沿う⑤下落相場の銘柄の安値割れの空売り": {"rshort": "breakdown"},
          "機関投資家①買った株と同じ金額のSOXXをいつも空売り（市場の下げを打ち消す）": {"hedge": "always"},
          "機関投資家②SOXが50日線より下で線が下向きのときに買った株だけSOXXで打ち消す": {"hedge": "soxdn"},
          "機関投資家③早めの警告かS2のときに買った株だけSOXXで打ち消す": {"hedge": "warn"},
          "機関投資家④ボラティリティ・ターゲティング（SOXの値動きが年率35%を超えるほど買う金額を減らす）": {"voltarget": 0.35},
          "機関投資家④'ボラティリティ・ターゲティング（SOXの値動きが年率45%を超えるほど買う金額を減らす）": {"voltarget": 0.45},
          "機関投資家④''ボラティリティ・ターゲティング（SOXの値動きが年率55%を超えるほど買う金額を減らす）": {"voltarget": 0.55},
          "機関投資家⑤トレンドに従う空売り（SOXが50日線より下で線が下向きの間、SOXXを1枠空売り）": {"short": ("soxdn", 1, -1.0)},
          "強いグループを先に①直近3か月で強いグループの候補から買う": {"prio": "grp63"},
          "強いグループを先に②直近1か月で強いグループの候補から買う": {"prio": "grp21"},
          "強いグループだけ③直近3か月で上位3／7のグループの候補だけ買う": {"gtop": (63, 3 / 7)},
          "強いグループだけ④直近1か月で上位3／7のグループの候補だけ買う": {"gtop": (21, 3 / 7)},
          "悪い流れ S2・様子見（全部買わない）": {"skip": ("s2", "all")},
          "悪い流れ S2・もっと下がってから（テーマの押し目・急落の底は20日の高値から25%以上下げた銘柄だけ）": {"deeper": ("s2", 0.25)},
          "悪い流れ S2・違うテーマ（テーマを買わずテーマの外だけ）": {"skip": ("s2", "theme")},
          "悪い流れ S2・空売り（SOXXを1枠）": {"short": ("s2", 1, -1.0)},
          "悪い流れ S2・違うテーマと空売り": {"skip": ("s2", "theme"), "short": ("s2", 1, -1.0)},
          "悪い流れ 警告かS2・様子見（全部買わない）": {"skip": ("warn", "all")},
          "悪い流れ 警告かS2・もっと下がってから（テーマの押し目・急落の底は20日の高値から25%以上下げた銘柄だけ）": {"deeper": ("warn", 0.25)},
          "悪い流れ 警告かS2・違うテーマ（テーマを買わずテーマの外だけ）": {"skip": ("warn", "theme")},
          "悪い流れ 警告かS2・空売り（SOXXを1枠）": {"short": ("warn", 1, -1.0)},
          "悪い流れ 警告かS2・違うテーマと空売り": {"skip": ("warn", "theme"), "short": ("warn", 1, -1.0)},
          "悪い流れ 悪いニュースが広がった週・様子見（全部買わない）": {"skip": ("news", "all")},
          "悪い流れ 悪いニュースが広がった週・もっと下がってから（テーマの押し目・急落の底は20日の高値から25%以上下げた銘柄だけ）": {"deeper": ("news", 0.25)},
          "悪い流れ 悪いニュースが広がった週・違うテーマ（テーマを買わずテーマの外だけ）": {"skip": ("news", "theme")},
          "悪い流れ 悪いニュースが広がった週・空売り（SOXXを1枠）": {"short": ("news", 1, -1.0)},
          "悪い流れ 悪いニュースが広がった週・違うテーマと空売り": {"skip": ("news", "theme"), "short": ("news", 1, -1.0)},
          "特殊な下げ⑫SOX−15%の間はテーマを買わない（戻す: 20日線）": {"skip": ("sp15x20", "theme")},
          "特殊な下げ⑬SOX−15%の間はテーマを買わない（戻す: 5日線）": {"skip": ("sp15x5", "theme")},
          "特殊な下げ⑭⑨に加えて戻すときテーマの外を売る（50日線）": {"skip": ("sp15", "theme"), "sellout": True},
          "特殊な下げ⑮⑫に加えて戻すときテーマの外を売る（20日線）": {"skip": ("sp15x20", "theme"), "sellout": True},
          "特殊な下げ⑯⑬に加えて戻すときテーマの外を売る（5日線）": {"skip": ("sp15x5", "theme"), "sellout": True},
          "買う順番: 続けての合図より初日の合図を先に、その中はRSの高い順": {"prio": "first_rs"},
          "買う順番: 順張りを先に、その中はRSの高い順": {"prio": "trend_rs"},
          "買う順番: 逆張りを先に、その中はRSの高い順": {"prio": "rev_rs"},
          "買う順番: 傾きの大きい順": {"prio": "slope_big"},
          "続けての合図は買わない（全部のルール、初日だけ）": {"streak": "all"},
          "続けての合図は買わない（押し目・急落の底だけ初日だけ）": {"streak": "rev"},
          "続けての合図は買わない（順張りだけ初日だけ）": {"streak": "trend"},
          "銘柄数3": {"slots": 3}, "銘柄数5": {"slots": 5}, "銘柄数6": {"slots": 6}, "銘柄数7": {"slots": 7},
          "同じ業種1銘柄まで": {"cap": 1}, "同じ業種の上限なし": {"cap": 0},
          "2倍ETFを使わない": {"etf": "none"}, "2倍ETFをいつでも使う": {"etf": "all"},
          "2倍ETFはSOXも上昇のときだけ": {"etf": "reg_sox"},   # 2026-10-23: S&P500 と半導体指数（SOX）の両方が100日線の上で線が上向きの日だけ
          "損切り10%（日中の逆指値）": {"stop": 0.10}, "損切り12%（日中の逆指値）": {"stop": 0.12},
          "損切り18%（日中の逆指値）": {"stop": 0.18}, "損切り20%（日中の逆指値）": {"stop": 0.20},   # 2026-11-06 ユーザーの指示「下落率が少なくなるように改善して」
          "決算の5営業日前からは買わない": {"earnskip": 5}, "決算の3営業日前からは買わない": {"earnskip": 3},
          "毎月3〜8日は買わない（コナーズ）": {"domskip": (3, 8)},
          "損が2回続いたら勝つまで金額を半分（ミネルヴィニ・オニール）": {"lossize": (2, 0.5)},
          "損が3回続いたら勝つまで金額を半分": {"lossize": (3, 0.5)},
          "5〜10月は2倍ETFを使わない（季節）": {"etf": "reg_season"},
          "待っている現金をQQQに置く": {"idle": "QQQ"}, "待っている現金をSPYに置く": {"idle": "SPY"},
          "待っている現金をQQQに置く（QQQの売り買いの両方に手数料）": {"idle": "QQQ_F2"},   # 2026-12-13 答え合わせ: 株を売った代金でQQQを買う側にも0.1%
          "待っている現金をQQQに置く（QQQが200日線の上のときだけ）": {"idle": "QQQ200"},
          "待っている現金をQQQに置く（QQQが50日線の上のときだけ）": {"idle": "QQQ50"},
          "待っている現金をQQQに置く（SOXが50日線の上のときだけ）": {"idle": "QQQS50"},
          "待っている現金をSPYに置く（SPYが200日線の上のときだけ）": {"idle": "SPY200"},
          "上がったら買い増す（順張り、20日以内に+5%で半分）": {"pyr": (0.05, 20, 0.5, ("M", "V"))},
          "段階的に増やす①下げの局面は半分→底の合図1つで3/4→2つ以上で全額、上昇の局面は2倍ETF": {"ladder": ("cnt", 0.5, True, False)},
          "段階的に増やす②下げの局面は1/4→合図1つごとに1/4ずつ増やす、上昇の局面は2倍ETF": {"ladder": ("cnt4", 0.25, True, False)},
          "段階的に増やす③①と同じで上昇の局面の2倍ETFなし": {"ladder": ("cnt", 0.5, False, False)},
          "段階的に増やす④下げの局面は半分→早い底の合図で3/4→確認の合図で全額、上昇の局面は2倍ETF": {"ladder": ("ec", 0.5, True, False)},
          "段階的に増やす⑤①に加えて、打診買いした保有に全額の段階で含み益なら残りを買い足す": {"ladder": ("cnt", 0.5, True, True)},
          "段階的に増やす⑥④に加えて、打診買いした保有に全額の段階で含み益なら残りを買い足す": {"ladder": ("ec", 0.5, True, True)},
          "段階的に増やす（比べる用）下げの局面はいつも半分": {"ladder": ("flat", 0.5, False, False)},
          "段階的に増やす（比べる用）上昇の局面は2倍ETFだけ": {"ladder": ("none", 1.0, True, False)},
          "上がったら買い増す（全部のルール、20日以内に+5%で半分）": {"pyr": (0.05, 20, 0.5, ("B", "C", "M", "V"))},
          "空き枠でSOXXを買う（コナーズ: SOXが200日線より上でRSI(2)≦5、5日線を上回ったら売る）": {"idx": ("CONR2", "ma5", 20, False)},
          "空き枠でSOXXを買う（コナーズ: VIXが10日線の5%上に3日、5日線を上回ったら売る）": {"idx": ("VIXS", "ma5", 20, False)},
          "ミネルヴィニを外す": {"rules": ("B", "C", "V")}, "急落の底を外す": {"rules": ("B", "M", "V")},
          "押し目を外す": {"rules": ("C", "M", "V")}, "新高値V2を外す": {"rules": ("B", "C", "M")},
          "P（保有が−8%かつSOXが20日の最高値から−5%で手じまう）": {"rel8": True},
          "P（保有が−6%かつSOXが−5%）": {"rel8": (0.06, 0.05)}, "P（保有が−10%かつSOXが−5%）": {"rel8": (0.10, 0.05)},
          "P（保有が−8%かつSOXが−3%）": {"rel8": (0.08, 0.03)}, "P（保有が−8%かつSOXが−7%）": {"rel8": (0.08, 0.07)},
          "P（保有が−8%、SOXの条件なし）": {"rel8": (0.08, -1.0)},
          "乗り換え（急落の底の合図で、含み益のある保有を寄り付きで売る）": {"swap": (("C",), 0.0, 0)},
          "乗り換え（急落の底の合図で、含み益+10%超の保有を寄り付きで売る）": {"swap": (("C",), 0.10, 0)},
          "乗り換え（RS≧80の急落の底の合図で、含み益のある保有を寄り付きで売る）": {"swap": (("C",), 0.0, 80)},
          "乗り換え（押し目・急落の底の合図で、含み益のある保有を寄り付きで売る）": {"swap": (("B", "C"), 0.0, 0)},
          "順張りの保有をMACDの弱気ダイバージェンスで売る": {"xsell": "macd"},
          "テーマ全体の急落（S2）の日は順張りの新しい買いを止める": {"s2": True},
          "損切りを引け値で判定（押し目以外、翌日の寄り付きで売る）": {"close_stop": True},
          "出来高2倍の大陰線で順張りも売る": {"xsell": "bear"},
          "急落の底の手じまいを10日線にする": {"c10": True},
          "過熱した順張りの合図は2日待って買う": {"hotwait": True}}
    # 見送った候補の確かめ直し（2026-10-17）: 市場全体の判定・横ばいの相場・押し目の見送り・強い業種
    for nm_, lab_ in (("spx_macd", "S&P500のMACDが0より下"), ("ndx_macd", "NASDAQ100のMACDが0より下"), ("vix20", "VIXが20以上")):
        V1[f"市場全体: {lab_}の日は順張りを買わない"] = {"kb": ("S_" + nm_, "trend")}
        V1[f"市場全体: {lab_}に変わった日に全部売る"] = {"kx": ("T_" + nm_, "all")}
    V1["横ばいの相場①: S&P500の局面（5日）が横ばいの日は買わない"] = {"kb": ("S_reg5_side", "all")}
    V1["横ばいの相場④: S&P500の局面（5日）が崩れ始めの日は買わず、崩れ始めに変わった日に全部売る"] = {"kb": ("S_reg5_crash", "all"), "kx": ("T_reg5_crash", "all")}
    V1["押し目: S&P500の局面（1日）が崩れ始めの日は押し目を買わない"] = {"kb": ("S_reg1_crash", "B")}
    V1["押し目: 崩れ始めの日・素材・通信の押し目を買わない"] = {"kb": ("S_reg1_crash", "B"), "bsect": True}
    V1["強い業種（3カ月の強さが上位20%）の銘柄だけ買う（全部のルール）"] = {"indtop": (0.2, ("B", "C", "M", "V"))}
    V1["強い業種（3カ月の強さが上位20%）の銘柄だけ買う（押し目・ミネルヴィニ）"] = {"indtop": (0.2, ("B", "M"))}
    # 見送った候補の確かめ直し（2026-10-17）: 売りの合図（やり直し_売りの合図の組み合わせ・売りの合図の組み合わせ・チャートの形と指標で売る・2倍ETFで売って買い直す・早めに売るルール・数値の調整）
    TR_, RV_, AL_ = ("M", "V"), ("B", "C"), ("B", "C", "M", "V")
    for lab_, nms_, rr_ in (("順張りをRSIの弱気ダイバージェンスで売る", ("rsi",), TR_), ("全部のルールをRSIの弱気ダイバージェンスで売る", ("rsi",), AL_),
                            ("順張りをOBVの弱気ダイバージェンスで売る", ("obv",), TR_), ("順張りをMFIかMACDの弱気ダイバージェンスで売る", ("mfi", "macd"), TR_),
                            ("順張りをOBVの弱気ダイバージェンスか遅行スパンで売る", ("obv", "chikou"), TR_), ("順張りをOBVかRSIの弱気ダイバージェンスで売る", ("obv", "rsi"), TR_),
                            ("順張りをMACDの弱気ダイバージェンスか遅行スパンで売る", ("macd", "chikou"), TR_), ("順張りをMACDの弱気ダイバージェンスかアイランドで売る", ("macd", "island"), TR_),
                            ("順張りをMACDの弱気ダイバージェンスか宵の明星で売る", ("macd", "evening"), TR_),
                            ("順張りをMACDの弱気ダイバージェンスの後の10日線割れで売る", ("c3",), TR_), ("全部のルールをMACDの弱気ダイバージェンスの後の10日線割れで売る", ("c3",), AL_),
                            ("全部のルールをダブルトップと出来高1.5倍で売る", ("c2",), AL_), ("順張りを三羽烏で売る", ("crows",), TR_), ("全部のルールを三羽烏で売る", ("crows",), AL_),
                            ("順張りを下放れ二本黒で売る", ("gap2",), TR_), ("逆張りをMACDのデッドクロスで売る", ("macddc",), RV_)):
        V1["売り: " + lab_] = {"xsell": (nms_, rr_)}
    V1["売り: 逆張りは買ってから20日で売る"] = {"tstop": (20, RV_)}
    V1["売り: 順張りは終値が買値の10%下で売る"] = {"pstop": (0.10, TR_)}
    for nm_ in [x for x in os.environ.get("OPT_DYNHALF", "").split(",") if x]:   # 2026-12-05: 守りの合図の日は保有2銘柄まで（合図の名前を環境変数で渡す）
        V1[f"守り（{nm_}）の日は保有2銘柄まで"] = {"half_in": nm_}
        V1[f"守り（{nm_}）の日は保有1銘柄まで"] = {"half_in": nm_, "half_n": 1}
        V1[f"守り（{nm_}）の日は保有3銘柄まで"] = {"half_in": nm_, "half_n": 3}   # 2026-12-07: 減らし方の度合い
        V1[f"守り（{nm_}）の日は1銘柄の金額を半分"] = {"half_sz": nm_, "half_szm": 0.5}
        V1[f"守り（{nm_}）の日は1銘柄の金額を4分の3"] = {"half_sz": nm_, "half_szm": 0.75}
        # 案キ（2026-12-13 ユーザーの指示「検証して」）: 守りの合図の日は、強い候補（合図の日に150日線が20取引日前より上でRS≧90）だけ買う。
        # 87銘柄ではテーマの外の候補はそのまま（「強さの条件」strong90@ と同じ）。保有の上限と組み合わせる
        V1[f"守り（{nm_}）の日は強い候補（150日線が上向きでRS≧90）だけ買う"] = {"rskip": (f"strong90@{nm_}", "all")}
        for n_ in (80, 85, 95):   # 2026-12-13 ユーザーの指示「検証して」: RSの線を変えても同じように良くなるか（選ぶためではなく、たまたまでないかを見る）
            V1[f"守り（{nm_}）の日は強い候補（150日線が上向きでRS≧{n_}）だけ買う"] = {"rskip": (f"strong{n_}@{nm_}", "all")}
    # 2026-12-12 ユーザーの指示「全て検証してみて」: 11月の下げで利益を出した投資家の手法から考えた案（`11月の下げで利益を出した投資家の手法と改善案_2026-12-12.md`）
    for nm_ in [x for x in os.environ.get("OPT_IDLEFLAG", "").split(",") if x]:   # 案1: 守りの日だけ待っている現金をBTAL（反ベータ）に
        V1[f"待っている現金をQQQ、守り（{nm_}）の日はBTALに置く"] = {"idle": f"QQQ_BTAL@{nm_}"}
        V1[f"待っている現金は現金、守り（{nm_}）の日はBTALに置く"] = {"idle": f"CASH_BTAL@{nm_}"}
    for nm_ in [x for x in os.environ.get("OPT_IDLEFLAG", "").split(",") if x]:   # 2026-12-12「臨機応変に」: 下げの合図の日だけ守る形
        V1[f"守り（{nm_}）の日は買わない"] = {"skip": (nm_, "all")}
        V1[f"守り（{nm_}）の日は待っている現金をPSQに置く"] = {"idle": f"CASH_PSQ@{nm_}"}
        V1[f"守り（{nm_}）が始まった翌朝に保有を全部売る"] = {"flagsell": nm_}
        V1[f"守り（{nm_}）の日は順張り（ミネルヴィニ・新高値）だけ買わない"] = {"skip": (nm_, "mom")}   # 案イ（2026-12-12「全て検証して」）
        V1[f"守り（{nm_}）が始まった翌朝に保有を2銘柄まで減らす（含み損の大きい順に売る）"] = {"trim": (nm_, 2)}   # 案エ（2026-12-12「検証して」）
        V1[f"守り（{nm_}）が始まった翌朝に保有を3銘柄まで減らす（含み損の大きい順に売る）"] = {"trim": (nm_, 3)}
        V1[f"守り（{nm_}）が始まった翌朝に保有を1銘柄まで減らす（含み損の大きい順に売る）"] = {"trim": (nm_, 1)}
        for n_ in (1, 2):   # 案オ（2026-12-12「両方検証して」）: 下げが続いたときだけ減らす
            V1[f"守り（{nm_}）が5取引日続きQQQが始まった日より下なら翌朝に保有を{n_}銘柄まで減らす（含み損の大きい順に売る）"] = {"trim": (f"{nm_}@続く5", n_)}
    V1["待っている現金を上げ相場（QQQが200日線の上）はQQQ、下げ相場はBTALに置く"] = {"idle": "QQQ200_BTAL"}   # 案2
    V1["待っている現金をBTALに置く（いつも）"] = {"idle": "BTAL"}   # 比べる用
    V1["アンカードVWAPの押し目（ルック）を足す（RSの高い順）"] = {"newsig": ("AV_lo",)}   # 案4（87銘柄は87銘柄、全業種はAI関連の業種の銘柄で合図を探す）
    V1["アンカードVWAPの押し目（ルック）を一番先に買う"] = {"newsig": ("AV",)}
    V1["急落の底は同時に1銘柄まで"] = {"rcap": (("C",), 1)}   # 案A
    V1["急落の底は同時に2銘柄まで"] = {"rcap": (("C",), 2)}
    V1["急落の底は2倍ETFを使わない"] = {"no2x": ("C",)}
    V1["1日に新しく買うのは2銘柄まで"] = {"daycap": 2}   # 案B
    V1["1日に新しく買うのは1銘柄まで"] = {"daycap": 1}
    V1["売り: 逆張りは終値が買値の7%下で売る"] = {"pstop": (0.07, RV_)}
    # 2026-12-04 ユーザーの指示「どちらも検証して」: 下げの最中に持っている株を守る（買ってすぐの下げだけ早めに切る。その後は今の15%）
    V1["早めの損切り①急落の底は買ってから5日以内に終値が買値の8%下なら翌朝売る"] = {"pstop": (0.08, ("C",), 5)}
    V1["早めの損切り②急落の底は買ってから5日以内に終値が買値の6%下なら翌朝売る"] = {"pstop": (0.06, ("C",), 5)}
    V1["早めの損切り③急落の底は買ってから10日以内に終値が買値の8%下なら翌朝売る"] = {"pstop": (0.08, ("C",), 10)}
    V1["早めの損切り④押し目と急落の底は買ってから5日以内に終値が買値の8%下なら翌朝売る"] = {"pstop": (0.08, ("B", "C"), 5)}
    V1["早めの損切り⑤全部の合図は買ってから5日以内に終値が買値の8%下なら翌朝売る"] = {"pstop": (0.08, ("B", "C", "M", "V", "W"), 5)}
    V1["早めの損切り⑥全部の合図は買ってから3日以内に終値が買値の6%下なら翌朝売る"] = {"pstop": (0.06, ("B", "C", "M", "V", "W"), 3)}
    V1["ミネルヴィニの手じまいを30日線にする"] = {"m30": True}
    V1["急落の底をRSI(2)≦15にする（OPT_C15=1 で動かす）"] = {"c15": True}
    # 見送った候補の確かめ直し（2026-10-17）: 買い方・新しい合図・買う順番
    V1["テーマの外の強い銘柄で空き枠を埋める（OPT_OUTSIDE=1、毎朝のツールと同じ）"] = {"outside": True}
    for n_ in (70, 80, 90):   # 2026-11-22: 強さの条件（長い下げの検証の⑪）
        V1[f"強さの条件: 87銘柄は150日線が上向きでRS≧{n_}の銘柄だけ買う"] = {"rskip": (f"strong{n_}", "all")}
    V1["弱い87銘柄（150日線が上向きでRS≧90を満たさない）は同時に1銘柄まで"] = {"rskip": ("weakcap1", "all")}
    V1["弱い87銘柄（150日線が上向きでRS≧90を満たさない）は同時に2銘柄まで"] = {"rskip": ("weakcap2", "all")}
    V1["弱い87銘柄（150日線が上向きでRS≧90を満たさない）は半分の金額で買う"] = {"rskip": ("weakhalf", "all")}
    V1["崩れたリーダー（直前3か月にRS≧90、合図の日にRS<70）の87銘柄は買わない"] = {"rskip": ("fallen90_70", "all")}
    V1["崩れたリーダー（直前3か月にRS≧90、合図の日にRS<80）の87銘柄は買わない"] = {"rskip": ("fallen90_80", "all")}
    for reg_, lab_ in (("both200", "SOXとS&P500が両方200日線の下"), ("sox200", "SOXが200日線の下"), ("s2", "SOXが60日の最高値から−10%以下（S2）"),
                       ("sp15", "特殊な下げの印"), ("sox200dn", "SOXが200日線の下で50日線が下向き")):
        V1[f"強さの条件: {lab_}の日だけ、87銘柄は150日線が上向きでRS≧90の銘柄だけ買う"] = {"rskip": (f"strong90@{reg_}", "all")}
    # 2026-11-22 ユーザーの指示「全て検証して」: 87銘柄の割合で守りに入り、下げ止まりの合図で攻め（今のルール）に戻す
    BRL = {"b50": "87銘柄の50日線より上が30%未満の日", "b50h": "87銘柄の50日線より上が30%未満で守り・50%以上で戻す",
           "b50nl": "87銘柄の50日線より上が30%未満で守り・60日安値の銘柄が2%以下の日が5日続き50日線より上が40%以上で戻す",
           "b200h": "87銘柄の200日線より上が40%未満で守り・55%以上で戻す", "b50w30": "87銘柄の50日線より上が30%未満で守り・SOXがステージ2で戻す"}
    for reg_, lab_ in BRL.items():
        V1[f"切り替え: {lab_}（守りは強さの条件）"] = {"rskip": (f"strong90@{reg_}", "all")}
        V1[f"切り替え: {lab_}（守りは87銘柄を買わずテーマの外だけ）"] = {"rskip": (f"no87@{reg_}", "all")}
    # 保有全体の異常（2026-10-18 ユーザーの指示「全ての銘柄が損切りに達した異常事態を対策できなかったことが問題」）
    for n_, x_, md_ in ((2, 0.08, "loser"), (2, 0.10, "loser"), (3, 0.08, "loser"), (3, 0.10, "loser"), ("all", 0.05, "loser"), ("all", 0.08, "loser"),
                        (2, 0.08, "all"), (3, 0.10, "all")):
        who_ = "保有が全部（2銘柄以上）" if n_ == "all" else f"{n_}銘柄以上"
        what_ = "損の出ている保有" if md_ == "loser" else "全部の保有"
        V1[f"異常: {who_}が買値から−{x_ * 100:g}%以下になったら、{what_}を翌朝売る"] = {"abn": (n_, x_, md_)}
    V1["押し目・急落の底を寄り付きの2%下の指値で買う"] = {"lim2": True}
    V1["順張りは半分を合図で買い、残りは3%下に10日の指値で買い足す"] = {"hadd": (0.03, 10, ("M", "V"))}
    V1["順張りは一目の転換線が基準線より上のときだけ買う"] = {"ichi": True}
    V1["決算後のドリフトを空き枠で買う（OPT_EXTRA=E）"] = {"rules": ("B", "C", "M", "V", "E"), "prio": "rs_low"}
    V1["窓を開けた日（−3%以下・VIX≧20）に買い5日で売る、空き枠で（OPT_EXTRA=G）"] = {"rules": ("B", "C", "M", "V", "G"), "prio": "rs_low"}
    V1["窓を開けた日（−3%以下・VIX≧20）に買い5日で売る、同じ順位で（OPT_EXTRA=G）"] = {"rules": ("B", "C", "M", "V", "G")}
    V1["上昇相場の短い押し（RSI(2)≦10）を空き枠で買う（OPT_EXTRA=U）"] = {"rules": ("B", "C", "M", "V", "U"), "prio": "rs_low"}
    V1["クレノー（監視銘柄の上位20%）を空き枠で買う（OPT_EXTRA=K）"] = {"rules": ("B", "C", "M", "V", "K"), "prio": "rs_low"}
    V1["リーダーの押し目の包み足を足す（OPT_EXTRA=L）"] = {"rules": ("B", "C", "M", "V", "L")}
    V1["ミネルヴィニの代わりにリーダーの押し目の包み足（OPT_EXTRA=L）"] = {"rules": ("B", "C", "L", "V")}
    V1["買う順番: AI半導体を先に、新高値V2→急落の底→押し目→ミネルヴィニ、その中はRSの高い順"] = {"prio": "v2cbm"}
    V1["買う順番: 新高値V2→急落の底→押し目→ミネルヴィニ、その中はRSの高い順"] = {"prio": "v2cbm_noai"}
    V1["買う順番: 60日のトレンドラインの角度が大きい順（AI半導体を先に）"] = {"prio": "reg"}
    V1["押し目・急落の底をGeminiの3段階（反転の足30%→20日線の上抜け40%→戻り高値の上抜け30%）・20日線割れで売る"] = {"gem": (("g3", "ma20"), ('B', 'C'))}
    V1["急落の底だけをGeminiの3段階（反転の足30%→20日線の上抜け40%→戻り高値の上抜け30%）・20日線割れで売る"] = {"gem": (("g3", "ma20"), ('C',))}
    V1["押し目・急落の底をGeminiの3段階（反転の足30%→20日線の上抜け40%→戻り高値の上抜け30%）・上のバンドで売る"] = {"gem": (("g3", "band"), ('B', 'C'))}
    V1["急落の底だけをGeminiの3段階（反転の足30%→20日線の上抜け40%→戻り高値の上抜け30%）・上のバンドで売る"] = {"gem": (("g3", "band"), ('C',))}
    V1["押し目・急落の底を20日線を2日続けて上回ってから買う・20日線割れで売る"] = {"gem": (("ma2", "ma20"), ('B', 'C'))}
    V1["急落の底だけを20日線を2日続けて上回ってから買う・20日線割れで売る"] = {"gem": (("ma2", "ma20"), ('C',))}
    V1["押し目・急落の底を20日線を2日続けて上回ってから買う・上のバンドで売る"] = {"gem": (("ma2", "band"), ('B', 'C'))}
    V1["急落の底だけを20日線を2日続けて上回ってから買う・上のバンドで売る"] = {"gem": (("ma2", "band"), ('C',))}
    V1["買う順番: RSの高い順（整数に丸めたRS）、同じRSの中は60日の高値からの下落率が大きい順"] = {"prio": "rsb1_dh60"}
    V1["買う順番: RSを5刻みで高い順、同じ刻みの中は20日の高値からの下落率が大きい順"] = {"prio": "rsb5_dh20"}
    V1["買う順番: RSを5刻みで高い順、同じ刻みの中は60日の高値からの下落率が大きい順"] = {"prio": "rsb5_dh60"}
    V1["買う順番: RSを5刻みで高い順、同じ刻みの中は52週の高値からの下落率が大きい順"] = {"prio": "rsb5_dh252"}
    V1["買う順番: RSを10刻みで高い順、同じ刻みの中は20日の高値からの下落率が大きい順"] = {"prio": "rsb10_dh20"}
    V1["買う順番: RSを10刻みで高い順、同じ刻みの中は60日の高値からの下落率が大きい順"] = {"prio": "rsb10_dh60"}
    V1["買う順番: RSを10刻みで高い順、同じ刻みの中は52週の高値からの下落率が大きい順"] = {"prio": "rsb10_dh252"}
    V1["買う順番: RSを20刻みで高い順、同じ刻みの中は60日の高値からの下落率が大きい順"] = {"prio": "rsb20_dh60"}
    V1["押し目・急落の底: 合図で20%→出来高1.5倍の陽線で前日の高値超えで40%→20日線を2日続けて上回ったら残り、売りは今のルール（ムームーAIの3段階）"] = {"stg": (("m3", "rule"), ('B', 'C'))}
    V1["急落の底だけ: 合図で20%→出来高1.5倍の陽線で前日の高値超えで40%→20日線を2日続けて上回ったら残り、売りは今のルール（ムームーAIの3段階）"] = {"stg": (("m3", "rule"), ('C',))}
    V1["押し目・急落の底: 合図で20%→出来高1.5倍の陽線で前日の高値超えで40%→20日線を2日続けて上回ったら残り、売りは20日線割れ（ムームーAIの3段階）"] = {"stg": (("m3", "ma20"), ('B', 'C'))}
    V1["急落の底だけ: 合図で20%→出来高1.5倍の陽線で前日の高値超えで40%→20日線を2日続けて上回ったら残り、売りは20日線割れ（ムームーAIの3段階）"] = {"stg": (("m3", "ma20"), ('C',))}
    V1["押し目・急落の底: 合図で20%→20日線を2日続けて上回ったら残り80%、売りは今のルール（ムームーAIの3段階）"] = {"stg": (("m2", "rule"), ('B', 'C'))}
    V1["急落の底だけ: 合図で20%→20日線を2日続けて上回ったら残り80%、売りは今のルール（ムームーAIの3段階）"] = {"stg": (("m2", "rule"), ('C',))}
    V1["押し目・急落の底: 合図で20%→20日線を2日続けて上回ったら残り80%、売りは20日線割れ（ムームーAIの3段階）"] = {"stg": (("m2", "ma20"), ('B', 'C'))}
    V1["急落の底だけ: 合図で20%→20日線を2日続けて上回ったら残り80%、売りは20日線割れ（ムームーAIの3段階）"] = {"stg": (("m2", "ma20"), ('C',))}
    V1["10年金利が上昇局面の日は2倍ETFを使わない（元の株で買う）"] = {"etf": "reg_not_M_rate"}
    V1["10年金利が100日線より上で上向きの日は2倍ETFを使わない（数値違い）"] = {"etf": "reg_not_M_rate100"}
    V1["10年金利が20取引日前より高い日は2倍ETFを使わない（数値違い）"] = {"etf": "reg_not_M_rate20d"}
    V1["10年金利が上昇局面の日はAI半導体を先に買わない"] = {"prio": "rs_not_M_rate"}
    V1["10年金利が上昇局面の日は新しい買いを止める"] = {"kb": ("M_rate", "all")}
    V1["物価の伸びが再加速の日は2倍ETFを使わない（元の株で買う）"] = {"etf": "reg_not_M_cpi"}
    V1["物価の伸びが再加速の日はAI半導体を先に買わない"] = {"prio": "rs_not_M_cpi"}
    V1["物価の伸びが再加速の日は新しい買いを止める"] = {"kb": ("M_cpi", "all")}
    V1["物価の伸びが再加速し雇用が弱いの日は2倍ETFを使わない（元の株で買う）"] = {"etf": "reg_not_M_stag"}
    V1["物価の伸びが再加速し雇用が弱いの日はAI半導体を先に買わない"] = {"prio": "rs_not_M_stag"}
    V1["物価の伸びが再加速し雇用が弱いの日は新しい買いを止める"] = {"kb": ("M_stag", "all")}
    V1["押し目の利益確定を中央線（20日線）の指値にする（ちょる子氏）"] = {"bmid": True}
    V1["急落の底は終値が20日線を上回ったら売る（ちょる子氏の中央線）"] = {"c20": True}
    V1["逆張り（押し目・急落の底）はVIXが20以上の日だけ買う"] = {"vixrev": (20, ("B", "C"))}
    V1["逆張り（押し目・急落の底）はVIXが25以上の日だけ買う"] = {"vixrev": (25, ("B", "C"))}
    V1["逆張り（押し目・急落の底）はVIXが30以上の日だけ買う"] = {"vixrev": (30, ("B", "C"))}
    V1["急落の底だけVIXが25以上の日だけ買う"] = {"vixrev": (25, ("C",))}
    V1["急落の底だけVIXが30以上の日だけ買う"] = {"vixrev": (30, ("C",))}
    V1["全部のルールをVIXが25以上の日だけ買う（0か100か）"] = {"vixrev": (25, ("B", "C", "M", "V"))}
    V1["材料のない−3%の急落を買い中央線で売るルールを足す（OPT_EXTRA=D）"] = {"rules": ("B", "C", "M", "V", "D")}
    V1["材料のない−3%の急落を空き枠で買う（OPT_EXTRA=D）"] = {"rules": ("B", "C", "M", "V", "D"), "prio": "rs_low"}
    V1["S&P500が150日線で横ばいの日の順張りだけペトラリア式（損切り4%・+6%で半分・残りは20日線割れ）"] = {"rr": ((0.04, 0.06, 0.5, ('ma20',)), ("M", "V"), "S_reg5_side")}
    V1["S&P500が150日線で横ばいの日の順張りだけペトラリア式（損切り8%・+12%で半分・残りは20日線割れ）"] = {"rr": ((0.08, 0.12, 0.5, ('ma20',)), ("M", "V"), "S_reg5_side")}
    V1["S&P500が100日線で上昇でない日の順張りだけペトラリア式（損切り4%・+6%で半分・残りは20日線割れ）"] = {"rr": ((0.04, 0.06, 0.5, ('ma20',)), ("M", "V"), "NOT_ETFUP")}
    V1["S&P500が100日線で上昇でない日の順張りだけペトラリア式（損切り8%・+12%で半分・残りは20日線割れ）"] = {"rr": ((0.08, 0.12, 0.5, ('ma20',)), ("M", "V"), "NOT_ETFUP")}
    V1["ペトラリア氏の買い方を5つ目のルールに足す（OPT_EXTRA=P）"] = {"rules": ("B", "C", "M", "V", "P")}
    V1["ペトラリア氏の下降トレンドラインの上抜けを5つ目のルールに足す（OPT_EXTRA=Q）"] = {"rules": ("B", "C", "M", "V", "Q")}
    V1["順張りを損切り7%・+20%で全部売る（ミネルヴィニの本）"] = {"rr": ((0.07, 0.2, 1.0, None), ("M", "V", "P", "Q"))}
    V1["順張りを損切り8%・+20%で全部売る（オニールの本）"] = {"rr": ((0.08, 0.2, 1.0, None), ("M", "V", "P", "Q"))}
    V1["順張りを損切り4%・+6%で半分売り建値へ・残りは+12%（ペトラリア氏、1.5倍と3倍）"] = {"rr": ((0.04, 0.06, 0.5, ('t', 0.12)), ("M", "V", "P", "Q"))}
    V1["順張りを損切り4%・+6%で半分売り建値へ・残りは+20%（ペトラリア氏、1.5倍と5倍）"] = {"rr": ((0.04, 0.06, 0.5, ('t', 0.2)), ("M", "V", "P", "Q"))}
    V1["順張りを損切り4%・+6%で半分売り建値へ・残りは20日線割れ（ペトラリア氏のAMDの例）"] = {"rr": ((0.04, 0.06, 0.5, ('ma20',)), ("M", "V", "P", "Q"))}
    V1["順張りを損切り8%・+12%で半分売り建値へ・残りは+24%（1.5倍と3倍）"] = {"rr": ((0.08, 0.12, 0.5, ('t', 0.24)), ("M", "V", "P", "Q"))}
    V1["順張りを損切り8%・+12%で半分売り建値へ・残りは+40%（1.5倍と5倍）"] = {"rr": ((0.08, 0.12, 0.5, ('t', 0.4)), ("M", "V", "P", "Q"))}
    V1["順張りを損切り8%・+12%で半分売り建値へ・残りは20日線割れ"] = {"rr": ((0.08, 0.12, 0.5, ('ma20',)), ("M", "V", "P", "Q"))}
    V1["予約（B）も買う（押し目・ミネルヴィニ・新高値V2。OPT_RESV=1）"] = {"resv": ("B", "M", "V")}
    V1["予約（B）は押し目だけ買う（OPT_RESV=1）"] = {"resv": ("B",)}
    V1["予約（B）は順張り（ミネルヴィニ・新高値V2）だけ買う（OPT_RESV=1）"] = {"resv": ("M", "V")}
    V1["買う順番: 20日の高値からの下落率が大きい順"] = {"prio": "dh20"}
    V1["買う順番: 60日の高値からの下落率が大きい順"] = {"prio": "dh60"}
    V1["買う順番: 52週の高値からの下落率が大きい順"] = {"prio": "dh252"}
    V1["買う順番: RS80以上を先に、その中は60日の高値からの下落率が大きい順"] = {"prio": "rs80_dh60"}
    V1["買う順番: 押し目・急落の底を先に60日の高値からの下落率が大きい順、次に順張りをRSの高い順"] = {"prio": "rev_dh60"}
    for k_ in K4G:   # K4 の数値違いは、損の出ている保有を売る形だけ
        V1[f"信用{k_}: 損の出ている保有を翌朝に売る"] = {"kx": (k_, "loser")}
    for k_ in ("K1", "K2", "K3", "K4", "K5"):   # 信用の材料（2026-10-17）
        V1[f"信用{k_}: 損の出ている保有を翌朝に売る"] = {"kx": (k_, "loser")}
        V1[f"信用{k_}: 買値から−8%以下の保有を翌朝に売る"] = {"kx": (k_, "rel8")}
        V1[f"信用{k_}: 全部の保有を翌朝に売る"] = {"kx": (k_, "all")}
        V1[f"信用{k_}: その日は順張りの新しい買いを止める"] = {"kb": (k_, "trend")}
        V1[f"信用{k_}: その日は全部の新しい買いを止める"] = {"kb": (k_, "all")}
        V1[f"信用{k_}: ハイイールド債が10日線を上回るまで全部の新しい買いを止める"] = {"kb": (k_, "until")}
    # 2026-11-06: 市場の底の合図の使い方（3通り）。底の合図の名前と説明
    BN = {"FTD_N": "フォロースルー・デー（ナスダック、オニール）", "FTD_S": "フォロースルー・デー（SOX）", "ZBT": "ブレス・スラスト（ツバイク）",
          "P50": "50日線より上の銘柄が15%以下から30%以上", "D90": "90%の下げの日の後の90%の上げの日", "NLPK": "新安値の数のピークアウト",
          "MCC": "マクレラン・オシレーターが−100未満から0超え", "VIXPK": "VIXが30超えの後に20日線を下回る", "RSI_S": "SOXのRSI(14)が30以下から50超え",
          "MACD0": "SOXのMACDとシグナルが0超え", "MAUP": "SOXの5日線＞25日線＞75日線でどれも上向き", "W30": "SOXが上向きの30週線の上（ワインスタインのステージ2）",
          "MI": "モメンタム指数（騰落の200日平均）が0超え（ワインスタイン）", "NHNL": "新高値−新安値がプラスに転じる", "WB": "SOXのW型の底（ボリンジャー）"}
    for k_, lab_ in BN.items():
        V1[f"底を待つ: {lab_}"] = {"skip": ("wait_" + k_, "theme")}
        V1[f"底の後40日は2倍ETF: {lab_}"] = {"etf": "boost_" + k_}
        V1[f"底でSOXXを1枠: {lab_}"] = {"idx": (k_, "ma50", 120, True)}
    if os.environ.get("OPT_LISTFORMS"):   # 2026-11-12: 全部の形の名前を書き出して終わる（古い・甘い検証のやり直し用）
        json.dump(list(V1), open(os.environ["OPT_LISTFORMS"], "w"), ensure_ascii=False)
        print(f"形の数 {len(V1)}", file=sys.stderr)
        return
    combos = [x for x in os.environ.get("OPT_COMBO", "").split(";") if x]
    if os.environ.get("OPT_COMBO_FILE"):   # 2026-12-13（次A）: 形が多いと環境変数の長さの上限（128KB）を超えるので、形の一覧をjsonのファイルで渡す
        combos = [x for x in json.load(open(os.environ["OPT_COMBO_FILE"])) if x]
    forms = list(V1.items()) if part == 1 else [("今のルール（傾きの小さい順）", {})] + [
        (c, {k: v for nm in c.split("＋") for k, v in V1[nm].items()}) for c in combos]

    def make(spec):
        sp = {**BASE, **spec}
        trs = [t for t in stock_trades(sp["stop"], sp["rel8"], sp["xsell"], sp["close_stop"], sp["hotwait"], sp["c10"], sp["kx"], sp["tstop"], sp["pstop"], sp["m30"],
                                       sp["lim2"], sp["hadd"], sp["gem"], sp["stg"], sp["rr"], sp["bmid"], sp["c20"], delay=sp.get("delay"))
               if t["rule"] in sp["rules"] and (not t["x"] or (t["x"] == "c15" and sp["c15"]) or (t["x"] == "out" and sp["outside"])
                                                 or (t["x"] == "resv" and sp["resv"] and t["rule"] in sp["resv"]))]
        if os.environ.get("OPT_BPRIO", "1") == "1":   # 2026-12-13（答え合わせ）: 同じ日・同じ銘柄に押し目と急落の底の合図が両方出たら押し目だけ（2026-10-30 ユーザー決定。毎朝のツールと同じ）
            # 2026-12-13 ユーザーの指示「全て検証して」（案1）で既定にした。以前の数え方（乱数でどちらか）は OPT_BPRIO=0
            bset_ = {(t["sym"], t.get("sig")) for t in trs if t["rule"] == "B"} | last_bs[0]   # 2026-12-14（次C）: 遅らせた押し目は買えなかった合図も
            trs = [t for t in trs if not (t["rule"] == "C" and (t["sym"], t.get("sig")) in bset_)]
        if sp["vixrev"]:   # 逆張りは市場の恐怖が大きい日だけ買う（2026-10-26、ちょる子氏の Fear & Greed 20未満の代わりにVIX）: 合図の日のVIXの終値が thr 以上の日だけ
            thr_, rr_ = sp["vixrev"]
            trs = [t for t in trs if t["rule"] not in rr_ or (VIXC.get(t["sd"]) or 0) >= thr_]
        if sp["ichi"]:   # 順張りは、合図の日に一目の転換線＞基準線のときだけ買う（--stage filter）
            trs = [t for t in trs if t["ichi"]]
        if sp["kb"]:   # 信用の悪化の日（合図の日の引けで判定）は新しい買いを止める
            kk, km = sp["kb"]
            stopd = KU[kk] if km == "until" else KD[kk]
            trs = [t for t in trs if not (t["sd"] in stopd and (km in ("all", "until") or (km == "trend" and t["rule"] in ("M", "V")) or (km == "B" and t["rule"] == "B")))]
        if sp["bsect"]:   # 押し目の損切りの共通点（backtest_b3_stopouts.py）: 素材（Basic Materials）・通信（Communication Services）のセクターの押し目は買わない
            trs = [t for t in trs if not (t["rule"] == "B" and sector_of(t["sym"]) in ("Basic Materials", "Communication Services"))]
        if sp["indtop"]:   # 強い業種だけに当てる（backtest_industry.py）: 合図の日に業種の3カ月の強さが上位 thr 以内の銘柄だけ買う
            thr_, rr_ = sp["indtop"]
            trs = [t for t in trs if t["rule"] not in rr_ or ind_rank(t["sym"], t["sd"]) <= thr_]
        if sp["s2"]:   # S2（SOXが直近60取引日の最高値から−10%以上下）の合図の日は、順張り（M・V）を買わない
            trs = [t for t in trs if not (t["s2"] and t["rule"] in ("M", "V"))]
        if sp["streak"]:
            keep = {"all": ("B", "C", "M", "V"), "rev": ("B", "C"), "trend": ("M", "V")}[sp["streak"]]
            trs = [t for t in trs if t["first"] or t["rule"] not in keep]
        if sp["prio"] == "rs_recent":   # 合図の日の前の60取引日に終わった合図（株の損益）の平均を、AIとそれ以外で比べる
            ex_ = {}
            for t in trs:
                if t.get("ghost") or t["out"] not in di:
                    continue
                a_ = ex_.setdefault(t["out"], [0.0, 0, 0.0, 0])
                r_ = t["path"][t["out"]] - 1
                if t["ai"]:
                    a_[0] += r_; a_[1] += 1
                else:
                    a_[2] += r_; a_[3] += 1
            cum, acc = [], [0.0, 0, 0.0, 0]
            for d in days:
                x_ = ex_.get(d)
                if x_:
                    acc = [acc[j] + x_[j] for j in range(4)]
                cum.append(list(acc))
            def good_(sd):
                k = di.get(sd)
                if k is None or k < 61:
                    return True
                hi_, lo_ = cum[k - 1], cum[k - 61]
                n_a, n_o = hi_[1] - lo_[1], hi_[3] - lo_[3]
                if n_a < 5 or n_o < 5:
                    return True
                return (hi_[0] - lo_[0]) / n_a > (hi_[2] - lo_[2]) / n_o
            gd_ = {}
            trs = [{**t, "ai_good": gd_.setdefault(t["sd"], good_(t["sd"]))} for t in trs]
        if sp.get("skip"):   # 2026-11-02: 下げの局面では買わない（合図の日に判定）
            k_, who_ = sp["skip"]
            # 2026-12-12 ユーザーの指示「全て検証して」（案イ）: "mom" は順張り（ミネルヴィニ・新高値V2・ワインスタイン）だけ買わない
            rr_ = ("B",) if who_ == "B" else ("B", "C") if who_ == "rev" else ("M", "V", "W") if who_ == "mom" else ("B", "C", "M", "V", "W")
            if who_ == "theme_rev":   # 2026-11-04: テーマの押し目・急落の底だけ買わない（順張りとテーマの外は買う）
                trs = [t for t in trs if not (t["sd"] in SKIPSET[k_] and t["rule"] in ("B", "C") and ((t["x"] != "out") if sp["outside"] else t["ai"]))]
            elif who_ == "theme":   # テーマ（87銘柄ならテーマの外以外、全業種ならAI関連の業種）だけ買わない
                trs = [t for t in trs if not (t["sd"] in SKIPSET[k_] and ((t["x"] != "out") if sp["outside"] else t["ai"]))]
                if sp.get("sellout"):   # 2026-11-03: 特殊な下げが終わった翌日の寄り付きで、テーマの外の保有を売ってテーマに戻す
                    so_ = {days[SPIX[d] + 1] for d in SPEND[k_] if SPIX[d] + 1 < len(days)}
                    trs = [{**t, "sell_on": so_} if ((t["x"] == "out") if sp["outside"] else not t["ai"]) else t for t in trs]
            elif k_ == "stock":
                trs = [t for t in trs if not (t["rule"] in rr_ and stock_dn(t["sym"], t["sd"]))]
            else:
                trs = [t for t in trs if not (t["rule"] in rr_ and t["sd"] in SKIPSET[k_])]
        if sp.get("trim"):   # 2026-12-12「検証して」（案エ）: 守りの合図が始まった翌朝に、保有を N 銘柄まで減らす（port の trim_）
            tr_ = (FLAGSELL.get(sp["trim"][0], set()), sp["trim"][1])
            trs = [{**t, "trim": tr_} for t in trs]
        if sp.get("flagsell"):   # 2026-12-12: 守りの合図が始まった翌朝に、持っている株を全部売る
            so_ = FLAGSELL.get(sp["flagsell"], set())
            trs = [{**t, "sell_on": set(t.get("sell_on", ())) | so_} for t in trs]
        if sp.get("ldrsell"):   # 2026-11-08: 主導株が崩れた翌日の寄り付きで、持っているテーマ株を売る（port の sell_on）
            so_ = LDRSELL[sp["ldrsell"]]
            trs = [{**t, "sell_on": set(t.get("sell_on", ())) | so_} if ((t["x"] != "out") if sp["outside"] else t["ai"]) else t for t in trs]
        if sp.get("half_in"):   # 2026-11-02: 下げの局面の合図は、保有が2銘柄未満のときだけ買う（port の maxheld）
            trs = [{**t, "maxheld": sp.get("half_n", 2)} if t["sd"] in SKIPSET[sp["half_in"]] else t for t in trs]
        if sp.get("half_sz"):   # 2026-12-07: 守りの合図の日は1銘柄の金額をこの倍率にする（port の szm）
            trs = [{**t, "szm": t.get("szm", 1.0) * sp["half_szm"]} if t["sd"] in SKIPSET[sp["half_sz"]] else t for t in trs]
        if sp.get("deeper"):   # 2026-11-04: 引き金の日は、テーマの押し目・急落の底を、直近20取引日の高値から th 以上下げた銘柄だけ買う（もっと下がってから）
            k_, th_ = sp["deeper"]
            trs = [t for t in trs if not (t["sd"] in SKIPSET[k_] and t["rule"] in ("B", "C") and ((t["x"] != "out") if sp["outside"] else t["ai"])
                                          and t.get("dh20", 0.0) > -th_)]
        if sp.get("hedge"):   # 2026-11-05 ユーザーの指示「機関投資家のように利益が出せる方法を検証して」: 買った株と同じ金額の SOXX を空売りして、市場の下げを打ち消す。
            # trig=None なら いつも、ほかは合図の日がその局面のときだけ。買った日の寄り付きで空売り、売った日の寄り付きで買い戻す（借りる費用 年0.5%、手数料 片道0.1%）。2倍ETFは2倍の金額
            trig_ = sp["hedge"]
            out_ = []
            for t in trs:
                if t.get("ghost") or t["rule"] == "S" or (trig_ != "always" and t["sd"] not in SKIPSET[trig_]) or t["in"] not in _so:
                    out_.append(t)
                    continue
                L_ = t.get("L", 1)
                o0_, pv_, n_ = _so[t["in"]], {}, 0
                for d in sorted(t["path"]):
                    px_ = _so.get(d) if d == t["out"] else _sc.get(d)
                    if px_ is None:
                        pv_[d] = t["path"][d]
                        continue
                    n_ += 1
                    pv_[d] = t["path"][d] - L_ * (px_ / o0_ - 1) - L_ * (0.005 * n_ / 252 + (2 * COST if d == t["out"] else COST))
                out_.append({**t, "path": pv_, "hedged": True})
            trs = out_
        if sp.get("tightstop"):   # 2026-11-05: 荒れた局面（引き金の日の合図）では損切りを近くする（tightstop=(引き金, 損切りの幅)）
            k_, st_ = sp["tightstop"]
            alt_ = stock_trades(st_, sp["rel8"], sp["xsell"], sp["close_stop"], sp["hotwait"], sp["c10"], sp["kx"], sp["tstop"], sp["pstop"], sp["m30"],
                                sp["lim2"], sp["hadd"], sp["gem"], sp["stg"], sp["rr"], sp["bmid"], sp["c20"], delay=sp.get("delay"))
            am_ = {(t["sym"], t["in"], t["rule"]): t for t in alt_}
            trs = [({**am_[(t["sym"], t["in"], t["rule"])], **{k: t[k] for k in ("x", "ai", "rs", "s50", "first") if k in t}}
                    if t["sd"] in SKIPSET[k_] and (t["sym"], t["in"], t["rule"]) in am_ and t["rule"] in ("B", "C", "M", "V", "W") else t) for t in trs]
        if sp.get("ddstop"):   # 2026-11-05: 資金全体の下げで止める（port で判定）
            trs = [{**t, "ddstop": sp["ddstop"]} for t in trs]
        if sp.get("cb"):   # 2026-11-05: 損切りが続いたら止める（port で判定）
            trs = [{**t, "cb": sp["cb"]} for t in trs]
        if sp.get("voltarget"):   # 2026-11-05: ボラティリティ・ターゲティング。合図の日の SOX の20日の値動きの大きさ（年率）が目標を超えるほど、買う金額を減らす（目標÷実際、最小0.25）。残りは現金
            tgt_ = sp["voltarget"]
            trs = [{**t, "szm": max(0.25, min(1.0, tgt_ / SOXVOL[t["sd"]])) if SOXVOL.get(t["sd"]) else 1.0} for t in trs]
        for k_ in sp.get("newsig", ()):   # 2026-11-12: 上昇相場に入った日（J）・一人勝ち（Z1・Z2）。末尾 "_lo" は空き枠だけ（RSの順で最後）
            trs = trs + sig_trades(k_.replace("_lo", ""), prio_hi=not k_.endswith("_lo"))
        if sp.get("reb"):   # 2026-11-11: SOXが大きく下げた後に急に戻ったら、戻りの強いテーマ株を一番先に買う
            trs = trs + rebound_trades(*sp["reb"])
        if sp.get("book"):   # 2026-11-13: 状況の組み合わせで作った決まり（2015〜2021年の成績だけで作ったもの）。skip=見送る、prio=先に買う、add=新しい買い（J・Z）を足す状況
            bk_ = _BOOK.setdefault(sp["book"][0], json.load(open(sp["book"][0])))
            use_ = sp["book"][1]
            def _hit(t, lst):
                f_ = trade_feats(t["sym"], t["sd"])
                if not f_:
                    return False
                return any((r_ == "*" or r_ == t["rule"]) and all(f_.get(k_) == v_ for k_, v_ in zip(ks_, vs_)) for r_, ks_, vs_ in lst)
            if "add" in use_:
                trs = trs + [t for k_ in ("J", "Z1", "Z2") for t in sig_trades(k_, prio_hi=False) if _hit(t, bk_["add"])]
            if "skip" in use_:
                trs = [t for t in trs if t["rule"] in ("S", "R", "Y") or not _hit(t, bk_["skip"])]
            if "prio" in use_:
                trs = [{**t, "rs": t["rs"] + 1000} if t["rule"] not in ("S", "R") and _hit(t, bk_["prio"]) else t for t in trs]
            # 2026-11-26: boost=良い状況の合図は2倍ETFで買う（S&P500の局面にかかわらず。2倍ETFのある銘柄）、admit=強さの条件で止める87銘柄の合図でも良い状況なら買う
            if "boost" in use_:
                trs = [{**t, "force2x": True} if t["rule"] in ("B", "C", "M", "V") and _hit(t, bk_.get("boost", [])) else t for t in trs]
            if "admit" in use_:
                trs = [{**t, "admit": True} if t["rule"] in ("B", "C", "M", "V") and t.get("x") != "out" and _hit(t, bk_.get("admit", [])) else t for t in trs]
            if "skip2" in use_:   # 強さの条件の上で見送る状況（tools/combo_boost.py の skip）
                trs = [t for t in trs if t["rule"] not in ("B", "C", "M", "V") or not _hit(t, bk_.get("skip2", []))]
        if sp.get("newsbad"):   # 2026-11-19 ユーザーの指示「悪材料ありの場合でもエントリーしたら利益出るのか」→「検証して」（tools/news_history.py の見出し。2023年〜・87銘柄だけ）
            md_ = sp["newsbad"]
            def _nf(t):
                return news_flag(t["sym"], t["sd"]) if t["rule"] in ("B", "C", "M", "V") and t.get("x") != "out" else (False, False)
            if md_ == "ind":   # 個別の悪材料（その銘柄の悪材料の見出しが合図の日までの7日にある）なら見送る
                trs = [t for t in trs if not _nf(t)[0]]
            elif md_ == "sector":   # 業界全体の悪材料（87銘柄のうち悪材料の見出しがある銘柄の数が多い週）なら見送る
                trs = [t for t in trs if not _nf(t)[1]]
            elif md_ == "ind_only":   # 個別の悪材料だけのとき見送る（業界全体の悪材料の週は買う）
                trs = [t for t in trs if not (_nf(t)[0] and not _nf(t)[1])]
            elif md_ == "sector_first":   # 業界全体の悪材料の週の合図を先に買う
                trs = [{**t, "rs": t["rs"] + 1000} if _nf(t)[1] else t for t in trs]
        if sp.get("regprio"):   # 2026-11-13: そのSOXの局面の日は、そのルールの合図を一番先に買う（組み合わせ検証で両方の期間に良かった形。後知恵あり）
            r_, g_ = sp["regprio"]
            trs = [{**t, "rs": t["rs"] + 1000, "ai": True} if t["rule"] == r_ and sox_reg(t["sd"]) == g_ else t for t in trs]
        if sp.get("regadd"):   # 2026-11-13: そのSOXの局面の日だけ、新しい買い（J・Z1・Z2）を足す（空き枠で、RSの順）
            k_, g_ = sp["regadd"]
            trs = trs + [t for t in sig_trades(k_, prio_hi=False) if sox_reg(t["sd"]) == g_]
        if sp.get("adapt"):   # 2026-11-12: 状況に応じてルールを選ぶ（合図の日より前に売り終わった売買の成績で、使うルール・順番を決める）
            md_, n_, kp_ = sp["adapt"]
            trs = adapt_filter(trs, md_, n_, kp_)
        if sp.get("idx"):   # 2026-11-06: 底の合図（またはコナーズの指数の押し目）で SOXX を1枠買う
            sg_, ex_, mh_, top_ = sp["idx"]
            trs = trs + index_trades(sg_, ex_, mh_, top_)
        if sp.get("earnskip"):   # 2026-11-06: 決算の n 営業日前からは買わない（買う日から n 取引日以内に決算がある合図）
            trs = [t for t in trs if t["rule"] == "S" or not earn_soon(t["sym"], t["in"], sp["earnskip"])]
        if sp.get("domskip"):   # 2026-11-06（コナーズの本の回答）: 毎月3〜8日は買わない
            lo_, hi_ = sp["domskip"]
            trs = [t for t in trs if t["rule"] == "S" or not (lo_ <= int(t["in"][8:10]) <= hi_)]
        if sp.get("pyr"):   # 2026-11-06（オニール・ミネルヴィニ）: 上がったら買い増す。買ってから n 取引日のうちに終値が買値の +x になった日の引けで、
            x_, n_, f_, rr_ = sp["pyr"]   # 金額 f 倍の買い増しを別の枠で入れ、元の売買と同じ日に売る
            add_ = []
            for t in trs:
                if t.get("ghost") or t["rule"] not in rr_:
                    continue
                ds_ = sorted(d for d in t["path"] if d <= t["out"])
                j_ = next((i for i, d in enumerate(ds_[:n_ + 1]) if i > 0 and t["path"][d] >= (1 - COST) * (1 + x_)), None)
                if j_ is None or ds_[j_] == t["out"]:
                    continue
                b_ = t["path"][ds_[j_]]
                pv_ = {d: (1 - COST) * t["path"][d] / b_ for d in ds_[j_:]}
                add_.append({**t, "sym": t["sym"] + "+", "in": ds_[j_], "path": pv_, "ret": pv_[t["out"]] - 1, "szm": f_,
                             "stopped": t.get("stopped"), "ai": t["ai"], "rs": t["rs"] + 0.5})
            trs = trs + add_
        if sp.get("ladder"):   # 2026-11-07: 市場の段階で買う金額を変える（打診買い→買い増し）。boost=True なら上昇の局面（upx）の合図は2倍ETF
            kind_, base_, boost_, topup_ = sp["ladder"]
            out_ = []
            for t in trs:
                if t.get("ghost") or t["rule"] in ("S", "R"):
                    out_.append(t)
                    continue
                m_ = ladder_m(t["sd"], kind_, base_)
                t2 = {**t, "szm": t.get("szm", 1.0) * m_}
                if boost_ and LAD.get(t["sd"], (0, False))[1]:
                    t2["force2x"] = True
                out_.append(t2)
                if topup_ and m_ < 1.0:   # 打診買いの後、市場の段階が全額になった最初の日の引けで、含み益なら残りを買い足す（元の売買と同じ日に売る）
                    ds_ = sorted(d for d in t["path"] if d <= t["out"])
                    j_ = next((i for i, d in enumerate(ds_) if i > 0 and d != t["out"] and ladder_m(d, kind_, base_) >= 1.0 and t["path"][d] > 1.0), None)
                    if j_ is not None:
                        b_ = t["path"][ds_[j_]]
                        pv_ = {d: (1 - COST) * t["path"][d] / b_ for d in ds_[j_:]}
                        out_.append({**t, "sym": t["sym"] + "+", "in": ds_[j_], "path": pv_, "ret": pv_[t["out"]] - 1, "szm": 1.0 - m_, "rs": t["rs"] + 0.5})
            trs = out_
        if sp.get("margin"):   # 2026-11-12: 信用取引（port で計算）
            trs = [{**t, "margin": sp["margin"], "szm": t.get("szm", 1.0) * sp["margin"][0]} for t in trs]   # 1銘柄＝資金×倍率÷銘柄数
        if sp.get("goodm"):   # 2026-11-12: 良い合図＝急落の底のうち、50日線の傾きが2015〜2021年の急落の底の小さい方から20%以内
            c_s50 = sorted(t["s50"] for t in trs if t["rule"] == "C" and t["sd"] < "2022-01-01")
            th_ = c_s50[len(c_s50) // 5] if c_s50 else -9
            trs = [{**t, "goodm": sp["goodm"], "good": t["rule"] == "C" and t["s50"] <= th_} for t in trs]
        if sp.get("idle"):   # 2026-11-06: 待っている現金を指数ETFに置く（port で計算）
            trs = [{**t, "idle": sp["idle"]} for t in trs]
        if sp.get("lossize"):   # 2026-11-06（ミネルヴィニ・オニールの本の回答）: 損が続いたら買う金額を減らす（port で判定）
            trs = [{**t, "lossize": sp["lossize"]} for t in trs]
        if sp.get("short"):   # 2026-11-04: 引き金の間は SOXX を空売り
            k_, n_, l_ = sp["short"]
            trs = trs + short_trades(k_, n_, l_)
        if sp.get("rskip"):   # 2026-11-05: 銘柄の局面に沿う。rskip=(局面, "rev"|"all"|"match")
            k_, who_ = sp["rskip"]
            if k_.startswith(("weakcap", "weakhalf", "fallen")):
                # 2026-11-22 ユーザーの指示「検証して」（強さの条件が2015〜2021年に効かない対策）。弱い87銘柄＝87銘柄（テーマの外でない）の候補のうち、
                # 合図の日に「150日線が20取引日前より上でRS≧90」を満たさないもの。
                #   weakcapN: 弱い87銘柄は同時にN銘柄まで（止めずに持つ数を減らす）／weakhalf: 弱い87銘柄は半分の金額で買う／
                #   fallenA_B: 「崩れたリーダー」＝直前63取引日にRS≧Aだった日があり、合図の日にRS<B の87銘柄だけ買わない
                def _pos3(sym, d):
                    s_ = data.get(sym)
                    return s_, (_spos.setdefault(sym, {x: i for i, x in enumerate(s_["date"])}).get(d) if s_ else None)
                def _weak(t):
                    if t["rule"] not in ("B", "C", "M", "V", "W") or t.get("x") == "out":
                        return False
                    s_, k = _pos3(t["sym"], t["sd"])
                    if k is None or k < 170:
                        return True
                    c_ = s_["c"]
                    return not (sum(c_[k - 149:k + 1]) > sum(c_[k - 169:k - 19]) and (s_["rs"][k] or 0) >= 90)
                if k_.startswith("weakcap"):
                    n_cap = int(k_[7:])
                    trs = [{**t, "weak": True, "weakcap": n_cap} if _weak(t) else t for t in trs]
                elif k_ == "weakhalf":
                    trs = [{**t, "szm": t.get("szm", 1.0) * 0.5} if _weak(t) else t for t in trs]
                else:
                    a_, b_ = (int(x) for x in k_[6:].split("_"))
                    def _fallen(t):
                        if t["rule"] not in ("B", "C", "M", "V", "W") or t.get("x") == "out":
                            return False
                        s_, k = _pos3(t["sym"], t["sd"])
                        if k is None or k < 70:
                            return False
                        rs_ = s_["rs"]
                        return (rs_[k] or 0) < b_ and max((x or 0) for x in rs_[k - 63:k]) >= a_
                    trs = [t for t in trs if not _fallen(t)]
            elif k_.startswith("no87@"):   # 2026-11-22 ユーザーの指示「全て検証して」: 守りの間（日の集合）は87銘柄の候補を買わず、テーマの外の強い銘柄だけ買う
                regset_ = SKIPSET[k_.partition("@")[2]]
                trs = [t for t in trs if t["rule"] not in ("B", "C", "M", "V", "W") or t.get("x") == "out" or t["sd"] not in regset_]
            elif k_.startswith("strong"):   # 2026-11-22: 87銘柄（テーマの外でない候補）は、合図の日に150日線（30週線）が20取引日前より上で、RS≧N の銘柄だけ買う
                # （1996年〜の長い下げの検証 tools/long_bear_test.py の⑪。崩れたテーマの銘柄の押し目を固定の一覧で買い続けないため）
                # "strong90@sox200" のように @ の後に日の集合を書くと、その日（下落相場の日）だけ当てる（2026-11-22 ユーザーの指示「検証して」）
                k_, _, reg_ = k_.partition("@")
                n_rs = int(k_[6:])
                if reg_ == "both200" and "both200" not in SKIPSET:
                    from backtest_lib import load_prices as _lp3
                    _g3 = _lp3(cache, "^GSPC")
                    _gc3 = _g3["c"]
                    _gb = {_g3["date"][i] for i in range(199, len(_gc3)) if _gc3[i] < sum(_gc3[i - 199:i + 1]) / 200}
                    SKIPSET["both200"] = {d for d in SKIPSET["sox200"] if d in _gb}
                    print(f"SOXとS&P500が両方200日線の下の日: 2015年〜の{sum(1 for d in SKIPSET['both200'] if d >= '2015-01-01') / max(1, sum(1 for d in days if d >= '2015-01-01')):.0%}", file=sys.stderr)
                regset_ = SKIPSET[reg_] if reg_ else None
                def _strong(sym, d):
                    s_ = data.get(sym)
                    k = _spos.setdefault(sym, {x: i for i, x in enumerate(s_["date"])}).get(d) if s_ else None
                    if k is None or k < 170:
                        return False
                    c_ = s_["c"]
                    return sum(c_[k - 149:k + 1]) > sum(c_[k - 169:k - 19]) and (s_["rs"][k] or 0) >= n_rs
                trs = [t for t in trs if t["rule"] not in ("B", "C", "M", "V", "W") or t.get("x") == "out" or t.get("admit")
                       or (regset_ is not None and t["sd"] not in regset_) or _strong(t["sym"], t["sd"])]
            elif k_ in ("uponly", "upish"):   # 2026-11-12 ユーザーの指示「上昇相場の銘柄を購入した方が年率は上がらないのか？」→「テストして」
                # uponly: 合図の日に上昇相場（stock_regime の up）の銘柄だけ買う。upish: 上昇相場か「上げ」（終値が50日線より上で、50日線が10取引日前より上か20日線が5取引日前より上）だけ
                def _upish(sym, d):
                    if stock_regime(sym, d) == "up":
                        return True
                    s_ = data.get(sym)
                    k = _spos.setdefault(sym, {x: i for i, x in enumerate(s_["date"])}).get(d) if s_ else None
                    if k is None or k < 70:
                        return False
                    c_ = s_["c"]
                    m50, m50p = sum(c_[k - 49:k + 1]) / 50, sum(c_[k - 59:k - 9]) / 50
                    return c_[k] > m50 and (m50 > m50p or sum(c_[k - 19:k + 1]) > sum(c_[k - 24:k - 4]))
                f_ = (lambda sym, d: stock_regime(sym, d) == "up") if k_ == "uponly" else _upish
                trs = [t for t in trs if t["rule"] not in ("B", "C", "M", "V", "W") or f_(t["sym"], t["sd"])]
            elif who_ == "match":   # 上昇相場は全部のルール、レンジは押し目・急落の底だけ、下落相場は買わない
                trs = [t for t in trs if t["rule"] in ("S", "R") or (lambda g_: g_ == "up" or (g_ == "range" and t["rule"] in ("B", "C")))(stock_regime(t["sym"], t["sd"]))]
            else:
                rr_ = ("B", "C") if who_ == "rev" else ("B", "C", "M", "V", "W")
                trs = [t for t in trs if not (t["rule"] in rr_ and stock_regime(t["sym"], t["sd"]) == k_)]
        if sp.get("rshort"):   # 2026-11-05: 下落相場の銘柄を空売り（87銘柄はテーマの7グループの銘柄、全業種はAI関連の業種のS&P500構成銘柄）
            kind_ = sp["rshort"]
            if (kind_, sp["outside"]) not in _rsh:
                uni_ = (lambda sym, d: sym in _TG) if (sp["outside"] and _TG) else (lambda sym, d: ind.get(sym) in AI and sym in _mem2 and _im2(_mem2[sym], d))
                _rsh[(kind_, sp["outside"])] = regime_shorts(kind_, uni_)
            trs = trs + _rsh[(kind_, sp["outside"])]
        if sp.get("gtop"):   # 2026-11-04: 直近 n 取引日で強い方から frac のグループの候補だけ買う（87銘柄のテーマの外は、もともと強い業種なのでそのまま）
            n_, f_ = sp["gtop"]
            trs = [t for t in trs if (sp["outside"] and t["x"] == "out") or t["rule"] == "S" or grank(t["sym"], t["sd"], n_) < f_]
        if sp.get("gskip"):   # 2026-11-03: 弱いグループの合図は買わない（合図の日に判定）
            k_, who_ = sp["gskip"]
            rr_ = ("B", "C") if who_ == "rev" else ("B", "C", "M", "V", "W")
            trs = [t for t in trs if not (t["rule"] in rr_ and gweak(k_, t["sym"], t["sd"]))]
        trs = [{**t, "prio": PR[sp["prio"]](t)} for t in trs]
        if sp["resv"]:   # 予約（B）の約定は、同じ日の成行（A、寄り付き）の後（毎朝の theme_scan.py の買う順番と同じ）
            trs = [{**t, "prio": (1 if t["x"] == "resv" else 0,) + (t["prio"] if isinstance(t["prio"], tuple) else (t["prio"],))} for t in trs]
        if sp["outside"]:   # テーマの外の候補は、同じ日の監視銘柄の候補の後（毎朝の theme_scan.py と同じ）
            if sp.get("outfirst_warn"):   # 2026-10-31: 早めの警告・S2の日だけ、テーマの外の候補を先に
                trs = [{**t, "prio": (0 if (t["x"] == "out") == (t["sd"] in WARN) else 1,) + (t["prio"] if isinstance(t["prio"], tuple) else (t["prio"],))} for t in trs]
            else:
                trs = [{**t, "prio": (1 if t["x"] == "out" else 0,) + (t["prio"] if isinstance(t["prio"], tuple) else (t["prio"],))} for t in trs]
        # 2026-12-12 ユーザーの指示「全て検証してみて」（案A・案B）
        if sp.get("no2x"):   # そのルール（急落の底）は2倍ETFを使わず、元の株で買う
            trs = [{**t, "no2x": True} if t["rule"] in sp["no2x"] else t for t in trs]
        if sp.get("rcap"):   # そのルール（急落の底）は同時にこの数まで（port で判定）
            trs = [{**t, "rcap": sp["rcap"]} for t in trs]
        if sp.get("daycap"):   # 1日に新しく買うのはこの数まで（port で判定。残りの候補は見送る）
            trs = [{**t, "daycap": sp["daycap"]} for t in trs]
        trs = lev(trs, sp["etf"])
        if sp.get("buydown"):   # 2026-11-03 ユーザーの指示: 買い下がり。合図で枠の半分を買い、終値が買値から x 以上下げた日の引けで残りの半分を買う（押し目・急落の底）
            x_, rr_ = sp["buydown"]
            out_ = []
            for t in trs:
                if t.get("ghost") or t["rule"] not in rr_:
                    out_.append(t)
                    continue
                ds_ = sorted(t["path"])
                v_ = t["path"]
                j_ = next((d for d in ds_ if v_[d] <= (1 - COST) * (1 - x_)), None)
                pv_ = {}
                for d in ds_:
                    pv_[d] = 0.5 * v_[d] + 0.5 * ((v_[d] / v_[j_]) * (1 - COST) if j_ is not None and d >= j_ else 1.0)
                out_.append({**t, "path": pv_, "bd": j_})
            trs = out_
        if os.environ.get("OPT_RETCAP"):   # 2026-12-07 ユーザーの指示「検証して」: 巡り合わせを除く確かめ。1回の売買の利益を +X までにする（全部の形に同じく当てる）
            cap_ = float(os.environ["OPT_RETCAP"])
            trs = [{**t, "path": {d: min(v, 1 + cap_) for d, v in t["path"].items()}} if t.get("path") else t for t in trs]
        return trs, sp

    if os.environ.get("OPT_DDSPLIT"):   # 2026-11-02 ユーザーの質問「過去の最大の損失と比べて、今回は損切りした分と含み損の割合はどう違うか」
        import statistics as _st
        nm_ = os.environ.get("OPT_REF", forms[-1][0])
        trs, sp = make(dict(forms)[nm_])
        i15 = min(k for k, d in enumerate(days) if d >= "2015-01-01")
        res = []
        for q in range(30):
            lg = []
            port(trs, 5000 + q, days[0], days[-1], sp["slots"], sp["cap"], sp["swap"], sp["abn"], log=lg)
            eqd = {x[1]: x[2] for x in lg if x[0] == "eq"}
            rqd = {x[1]: x[2] for x in lg if x[0] == "req"}
            stops = sorted(x[1] for x in lg if x[0] not in ("eq", "req") and x[2] == "stop" and x[1])
            ds = [d for d in days[i15:] if d in eqd]
            def split(pk, tr):
                e0, e1, r1 = eqd[pk], eqd[tr], rqd[tr]
                return {"peak": pk, "trough": tr, "total": e1 / e0 - 1, "real": (r1 - e0) / e0, "unreal": (e1 - r1) / e0,
                        "stops": sum(1 for x in stops if pk < x <= tr)}
            # 2015年〜の最大の下げ（含み損込み）
            pk, best, cur_pk = ds[0], (0, None, None), ds[0]
            for d in ds:
                if eqd[d] >= eqd[cur_pk]:
                    cur_pk = d
                dd_ = eqd[d] / eqd[cur_pk] - 1
                if dd_ < best[0]:
                    best = (dd_, cur_pk, d)
            mx = split(best[1], best[2])
            # 今回: 2026-09-01 以降の最高値から、その後の一番低い日と、最後の日
            rec = [d for d in ds if d >= "2026-09-01"]
            pk2 = max(rec, key=lambda d: eqd[d])
            tr2 = min((d for d in rec if d >= pk2), key=lambda d: eqd[d])
            res.append((mx, split(pk2, tr2), split(pk2, ds[-1])))
        f = lambda v: f"{_st.median(v) * 100:+.1f}%"
        for lab, k in (("2015年〜の最大の下げ（一番低い日）", 0), ("今回（2026-09以降の高値から一番低い日）", 1), (f"今回（{days[-1]} の引け）", 2)):
            xs = [r[k] for r in res]
            print(f"{lab}: 合計 {f([x['total'] for x in xs])}（確定した分 {f([x['real'] for x in xs])}、含み損の分 {f([x['unreal'] for x in xs])}）、"
                  f"その間の損切り {_st.median([x['stops'] for x in xs]):.0f}回。乱数1通り目: {xs[0]['peak']}→{xs[0]['trough']} "
                  f"合計 {xs[0]['total'] * 100:+.1f}%（確定 {xs[0]['real'] * 100:+.1f}%・含み損 {xs[0]['unreal'] * 100:+.1f}%、損切り {xs[0]['stops']}回）", file=sys.stderr)
        return
    if os.environ.get("OPT_FEATDUMP"):   # 2026-11-13: OPT_REF の形の合図（約定しなかった指値を除く）と新しい買い（J・Z1・Z2）に状況を付けて書き出して終わる
        trs, sp = make(dict(forms)[os.environ.get("OPT_REF", forms[-1][0])])
        extra_ = [(k_, t) for k_ in ("J", "Z1", "Z2") for t in sig_trades(k_, prio_hi=False)]
        rows_ = []
        for nm_, t in [("今", t) for t in trs if not t.get("ghost") and t["rule"] not in ("S", "R")] + extra_:
            f_ = trade_feats(t["sym"], t["sd"])
            if f_:
                rows_.append({"src": nm_, "rule": t["rule"] if nm_ == "今" else nm_, "x": t.get("x") or "", "sym": t["sym"], "sd": t["sd"], "out": t["out"],
                              "ret": round(t["ret"], 5), "stopped": bool(t.get("stopped")), **f_})
        json.dump(rows_, open(os.environ["OPT_FEATDUMP"], "w"), ensure_ascii=False)
        print(f"合図と状況を書き出し {len(rows_)}件", file=sys.stderr)
        return
    if os.environ.get("OPT_ROLL"):   # 2026-11-05 ユーザーの指示「エントリーする日付を変えたり、乱数で検証しないと意味ないから検証して。たまたま損切りしなかっただけでは？」
        # 始める日をずらし（2015年〜、OPT_ROLL_STEP 取引日ごと）、それぞれ空の枠から OPT_ROLL_WIN 取引日運用した成績を形ごとに書き出す。
        # 今回の分は 2026-09-15〜10-30 の毎日から最終日まで。乱数: 同じ日の候補の買う順番を乱数にし（OPT_ROLL_ORDER=1）、候補の一部を乱数で見送る（OPT_ROLL_SKIP、既定25%）
        import json as _js
        win_, step_, nse_ = int(os.environ.get("OPT_ROLL_WIN", "60")), int(os.environ.get("OPT_ROLL_STEP", "5")), int(os.environ.get("OPT_ROLL_SEEDS", "10"))
        _RF.update(skip=float(os.environ.get("OPT_ROLL_SKIP", "0.25")), order=os.environ.get("OPT_ROLL_ORDER", "1") == "1", cblog=True, open_ok=True)
        k15 = next(k for k, d in enumerate(days) if d >= "2015-01-02")
        _rr = os.environ.get("OPT_ROLL_REC", "2026-09-15:2026-10-30").split(":")   # 2026-12-12: 今回の分の始める日の範囲を変えられるようにした（11月から始めた場合）
        rec_ = {k for k, d in enumerate(days) if _rr[0] <= d <= _rr[1] and k < len(days) - 1}   # 最後の日に始める分は数える日がない
        ks_ = sorted(set(range(k15, len(days) - 11, step_)) | rec_)
        out_ = {"days": days, "win": win_, "skip": _RF["skip"], "order": _RF["order"], "forms": {}}
        # 2026-12-13（次A、全部の形のふるい）: 途中で止まっても続きから回せるように、OPT_ROLL_EVERY 形ごとに書き出し、
        # OPT_ROLL_RESUME=1 なら書き出し済みの形は飛ばす（同じ始める日・乱数のときだけ）
        if os.environ.get("OPT_ROLL_RESUME") == "1" and os.path.exists(os.environ["OPT_ROLL"]):
            prev_ = _js.load(open(os.environ["OPT_ROLL"]))
            if prev_.get("win") == win_ and prev_.get("days") == days and prev_.get("skip") == _RF["skip"]:
                out_["forms"].update(prev_["forms"])
                print("続きから", len(prev_["forms"]), file=sys.stderr)
        every_ = int(os.environ.get("OPT_ROLL_EVERY", "0"))
        for nm_, spec_ in forms:
            if nm_ in out_["forms"]:
                continue
            try:
                trs, sp = make(spec_)
            except Exception as e_:   # 2026-12-13（次A）: 動かすのに別のファイルや指定がいる形は飛ばして記録する
                print("形を飛ばした", nm_, repr(e_), file=sys.stderr)
                continue
            rows_ = {}
            for k in ks_:
                hk = len(days) - 1 if k in rec_ else min(k + win_, len(days) - 1)
                r_ = []
                for q in range(nse_):
                    lg = []
                    port(trs, 9000 + q, days[k], days[hk], sp["slots"], sp["cap"], sp["swap"], sp["abn"], log=lg)
                    eqs = [x[2] for x in lg if x[0] == "eq"]
                    pk_, md_ = 1.0, 0.0
                    for e_ in eqs:
                        pk_ = max(pk_, e_); md_ = max(md_, 1 - e_ / pk_)
                    nl_ = sum(1 for x in lg if x[0] not in ("eq", "cb") and x[1] is not None and x[1] <= days[hk] and x[2] == "stop")
                    r_.append([round(eqs[-1] - 1, 5) if eqs else 0.0, round(md_, 5), int(any(x[0] == "cb" for x in lg)), nl_])
                rows_[days[k]] = r_
            out_["forms"][nm_] = rows_
            print("始める日をずらす", nm_, len(rows_), file=sys.stderr)
            if every_ and len(out_["forms"]) % every_ == 0:
                _js.dump(out_, open(os.environ["OPT_ROLL"], "w"), ensure_ascii=False)
        _js.dump(out_, open(os.environ["OPT_ROLL"], "w"), ensure_ascii=False)
        return
    if os.environ.get("OPT_TRADELIST"):   # 2026-11-03 ユーザーの質問「運用を始めてから買いの判定をした銘柄で、含み損・損切りは何銘柄か」: その日以降に買う合図の売買を書き出す（株そのもの）
        nm_ = os.environ.get("OPT_REF", forms[-1][0])
        trs, sp = make({**dict(forms)[nm_], "etf": "none"})
        lo_ = os.environ.get("OPT_TRADELIST_FROM", "2026-09-28")
        rows_ = []
        for t in trs:
            if t.get("ghost") or t["in"] < lo_:
                continue
            ds_ = sorted(d for d in t["path"] if d <= t["out"])
            v_ = [t["path"][d] / (1 - COST) for d in ds_]
            rows_.append({"sym": t["sym"], "rule": t["rule"], "in": t["in"], "out": t["out"], "ret": t["path"][t["out"]] - 1, "stopped": bool(t.get("stopped")),
                          "min": min(v_) - 1, "x": t.get("x"), "open": t["out"] == days[-1]})
        json.dump(rows_, open(os.environ["OPT_TRADELIST"], "w"), ensure_ascii=False)
        print("書き出し", len(rows_), file=sys.stderr)
        return

    if os.environ.get("OPT_DAYSTATS"):   # 2026-11-03 ユーザーの質問「エントリーしたら想定ではいつ上がるのか」: 合図の後の日数（株そのもの、2倍ETFは使わない）
        import statistics as _st
        nm_ = os.environ.get("OPT_REF", forms[-1][0])
        trs, sp = make({**dict(forms)[nm_], "etf": "none"})
        trs = [t for t in trs if not t.get("ghost") and t["in"] >= "2015-01-01" and t["out"] in di]
        def row(lab, xs):
            if len(xs) < 20:
                return f"| {lab} | {len(xs)} |" + " — |" * 10
            at_ = {5: [], 10: [], 20: []}
            ld_, lo_, hd_, p5_, sd_ = [], [], [], [], []
            for t in xs:
                ds_ = [d for d in sorted(t["path"]) if d <= t["out"]]
                v_ = [t["path"][d] / (1 - COST) for d in ds_]   # 買値（寄り付き）からの比
                for n_ in at_:
                    at_[n_].append(v_[min(n_, len(v_) - 1)] > 1)   # 売った後は売った値段のまま
                m_ = min(range(len(v_)), key=lambda i: v_[i])
                ld_.append(m_)
                lo_.append(v_[m_] - 1)
                hd_.append(len(v_) - 1)
                p5_.append(next((i for i, x in enumerate(v_) if x >= 1.05), None))
                if t.get("stopped"):
                    sd_.append(len(v_) - 1)
            rets = [t["path"][t["out"]] - 1 for t in xs]
            ok5 = [k for k in p5_ if k is not None]
            f_ = lambda b: f"{sum(b) / len(b):.0%}"
            return (f"| {lab} | {len(xs)} | {f_(at_[5])} | {f_(at_[10])} | {f_(at_[20])} | {len(ok5) / len(xs):.0%}（{_st.median(ok5) if ok5 else '—'}日） | "
                    f"{_st.median(ld_):.0f}日 | {_st.median(lo_):+.1%} | {len(sd_) / len(xs):.0%}（{_st.median(sd_) if sd_ else '—'}日） | {sum(rets) / len(rets):+.1%} | {_st.median(hd_):.0f}日 |")
        print(f"## 合図の後の日数（{nm_}、合図が出た全部の売買、2015年〜。日数は取引日、0日＝買った日の引け）\n")
        print("| 合図 | 件数 | 5取引日後に買値より上 | 10取引日後 | 20取引日後 | +5%に届いた（日数の中央値） | 一番安くなるまで（中央値） | 一番安いときの下げ（中央値） | 損切り（日数の中央値） | 1回平均 | 保有（中央値） |")
        print("|---|---|---|---|---|---|---|---|---|---|---|")
        print("（5・10・20取引日後は、それより前に売った売買は売った値段で数える。買値は寄り付き、手数料を除く）")
        RN = {"B": "押し目（ボリンジャーIII）", "C": "急落の底（コナーズ）", "V": "新高値V2", "M": "ミネルヴィニ"}
        print("\n## 一番安くなった日のばらつき（買った日＝0日。持っている間の終値で）\n")
        print("| 合図 | 件数 | 0日 | 1日 | 2〜3日 | 4〜5日 | 6〜7日 | 8〜10日 | 11日〜 | 25%・50%・75%の日 |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        for r_ in ("C", "B"):
            for lab_, xs in ((f"{RN[r_]} 全部", [t for t in trs if t["rule"] == r_]), (f"{RN[r_]} テーマが横ばい", [t for t in trs if t["rule"] == r_ and THEME_REG.get(t["sd"]) == "横ばい"])):
                ld = []
                for t in xs:
                    ds_ = [d for d in sorted(t["path"]) if d <= t["out"]]
                    v_ = [t["path"][d] for d in ds_]
                    ld.append(min(range(len(v_)), key=lambda i: v_[i]))
                ld.sort()
                bins = [(0, 0), (1, 1), (2, 3), (4, 5), (6, 7), (8, 10), (11, 10 ** 9)]
                q_ = lambda f: ld[int(f * (len(ld) - 1))]
                print(f"| {lab_} | {len(ld)} | " + " | ".join(f"{sum(1 for x in ld if a_ <= x <= b_) / len(ld):.0%}" for a_, b_ in bins) + f" | {q_(0.25)}・{q_(0.5)}・{q_(0.75)}日 |")
        print()
        for r_ in ("C", "B", "V", "M"):
            xs = [t for t in trs if t["rule"] == r_]
            print(row(f"**{RN[r_]}** 全部", xs))
            for g_ in ("上昇", "横ばい", "下落"):
                print(row(f"{RN[r_]} テーマが{g_}", [t for t in xs if THEME_REG.get(t["sd"]) == g_]))
            print(row(f"{RN[r_]} 早めの警告・S2の日", [t for t in xs if t["sd"] in WARN]))
            print(row(f"{RN[r_]} 特殊な下げの日", [t for t in xs if t["sd"] in SKIPSET["sp15"]]))
        return

    if os.environ.get("OPT_TRADESTATS"):   # 2026-11-01 ユーザーの質問「今買っても損切りが続くのでは」: 警告・S2の日に買った売買の損切りの割合
        nm_ = os.environ.get("OPT_REF", forms[-1][0])
        trs, sp = make(dict(forms)[nm_])
        i15 = "2015-01-01"
        def stats(sel):
            xs = [t for t in trs if not t.get("ghost") and t["in"] >= i15 and sel(t)]
            if not xs:
                return "なし"
            rets = [t["path"][t["out"]] - 1 for t in xs]
            st_ = sum(1 for t in xs if t.get("stopped")) / len(xs)
            return f"{len(xs)}件、損切り {st_:.0%}、勝率 {sum(r > 0 for r in rets) / len(rets):.0%}、1回平均 {sum(rets) / len(rets):+.1%}"
        print(f"== {nm_}（合図が出た全部の売買。2015年〜）", file=sys.stderr)
        print(f"テーマの局面（{days[-1]}）: {THEME_REG.get(days[-1])}。2015年〜の日の割合: "
              + "、".join(f"{g} {sum(1 for d in days if d >= i15 and THEME_REG.get(d) == g) / max(1, sum(1 for d in days if d >= i15)):.0%}" for g in ("上昇", "横ばい", "下落")), file=sys.stderr)
        for g in ("上昇", "横ばい", "下落"):
            print(f"テーマが{g}の日に合図: {stats(lambda t: THEME_REG.get(t['sd']) == g)}", file=sys.stderr)
            for rl in ("B", "C", "V"):
                print(f"    ルール{rl}: {stats(lambda t: t['rule'] == rl and THEME_REG.get(t['sd']) == g)}", file=sys.stderr)
        def deeper(sel):   # 買った後10取引日のうちに、買値から−5%以上さらに下げた割合
            xs = [t for t in trs if not t.get("ghost") and t["in"] >= i15 and sel(t)]
            if not xs:
                return "なし"
            dn = sum(1 for t in xs if min(v for d, v in sorted(t["path"].items())[:10]) <= 0.95)
            return f"{dn / len(xs):.0%}"
        for lab_, sel_ in (("テーマ指数が50日線より下", lambda t: t["sd"] in TH50), ("SOXが50日線より下で下向き", lambda t: t["sd"] in SOXDN),
                           ("銘柄が50日線より下で下向き（逆張り）", lambda t: t["rule"] in ("B", "C") and stock_dn(t["sym"], t["sd"])),
                           ("テーマが50日線より下で5日線も下", lambda t: t["sd"] in THTURN)):
            print(f"【{lab_}】の日の合図: {stats(sel_)}、10日以内にさらに−5%: {deeper(sel_)} ／ それ以外: {stats(lambda t: not sel_(t))}、さらに−5%: {deeper(lambda t: not sel_(t))}", file=sys.stderr)
        print("警告・S2の日に合図:", stats(lambda t: t["sd"] in WARN), file=sys.stderr)
        print("それ以外の日に合図:", stats(lambda t: t["sd"] not in WARN), file=sys.stderr)
        for rl in ("B", "C", "M", "V"):
            print(f"  ルール{rl}: 警告・S2 {stats(lambda t: t['rule'] == rl and t['sd'] in WARN)} ／ それ以外 {stats(lambda t: t['rule'] == rl and t['sd'] not in WARN)}", file=sys.stderr)
        a_w, a_n, c_w, c_n = [], [], [], []
        for q in range(30):
            lg = []
            port(trs, 5000 + q, days[0], days[-1], sp["slots"], sp["cap"], sp["swap"], sp["abn"], log=lg)
            ex = sorted([x for x in lg if x[0] != "eq" and x[0] >= i15 and x[1]], key=lambda x: x[0])
            for x in ex:
                (a_w if x[0] in WARN_BUY else a_n).append(x[2] == "stop")
            for sx in (x for x in ex if x[2] == "stop"):
                k = di.get(sx[1])
                if k is None:
                    continue
                nxt = [y for y in ex if sx[1] < y[0] <= days[min(k + 20, len(days) - 1)]]
                (c_w if sx[1] in WARN else c_n).extend(y[2] == "stop" for y in nxt)
        pr = lambda v: f"{sum(v) / len(v):.0%}（{len(v)}件）" if v else "なし"
        print(f"実際に買えた売買（30通りの合計）: 警告・S2の時期に買った売買の損切り {pr(a_w)} ／ それ以外 {pr(a_n)}", file=sys.stderr)
        print(f"損切りの後20取引日以内に買った売買がまた損切り: 損切りが警告・S2の日 {pr(c_w)} ／ それ以外 {pr(c_n)}", file=sys.stderr)
        return
    last3 = (dt.date.fromisoformat(days[-1]) - dt.timedelta(days=365 * 3)).isoformat()
    l3 = min(d for d in days if d >= last3)
    is_hi = max(d for d in days if d <= cb.IS_END)
    oos_lo = min(d for d in days if d >= cb.OOS_START)
    med = lambda xs: sorted(xs)[len(xs) // 2]
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 直した数え方で年率を上げる形を探す（{part}）\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage opt{part} --keep-open --overlap\n---\n")
    w(f"# 直した数え方で、年率を上げる形を探す（{'決まりを1つずつ変える' if part == 1 else '良かった形の組み合わせ'}）\n")
    w("2026-10-16、ユーザーの指示「時間は掛かっても良いので正確に調査して。年率が下がるならきちんと上がるルールを作って」。"
      "**売買の数え方は直した形**（同じ銘柄に続けて出る合図も数える・最終日に持っている売買も最終日の終値で数える）。"
      "今のルール: 後知恵なしの監視銘柄でAI・半導体・データセンター関連の業種を先に買う、4つのルール、4銘柄・1銘柄＝その日の資金÷4、同じ業種2銘柄まで、"
      "同じ日の候補は50日線の傾きが小さい順、案1、損切りは全部のルールで日中の逆指値15%。2015年〜（株価は" + days[-1] + "まで）、片道0.1%込み。乱数30通り×2組の中央値。"
      "「続けての合図」＝同じ銘柄・同じルールの合図が前の取引日にも出ていた合図（毎朝のスキャンでは前日の record.json と比べれば分かる）。\n")
    REF = os.environ.get("OPT_REF", "今のルール（傾きの小さい順）")   # 「判定」で比べる相手の形（2026-10-17 から今のルールは RSの高い順）
    SEP = os.environ.get("OPT_SEP") == "1"   # 2026-09-01 に空の枠から始めた 10/15 までの増減の列
    sep_lo = min(d for d in days if d >= "2026-09-01")
    if any("kx" in sp_ and sp_["kx"] or "kb" in sp_ and sp_["kb"] for _, sp_ in forms):
        w("使った判定（その日の引けで判定し、翌取引日の寄り付きで手じまう・その日の合図では買わない）。信用の判定（K）は、FREDのハイイールド債の利回り差が2023-10より前にないため、"
          "社債ETFと同じくらいの年限の国債ETFの比（金利の動きを打ち消す。配当調整済み）を使った。2015年〜でその状態だった日の割合と、2026-09-28以降に出た日:\n")
        used_ = {sp_[x][0] for _, sp_ in forms for x in ("kx", "kb") if sp_.get(x)}
        for k_, v_ in KD.items():
            if k_ not in used_:
                continue
            n_ = sum(1 for d in days if d >= "2015-01-01")
            octd = sorted(d for d in v_ if d >= "2026-09-28")
            w(f"- {k_}: {KN[k_]}（{sum(1 for d in v_ if d >= '2015-01-01') / n_ * 100:.1f}%の日）。2026-09-28以降: {'、'.join(octd) or 'なし'}")
        w("\n対応: 損の出ている保有＝判定の日の終値が買値より下の保有を翌朝に売る／買値から−8%以下の保有を翌朝に売る（Pの SOX の条件を信用の判定に替えた形）／全部の保有を翌朝に売る／"
          "その日（合図の日）が判定の日なら順張り（ミネルヴィニ・新高値V2）だけ、または全部の新しい買いを止める／判定の日から、HYG/IEI の終値が10日線を上回るまで全部の新しい買いを止める。\n")
    w(f"「判定」は、乱数の組ごとに 2015〜2021年・2022年〜 の両方で「{REF}」を上回ったか。\n")
    w("| 形 | 組 | 年率 | 含み損込みの最大下落率 | 2015〜2021年 | 2022年〜 | 直近3年 |" + (f" 2026年9月〜（{days[-1][5:].replace('-', '/')}まで） |" if SEP else "") + " 判定 |")
    w("|---|---|---|---|---|---|---|" + ("---|" if SEP else "") + "---|")
    res = {}
    if os.environ.get("OPT_DUPSTATS") == "1":   # 2026-10-29: 同じ日・同じ銘柄に複数のルールの合図が出た売買の数と、ルールごとの成績
        trs_d, _ = make({"prio": "rs"})
        grp = {}
        for t in trs_d:
            if not t.get("ghost"):
                grp.setdefault((t["sym"], t["in"]), []).append(t)
        dup = {k: v for k, v in grp.items() if len({x["rule"] for x in v}) > 1}
        ret = lambda x: x["path"].get(x["out"], 1.0) - 1
        w("\n## 同じ日・同じ銘柄に複数のルールの合図が出た売買\n")
        w(f"買う日と銘柄が同じ売買（ルールが違うもの）: {len(dup)}組（全部の買う日×銘柄 {len(grp)} 組のうち {len(dup) / max(1, len(grp)) * 100:.1f}%）。")
        combo = {}
        for v in dup.values():
            k = "＋".join(sorted({x["rule"] for x in v}))
            combo[k] = combo.get(k, 0) + 1
        w("ルールの組み合わせ（B=押し目、C=急落の底、M=ミネルヴィニ、V=新高値V2）: " + "、".join(f"{k} {n}組" for k, n in sorted(combo.items(), key=lambda z: -z[1])) + "\n")
        w("| 期間 | 組の数 | ルール | 件数 | 勝率 | 1回平均 | 1回の中央値 |")
        w("|---|---|---|---|---|---|---|")
        for cb_ in ("B＋C", "M＋V"):
            for lab, lo, hi in (("2015年〜全部", "0000", "9999"), ("2015〜2021年", "0000", cb.IS_END), ("2022年〜", cb.OOS_START, "9999")):
                ks = [k for k, v in dup.items() if lo <= k[1] <= hi and "＋".join(sorted({x["rule"] for x in v})) == cb_]
                for rl in cb_.split("＋"):
                    xs = [ret(x) for k in ks for x in dup[k] if x["rule"] == rl]
                    if xs:
                        w(f"| {lab}（{cb_}） | {len(ks)} | {rl} | {len(xs)} | {sum(1 for x in xs if x > 0) / len(xs) * 100:.0f}% | {sum(xs) / len(xs) * 100:+.2f}% | {med(xs) * 100:+.2f}% |")
        w("")
    if os.environ.get("OPT_THRU_RAND"):   # 2026-12-13 ユーザーの指示「全て検証して」（案2）: 通しも1年の区切りと同じ乱数（同じ日の候補の買う順番を乱数・候補の一部を見送る）で回す
        _RF.update(skip=float(os.environ["OPT_THRU_RAND"]), order=True)
    sdump_ = {}   # OPT_SEEDDUMP: 乱数ごとの (年率, 最大下落率, 2015〜2021年, 2022年〜)
    for nm, spec in forms:
        trs, sp = make(spec)
        for s0 in (5000, 7300):
            cg, mm, ii, oo, g3, gs = [], [], [], [], [], []
            sy = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(sep_lo)).days / 365.25
            for q in range(30):
                g, m = port(trs, s0 + q, days[0], days[-1], sp["slots"], sp["cap"], sp["swap"], sp["abn"])
                cg.append(g); mm.append(m)
                ii.append(port(trs, s0 + q, days[0], is_hi, sp["slots"], sp["cap"], sp["swap"], sp["abn"])[0])
                oo.append(port(trs, s0 + q, oos_lo, days[-1], sp["slots"], sp["cap"], sp["swap"], sp["abn"])[0])
                g3.append(port(trs, s0 + q, l3, days[-1], sp["slots"], sp["cap"], sp["swap"], sp["abn"])[0])
                if SEP:
                    gs.append((1 + port(trs, s0 + q, sep_lo, days[-1], sp["slots"], sp["cap"], sp["swap"], sp["abn"])[0]) ** sy - 1)
            res[(nm, s0)] = (med(cg), med(mm), med(ii), med(oo))
            sdump_.setdefault(nm, {})[str(s0)] = [list(x) for x in zip(cg, mm, ii, oo)]
            b0 = res.get((REF, s0))
            ok = b0 and nm != REF and med(ii) > b0[2] and med(oo) > b0[3]
            w(f"| {nm} | {'1組目' if s0 == 5000 else '2組目'} | {pct(med(cg))} | {pct(med(mm))} | {pct(med(ii))} | {pct(med(oo))} | {pct(med(g3))} |"
              + (f" {pct(med(gs))} |" if SEP else "") + f" {'両方の期間で上' if ok else ''} |")
            print(nm, s0, file=sys.stderr)
    if os.environ.get("OPT_SEEDDUMP"):
        json.dump(sdump_, open(os.environ["OPT_SEEDDUMP"], "w"), ensure_ascii=False)
    if os.environ.get("OPT_YEARLY"):   # 年ごと（2026-11-03 直した: 続けて持った資金の、前の年の終わりから1年の増減。乱数30通りの中央値）
        # 以前は「その年の初めに空の枠から始めた1年」で、年末をまたぐ売買を数えていなかった（port は lo〜hi に買って売った売買だけを使う）。
        # そのため長く持つ売買の多い年（2024・2025年など）が大きくずれ、年ごとの数字をつなげても年率と合わなかった（ユーザーの指摘 2026-11-03）
        years = sorted({d[:4] for d in days})
        w("\n## 年ごとの成績（続けて持った資金の、前の年の終わりから1年の増減。乱数30通りの中央値。2026-11-03 に直した数え方）\n")
        w("| 形 | " + " | ".join(years) + " |")
        w("|---|" + "---|" * len(years))
        yend = {y: max(k for k, d in enumerate(days) if d[:4] == y) for y in years}
        for nm, spec in forms:
            trs, sp = make(spec)
            per_ = {y: [] for y in years}
            for q in range(30):
                lg_ = []
                port(trs, 5000 + q, days[0], days[-1], sp["slots"], sp["cap"], sp["swap"], sp["abn"], log=lg_)
                eqd_ = {x[1]: x[2] for x in lg_ if x[0] == "eq"}
                prev_ = 1.0
                for y in years:
                    e_ = eqd_.get(days[yend[y]])
                    if e_ is None:
                        continue
                    per_[y].append(e_ / prev_ - 1)
                    prev_ = e_
            w(f"| {nm} | " + " | ".join(pct(med(per_[y])) if per_[y] else "—" for y in years) + " |")
            print("年ごと", nm, file=sys.stderr)
    good = [nm for nm, _ in forms if nm not in (REF, "今のルール（傾きの小さい順）") and all(res[(nm, s)][2] > res[(REF, s)][2] and res[(nm, s)][3] > res[(REF, s)][3] for s in (5000, 7300))]
    w(f"\n2組とも、2015〜2021年・2022年〜の両方で「{REF}」を上回った形: " + ("、".join(good) or "なし") + "\n")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(OUTDIR + f"直した数え方で年率を上げる形を探す_{part}" + os.environ.get("OUT_SUFFIX", "") + ".md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)
    if os.environ.get("OPT_EQDUMP"):   # 毎日の資金を書き出す（2026-10-23 ユーザーの質問「実際の候補での成績は過去に前例のない下げか」）
        # REF の形、乱数30通り。2015年〜続けて運用した資金（eq）と、OPT_EQDUMP_START（既定 2026-10-02 の引け＝実際の運用の開始）に空の枠から始めた資金（live）
        import json as _js
        st_ = os.environ.get("OPT_EQDUMP_START", "2026-10-02")
        allf = {}
        for nm_, spec_ in forms:   # OPT_EQDUMP_ALL=1 なら全部の形（キーは形の名前）、なければ REF だけ（以前の形式）
            if nm_ != REF and os.environ.get("OPT_EQDUMP_ALL") != "1":
                continue
            trs, sp = make(spec_)
            out = {"days": days, "eq": [], "live": [], "live_trades": [], "trades": []}
            byd = {(t["sym"], t["in"]): t for t in trs}
            byd3 = {(t["sym"], t["in"], t["out"]): t for t in trs}   # 2026-12-13: 同じ銘柄・同じ買った日の売買が2つある（押し目と急落の底）ときの取り違えを防ぐ
            _tt = lambda x: byd3.get((x[3], x[0], x[1])) or byd.get((x[3], x[0])) or {}
            # 売買の記録: (買った日, 売った日, 理由, 銘柄, ルール, 2倍ETFなら2, テーマの外なら1, 買う金額の倍率, 損益)。2026-11-22: 空き枠がテーマの外に回る割合を数えるため
            trow = lambda x: [x[0], x[1], x[2], x[3], _tt(x).get("rule"), 2 if _tt(x).get("L") == 2 else 1,
                              1 if _tt(x).get("x") == "out" else 0, _tt(x).get("szm", 1.0), _tt(x).get("ret"),
                              _tt(x).get("px"), _tt(x).get("xp")]   # 2026-12-13: 答え合わせ用の買値・売値（元の株）
            for q in range(30):
                for key, d_from in (("eq", days[0]), ("live", st_)):
                    lg = []
                    port(trs, 5000 + q, d_from, days[-1], sp["slots"], sp["cap"], sp["swap"], sp["abn"], log=lg)
                    eqd = {x[1]: x[2] for x in lg if x[0] == "eq"}
                    out[key].append([eqd.get(d) for d in days])
                    if key == "live":
                        out["live_trades"].append([trow(x) for x in lg if x[0] not in ("eq", "req", "cb")])
                    elif q < 10:
                        out["trades"].append([trow(x) for x in lg if x[0] not in ("eq", "req", "cb")])
            allf[nm_] = out
        allf["_regs"] = {k_: sorted(SKIPSET[k_]) for k_ in ("b50", "b50h", "b50nl", "b200h", "b50w30", "sox200", "both200") if k_ in SKIPSET}
        for k_ in ("FTD_N", "FTD_S", "W30"):   # 2026-11-26: 底の合図の日（フォロースルー・デー・ステージ2）。切り替えて混ぜる形の「攻めに戻す合図」に使う
            allf["_regs"]["bot_" + k_] = sorted(BOTTOM.get(k_, ()))
        allf["_breadth"] = BREADTH
        _js.dump(allf if os.environ.get("OPT_EQDUMP_ALL") == "1" else allf[REF], open(os.environ["OPT_EQDUMP"], "w"), ensure_ascii=False)
        print("資金を書き出し", os.environ["OPT_EQDUMP"], file=sys.stderr)
    if os.environ.get("OPT_DEBUG_EQ"):   # 調べる用: 最初の形の乱数1通りの、指定の日からの資金と保有（OPT_DEBUG_EQ=開始日）
        trs, sp = make(forms[1][1] if len(forms) > 1 else forms[0][1])
        lg = []
        port(trs, 5000, days[0], days[-1], sp["slots"], sp["cap"], sp["swap"], sp["abn"], log=lg)
        d0 = os.environ["OPT_DEBUG_EQ"]
        byd = {(t["sym"], t["in"]): t for t in trs}
        for x in lg:
            if x[0] == "eq" and x[1] >= d0:
                print("資金", x[1], f"{x[2]:.4f}", file=sys.stderr)
            elif x[0] != "eq" and (x[1] is None or x[1] >= d0):
                t = byd.get((x[3], x[0]))
                pv = sorted((t or {}).get("path", {}).items())[-6:]
                print("保有", x[3], "買い", x[0], "売り", x[1], x[2], "2倍" if t and t.get("L") == 2 else "株", (t or {}).get("rule"), " ".join(f"{d[5:]}:{v:.3f}" for d, v in pv), file=sys.stderr)
    if os.environ.get("OPT_STOPLOG") == "1":   # 下げごとの損切りの数と、その間の資金の増減（2026-10-18 ユーザーの指示）
        # 下げの回: SOXが直近20取引日の最高値から−7%以上になった日のうち、その前の20取引日にその状態がなかった日（2015年〜）。今回（2026-10-12〜）も入れる
        i15 = min(k for k, d in enumerate(days) if d >= "2015-01-01")
        isD = [sdd20[d] <= -0.07 for d in days]
        eps, last = [], -999
        for k in range(i15, len(days)):
            if isD[k]:
                if k - last > 20:
                    eps.append(k)
                last = k
        cur_ = min((k for k, d in enumerate(days) if d >= "2026-10-12" and isD[k]), default=None)
        if cur_ is not None and cur_ not in eps:
            eps.append(cur_)
        eps.sort()
        W_ = 30
        big = {k: (min(x for x in sox[k:k + 61] if x) / sox[k] - 1) <= -0.15 for k in eps}
        stats = {}   # (形, 回) -> [損切りの数, 全部が損切りだったか, 持っていた数, 異常の売りの数, 30日の資金の増減]
        for nm, spec in forms:
            trs, sp = make(spec)
            for q in range(30):
                lg = []
                port(trs, 5000 + q, days[0], days[-1], sp["slots"], sp["cap"], sp["swap"], sp["abn"], log=lg)
                eqd = {x[1]: x[2] for x in lg if x[0] == "eq"}
                plog_ = [x for x in lg if x[0] != "eq"]
                for k in eps:
                    e, we = days[k], days[min(k + W_, len(days) - 1)]
                    pe = days[k - 1]
                    held0 = [x for x in plog_ if x[0] < e and (x[1] is None or x[1] >= e)]
                    st_ = sum(1 for x in plog_ if x[2] == "stop" and x[1] is not None and e <= x[1] <= we)
                    allst = bool(held0) and all(x[2] == "stop" and x[1] is not None and x[1] <= we for x in held0)
                    ab_ = sum(1 for x in plog_ if x[2] == "abn" and e <= x[1] <= we)
                    r_ = eqd[we] / eqd[pe] - 1 if pe in eqd and we in eqd else 0.0
                    stats.setdefault((nm, k), []).append((st_, allst, len(held0), ab_, r_))
            print("損切りの数", nm, file=sys.stderr)
        mean = lambda xs: sum(xs) / len(xs) if xs else 0.0
        L2 = [f"---\ntype: backtest\ntitle: 下げごとの損切りの数と資金の増減\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage opt2（OPT_STOPLOG=1）\n---\n",
              f"# SOXの下げごとの、損切りの数と資金の増減{'（87銘柄に固定・後知恵あり）' if os.environ.get('OUT_SUFFIX', '').endswith('87銘柄') else ''}\n",
              "2026-10-18、ユーザーの指示「33回下げた時、損切りしてないのですか？問題なのは全ての銘柄が損切りに達した事で異常事態を対策できなかった事」。"
              f"下げの回＝SOXが直近20取引日の最高値から−7%以上になった日のうち、その前の20取引日にその状態がなかった日（2015年〜、株価は{days[-1]}まで）。今回（2026-10-12〜）も入れた。"
              f"それぞれの回の日から{W_}取引日の間を数えた。乱数30通りの平均。「大きな下げ」＝その後60取引日の間にSOXがさらに−15%以上下げた回。\n",
              "- 損切り: 日中の逆指値15%（窓を開けて下で寄った場合も）で終わった売買の数。全部が損切り: 下げの日に持っていた保有が、全部その期間に損切りで終わった割合。\n"]
        base_nm = forms[1][0] if len(forms) > 1 else forms[0][0]
        others = [nm for nm, _ in forms if nm not in (base_nm, "今のルール（傾きの小さい順）")]
        L2.append(f"| 下げの日 | 大きな下げ | {base_nm}: 損切り | 全部が損切り | 持っていた数 | 30日の資金の増減 | " + " | ".join(f"{nm.replace(base_nm + '＋', '')}: 30日の増減（異常の売り）" for nm in others) + " |")
        L2.append("|---|---|---|---|---|---|" + "---|" * len(others))
        for k in eps:
            b_ = stats[(base_nm, k)]
            row = f"| {days[k]}{'（今回）' if k == cur_ else ''} | {'大' if big[k] else ''} | {mean([x[0] for x in b_]):.1f} | {mean([x[1] for x in b_]) * 100:.0f}% | {mean([x[2] for x in b_]):.1f} | {mean([x[4] for x in b_]) * 100:+.1f}% | "
            row += " | ".join(f"{mean([x[4] for x in stats[(nm, k)]]) * 100:+.1f}%（{mean([x[3] for x in stats[(nm, k)]]):.1f}）" for nm in others) + " |"
            L2.append(row)
        L2.append("\n## まとめ（30日の資金の増減の合計。土台との差）\n")
        L2.append("| 形 | 大きな下げの回（" + str(sum(1 for k in eps if big[k])) + "回） | それ以外の回（" + str(sum(1 for k in eps if not big[k] and k != cur_)) + "回） | 今回 |")
        L2.append("|---|---|---|---|")
        for nm in [base_nm] + others:
            def tot(sel):
                return sum(mean([x[4] for x in stats[(nm, k)]]) - (0 if nm == base_nm else mean([x[4] for x in stats[(base_nm, k)]])) for k in eps if sel(k)) * 100
            lab = "（土台そのもの: 増減の合計）" if nm == base_nm else "（土台との差の合計）"
            L2.append(f"| {nm.replace(base_nm + '＋', '')}{lab} | {tot(lambda k: big[k]):+.1f}ポイント | {tot(lambda k: not big[k] and k != cur_):+.1f}ポイント | {tot(lambda k: k == cur_):+.1f}ポイント |")
        L2.append("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
        open(OUTDIR + "下げごとの損切りの数" + os.environ.get("OUT_SUFFIX", "") + ".md", "w", encoding="utf-8").write("\n".join(L2) + "\n")
        print("書き出し（損切りの数）", file=sys.stderr)


def audit_stage(base, data, sim, days, ind, cache, flags):
    """点検（2026-10-16）: 今まで採用した主な決まり（ルールの組み合わせ・買う順番・2倍ETFの使い方）が、直した数え方でも成り立つか。
    flags: 売買の数え方（'old' = 以前、'fixed' = --keep-open --overlap）。結果は OUT_SUFFIX 付きの別ファイル"""
    import json
    from backtest_caps import THEME
    DC = {"Electrical Equipment & Parts", "Specialty Industrial Machinery", "Engineering & Construction", "Building Products & Equipment",
          "Utilities—Independent Power Producers", "REIT—Specialty"}
    AI = set(THEME) | DC
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {s for s, d in drag.items() if d < 0.15}
    up, prev = etf_up_days(cache)
    di = {d: k for k, d in enumerate(days)}
    stock = []
    for b in base:
        s = data[b["sym"]]
        floor = b["px"] * (1 - STOP)
        if b["rule"] != "B":
            for j in range(b["i0"], b["i1"]):
                if s["l"][j] <= floor:
                    b = {**b, "i1": j, "xp": min(s["o"][j] if j > b["i0"] else b["px"], floor)}
                    break
        p = sim(b, half=xc.c1)
        stock.append({"sym": b["sym"], "in": s["date"][b["i0"]], "out": max(p), "path": p, "rule": b["rule"], "ret": p[max(p)] - 1,
                      "s50": s50(b), "rs": s["rs"][b["i0"] - 1] or 0, "ai": ind.get(b["sym"]) in AI})
    def lev(trs, mode):
        out = []
        for t in trs:
            if t["sym"] not in HAS or mode == "none" or (mode == "reg" and prev(t["in"]) not in up):
                out.append(t)
                continue
            fee = drag[t["sym"]] / 252
            e, pr, pv = 1 - COST, 1 - COST, {}
            for d in sorted(t["path"]):
                e = max(0.0, e * (1 + 2 * (t["path"][d] / pr - 1)) * (1 - fee))
                pr = t["path"][d]
                pv[d] = e
            out.append({**t, "path": pv})
        return out

    def port(trs, seed, lo, hi):
        by_in = {}
        for t in trs:
            if lo <= t["in"] and t["out"] <= hi:
                by_in.setdefault(t["in"], []).append(t)
        rnd = random.Random(seed)
        cash, held, peak, mdd, eq = 1.0, [], 1.0, 0.0, 1.0
        dd = days[di[lo]:di[hi] + 1]
        for d in dd:
            still = []
            for h in held:
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                else:
                    still.append(h)
            held = still
            eq = cash + sum(h["size"] * h["v"] for h in held)
            for t in sorted(by_in.get(d, []), key=lambda t: (t["prio"], rnd.random())):
                if any(h["t"]["sym"] == t["sym"] for h in held):
                    continue
                if len(held) >= SLOTS:
                    break
                if sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                    continue
                size = min(eq / SLOTS, cash)
                if size <= 0:
                    break
                cash -= size
                v0 = t["path"].get(d, 1.0)
                if t["out"] == d:
                    cash += size * v0
                    continue
                held.append({"t": t, "size": size, "v": v0})
            eq = cash + sum(h["size"] * h["v"] for h in held)
            peak = max(peak, eq)
            mdd = max(mdd, 1 - eq / peak)
        yrs = (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25
        return eq ** (1 / yrs) - 1, mdd

    is_hi = max(d for d in days if d <= cb.IS_END)
    oos_lo = min(d for d in days if d >= cb.OOS_START)
    med = lambda xs: sorted(xs)[len(xs) // 2]
    yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    P = {"slope": lambda t: (0 if t["ai"] else 1, t["s50"]), "random": lambda t: (0 if t["ai"] else 1, 0), "rs": lambda t: (0 if t["ai"] else 1, -t["rs"]),
         "slope_all": lambda t: t["s50"]}
    def mk(rules=("B", "C", "M", "V"), prio="slope", etf="reg"):
        return lev([{**t, "prio": P[prio](t)} for t in stock if t["rule"] in rules], etf)
    forms = [("今のルール（4つのルール・AI半導体を先に・傾きの小さい順・案1）", mk()),
             ("押し目を外す", mk(("C", "M", "V"))), ("急落の底を外す", mk(("B", "M", "V"))),
             ("ミネルヴィニを外す", mk(("B", "C", "V"))), ("新高値V2を外す", mk(("B", "C", "M"))),
             ("押し目だけ", mk(("B",))), ("急落の底だけ", mk(("C",))), ("順張りだけ（ミネルヴィニ・新高値V2）", mk(("M", "V"))),
             ("買う順番: ランダム（AI半導体は先）", mk(prio="random")), ("買う順番: RSの高い順（AI半導体は先）", mk(prio="rs")),
             ("2倍ETFを使わない（株だけ）", mk(etf="none")), ("2倍ETFをいつでも使う（案1の前）", mk(etf="all"))]
    L = []
    w = L.append
    lab = "以前の数え方" if flags == "old" else "直した数え方（--keep-open --overlap）"
    w(f"---\ntype: backtest\ntitle: 点検 採用した決まりの確かめ直し（{lab}）\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage audit{'' if flags == 'old' else ' --keep-open --overlap'}\n---\n")
    w(f"# 点検: 今まで採用した決まりが、{lab}でも成り立つか\n")
    w("2026-10-16、ユーザーの指示「今まで行った全てのバックテストで不備がないか確認して」。後知恵なしの監視銘柄、損切りは全部のルールで日中の逆指値15%、4銘柄・1銘柄＝その日の資金÷4、同じ業種2銘柄まで、2015年〜（株価は" + days[-1] + "まで）、片道0.1%込み。乱数30通り×2組の中央値。\n")
    w("## 1. ルールごとの合図の成績（株の値段、枠に入らなかった合図も含む）\n")
    w("| ルール | 合図の数（年） | 勝率 | 1回平均 | 1回の中央値 |")
    w("|---|---|---|---|---|")
    for r, nm in (("B", "押し目"), ("C", "急落の底"), ("M", "ミネルヴィニ"), ("V", "新高値V2")):
        xs = [t["ret"] for t in stock if t["rule"] == r]
        if xs:
            w(f"| {nm} | {len(xs)}（{len(xs) / yrs:.0f}） | {sum(x > 0 for x in xs) / len(xs) * 100:.0f}% | {pct(sum(xs) / len(xs))} | {pct(med(xs))} |")
    w("\n## 2. 資金全体\n")
    w("| 形 | 組 | 年率 | 含み損込みの最大下落率 | 2015〜2021年 | 2022年〜 |")
    w("|---|---|---|---|---|---|")
    for nm, trs in forms:
        for s0 in (5000, 7300):
            cg, mm, ii, oo = [], [], [], []
            for q in range(30):
                g, m = port(trs, s0 + q, days[0], days[-1])
                cg.append(g); mm.append(m)
                ii.append(port(trs, s0 + q, days[0], is_hi)[0]); oo.append(port(trs, s0 + q, oos_lo, days[-1])[0])
            w(f"| {nm} | {'1組目' if s0 == 5000 else '2組目'} | {pct(med(cg))} | {pct(med(mm))} | {pct(med(ii))} | {pct(med(oo))} |")
            print(nm, s0, file=sys.stderr)
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(OUTDIR + "点検_採用した決まりの確かめ直し" + os.environ.get("OUT_SUFFIX", "") + ".md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def sigcount_stage(base, data, days, watch87):
    """1日に出る買いの合図（パターンA）の数の分布（2026-10-25 ユーザーの質問「こんなに候補が上がる予定でしたか」）。
    合図の日＝買う日の前の取引日。同じ銘柄・同じルールは1つと数える（毎朝のスキャンの件数の上限・同じ業種の上限・保有中の除外の前）"""
    di = {d: k for k, d in enumerate(days)}
    per = {}
    for b in base:
        if b.get("x"):
            continue
        k = di.get(data[b["sym"]]["date"][b["i0"]])
        if k:
            per.setdefault(days[k - 1], set()).add((b["sym"], b["rule"]))
    sd = [d for d in days[:-1] if d >= "2015-01-02"]
    def row(lab, ds):
        n = [len(per.get(d, ())) for d in ds]
        if not n:
            return ""
        z, s14, s5, s10 = (sum(1 for x in n if f(x)) / len(n) for f in (lambda x: x == 0, lambda x: 1 <= x <= 4, lambda x: x >= 5, lambda x: x >= 10))
        srt = sorted(n)
        return f"| {lab} | {len(n)} | {z:.0%} | {s14:.0%} | {s5:.0%} | {s10:.0%} | {sum(n) / len(n):.1f} | {srt[len(n) // 2]} | {max(n)} |"
    nm = "今の87銘柄（後知恵あり）" if watch87 else "後知恵なしの監視銘柄"
    L = [f"---\ntype: backtest\ntitle: 1日の買いの合図の数（{nm}）\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage sigcount{' --watch87' if watch87 else ''}\n---\n",
         f"# 1日に出る買いの合図（パターンA）の数（{nm}）\n",
         "4つのルール（押し目・急落の底・ミネルヴィニ・新高値V2）の合図の日ごとの数。同じ銘柄・同じルールは1つ。毎朝のスキャンの件数の上限・同じ業種2銘柄まで・保有中の除外をする前の数。予約（パターンB）は入っていない。\n",
         "| 期間 | 取引日 | 合図0件の日 | 1〜4件 | 5件以上 | 10件以上 | 1日平均 | 中央値 | 最大 |", "|---|---|---|---|---|---|---|---|---|",
         row("2015年〜全部", sd)]
    for y in sorted({d[:4] for d in sd}):
        L.append(row(y, [d for d in sd if d[:4] == y]))
    for lab, lo, hi in (("2026年9月", "2026-09-01", "2026-09-30"), ("2026年10月", "2026-10-01", "2026-10-31")):
        L.append(row(lab, [d for d in sd if lo <= d <= hi]))
    L.append("\n## 2026-09-21 以降の日ごと\n")
    L.append("| 合図の日 | 数 | 合図 |")
    L.append("|---|---|---|")
    RN = {"B": "押し目", "C": "急落の底", "M": "ミネルヴィニ", "V": "新高値V2"}
    for d in [d for d in days if d >= "2026-09-21"]:
        x = sorted(per.get(d, ()))
        L.append(f"| {d} | {len(x)} | {'、'.join(f'{s}（{RN.get(r, r)}）' for s, r in x)} |")
    L.append("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    out = OUTDIR + f"1日の買いの合図の数{'_87銘柄' if watch87 else ''}.md"
    open(out, "w", encoding="utf-8").write("\n".join(x for x in L if x is not None) + "\n")
    print(out)


def parity_stage(base, data, days, recdir, fns, members):
    """バックテストの合図と、毎朝の実際のスキャン（record.json）の候補（パターンA）が一致するかの点検（2026-10-16 ユーザーの指示「全部のバックテストに不備がないか」）。
    --watch87 で、監視銘柄を今の87銘柄に固定して使う。バックテストは合図の日の翌取引日の寄り付きで買うので、合図の日＝買った日の前の取引日"""
    import glob
    import json
    KIND = lambda k: "B" if "ボリンジャー" in k else "C" if "急落の底" in k else "V" if "新高値" in k else "M" if "ミネルヴィニ" in k else "?"
    RN = {"B": "押し目", "C": "急落の底", "M": "ミネルヴィニ", "V": "新高値V2"}
    di = {d: k for k, d in enumerate(days)}
    bt = {}
    for b in base:
        d_in = data[b["sym"]]["date"][b["i0"]]
        k = di.get(d_in)
        if k:
            bt.setdefault(days[k - 1], set()).add((b["sym"], b["rule"]))
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: バックテストの合図と毎朝のスキャンの一致\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage parity --watch87\n---\n")
    w("# バックテストの合図と、毎朝の実際のスキャン（`record.json`）の候補が一致するか\n")
    w("監視銘柄を今の87銘柄に固定したバックテストの合図（急落の底・押し目・ミネルヴィニ・新高値V2）と、毎朝のスキャンのパターンA（翌日の寄り付きで買う候補）を、合図の日（米国の引けの日）ごとに比べた。"
      "毎朝のスキャンは件数の上限（急落の底・新高値は4件、新高値V2はRS上位10）・同じ業種2銘柄まで・保有中の銘柄を外すので、バックテストの合図の方が多いのは正常。"
      "**毎朝のスキャンにあってバックテストにない合図**があれば、計算の食い違い。\n")
    w("| 合図の日 | 毎朝のスキャンのA | バックテストの合図 | スキャンにあってバックテストにない | バックテストにあってスキャンにない |")
    w("|---|---|---|---|---|")
    miss_total, live_total, why_ = 0, 0, []
    for f in sorted(glob.glob(os.path.join(recdir, "*.json"))):
        r = json.load(open(f, encoding="utf-8"))
        d = r["trade_date"]
        if d not in di:
            continue
        live = {(c["sym"], KIND(c["kind"])) for c in r["candidates"] + r.get("omitted", []) if c.get("pattern") == "A"}   # omitted: 枠外で表に出さなかった候補（2026-10-25〜）
        held = {h["sym"] for h in r.get("holdings", [])}
        b_ = set()   # バックテストの合図の関数と銘柄選びの条件を、その日の引けで直接当てた結果（売買の数え方の影響を受けない）
        for sym, s_ in data.items():
            if d not in s_["date"]:
                continue
            i = s_["date"].index(d)
            for k, (f, okf) in fns.items():
                try:
                    if okf(s_, i, members[sym]) and f(i, s_) is not None:
                        b_.add((sym, k))
                except (TypeError, ValueError, IndexError, ZeroDivisionError, KeyError):
                    pass
        miss = live - b_
        extra = {x for x in b_ - live if x[0] not in held}
        miss_total += len(miss)
        live_total += len(live)
        fmt = lambda xs: "、".join(f"{s}（{RN.get(k, k)}）" for s, k in sorted(xs)) or "—"
        w(f"| {d} | {fmt(live)} | {fmt(b_)} | **{fmt(miss)}** | {fmt(extra)} |")
    w(f"\n毎朝のスキャンのAの合図 {live_total} 件のうち、バックテストにない合図: **{miss_total} 件**\n")
    w("## 売買の数え方の不備（2026-10-16 の点検で見つかった）\n")
    w("- 合図そのものは一致していても、バックテストの売買の一覧（`backtest_lib.gen_trades`・押し目の `b3_exit`）は、**データの最終日までに売りが来ていない売買を数えない**。"
      "そのため、最終日の近くで買って、まだ持っている（損をしている）売買が、成績から抜けていた。2015年〜の成績への影響は最後の数週間だけだが、"
      "「直近」「2026年9月〜」などの短い期間の数字と、今の下落の大きさは、実際より良く出ていた。")
    w("- 同じ銘柄・同じルールの売買を持っている間は、その銘柄の次の合図を数えない（実際に枠に入らなかった合図も、持っている扱いになる）。\n")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(OUTDIR + "バックテストの合図と毎朝のスキャンの一致.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", miss_total, live_total, file=sys.stderr)


def shock_stage(base, data, sim, days, ind, members, cache, watch87=False):
    """通常とは違う急な下げ（ショック）を早く察知して、15%の損切りより前に手じまう形と、底を確かめるまで新しい買いを止める形（2026-10-16 ユーザーの指示）。
    土台は今のルール（AI・半導体・データセンター関連を先に買う、4銘柄、同じ業種2銘柄まで、50日線の傾きが小さい順、案1、損切りは全部のルールで日中の逆指値15%）。
    判定はその日の引けで行い、翌取引日の寄り付きで手じまう・その日の買いを止める（後知恵なし）"""
    import json
    from backtest_caps import THEME
    from backtest_lib import is_member, load_prices
    DC = {"Electrical Equipment & Parts", "Specialty Industrial Machinery", "Engineering & Construction", "Building Products & Equipment",
          "Utilities—Independent Power Producers", "REIT—Specialty"}
    AI = set(THEME) | DC
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {s for s, d in drag.items() if d < 0.15}
    up, prev = etf_up_days(cache)
    di = {d: k for k, d in enumerate(days)}

    # --- 指標: SOX、VIX、AI関連の業種のS&P500構成銘柄の等金額平均と、その日に−3%以上下げた銘柄の割合 ---
    def series(sym):
        g = load_prices(cache, sym)
        m = dict(zip(g["date"], g["c"]))
        out, last = [], None
        for d in days:
            last = m.get(d, last)
            out.append(last)
        return out
    sox, vix = series("^SOX"), series("^VIX")
    ai_syms = [s for s in data if ind.get(s) in AI]
    pos_ = {s: {d: k for k, d in enumerate(data[s]["date"])} for s in ai_syms}
    aidx, down3 = [1.0], [0.0]
    for n, d in enumerate(days[1:], 1):
        rs, dn = [], 0
        for s in ai_syms:
            k = pos_[s].get(d)
            if k is None or k < 1 or not is_member(members[s], d):
                continue
            r = data[s]["c"][k] / data[s]["c"][k - 1] - 1
            rs.append(r)
            dn += r <= -0.03
        aidx.append(aidx[-1] * (1 + (sum(rs) / len(rs) if rs else 0.0)))
        down3.append(dn / len(rs) if len(rs) >= 10 else 0.0)
    N = len(days)
    def chg(x, i, k):
        return x[i] / x[i - k] - 1 if i >= k and x[i] and x[i - k] else 0.0
    D = {"A": set(), "B": set(), "C": set(), "V": set(), "D": set()}
    sdd20 = {}   # SOXの直近20取引日の最高値（終値）からの下落率
    for i in range(25, N):
        d = days[i]
        if chg(aidx, i, 3) <= -0.06:
            D["A"].add(d)   # AI関連の等金額平均が3取引日で−6%以上
        if chg(sox, i, 3) <= -0.07:
            D["B"].add(d)   # SOXが3取引日で−7%以上
        if down3[i] >= 0.5:
            D["C"].add(d)   # AI関連の銘柄の半分以上がその日に−3%以上（一斉の急落の日）
        if vix[i] and (vix[i] >= 25 or chg(vix, i, 5) >= 0.40):
            D["V"].add(d)   # VIXが25以上、または5日で+40%以上
        sdd20[d] = sox[i] / max(x for x in sox[i - 19:i + 1] if x) - 1 if sox[i] else 0.0
        if sdd20[d] <= -0.07:
            D["D"].add(d)   # SOXが直近20取引日の最高値から−7%以上（じわじわ下げる形もとらえる）
    DN = {"A": "AI関連の等金額平均が3日で−6%以上", "B": "SOXが3日で−7%以上", "C": "AI関連の半分以上が同じ日に−3%以上", "V": "VIXが25以上か5日で+40%以上",
          "D": "SOXが直近20取引日の最高値から−7%以上（じわじわ下げる形も入る）"}

    def blocked(shock, how):
        """ショックの日から、底の確認ができた日まで（その日を含まない）新しい買いを止める日の集合"""
        out, on, low_i, t0 = set(), False, None, None
        for i in range(25, N):
            d = days[i]
            if d in shock:
                on, t0 = True, i
                if low_i is None:
                    low_i = i
            if on:
                if how == "sox10":   # SOXの終値が10日線より上
                    ok = sox[i] > sum(sox[i - 9:i + 1]) / 10 and d not in shock
                elif how == "rebound":   # AI関連の等金額平均が、ショックの後の一番安い終値から+5%
                    low_i = i if aidx[i] < aidx[low_i] else low_i
                    ok = aidx[i] / aidx[low_i] - 1 >= 0.05
                else:   # 10取引日たったら
                    ok = i - t0 >= 10
                if ok:
                    on, low_i = False, None
                else:
                    out.add(d)
        return out

    def build(shock=None, exit_mode=None, block=None, block_rules=("B", "C", "M", "V")):
        out = []
        for b in base:
            s = data[b["sym"]]
            d_in = s["date"][b["i0"]]
            if block is not None and b["rule"] in block_rules and prev(d_in) in block:
                continue
            floor = b["px"] * (1 - STOP)
            if b["rule"] != "B":
                for j in range(b["i0"], b["i1"]):
                    if s["l"][j] <= floor:
                        b = {**b, "i1": j, "xp": min(s["o"][j] if j > b["i0"] else b["px"], floor)}
                        break
            if exit_mode == "rel8":   # 保有ごとの判定: 買値から−8%以下かつSOXが20日の最高値から−5%以上下の日の翌朝に手じまう（テーマと一緒に下げている保有だけ）
                for j in range(b["i0"], b["i1"] - 1):
                    if s["c"][j] <= b["px"] * 0.92 and sdd20.get(s["date"][j], 0.0) <= -0.05:
                        b = {**b, "i1": j + 1, "xp": s["o"][j + 1]}
                        break
            elif shock is not None and exit_mode:
                for j in range(b["i0"], b["i1"] - 1):
                    if s["date"][j] not in shock:
                        continue
                    if exit_mode == "loser" and s["c"][j] >= b["px"]:
                        continue
                    if exit_mode == "tight":   # ショックの日から損切りを買値の7%下に引き上げる
                        f2 = b["px"] * 0.93
                        if s["c"][j] <= f2:
                            b = {**b, "i1": j + 1, "xp": s["o"][j + 1]}
                        else:
                            for k in range(j + 1, b["i1"]):
                                if s["l"][k] <= f2:
                                    b = {**b, "i1": k, "xp": min(s["o"][k], f2)}
                                    break
                        break
                    b = {**b, "i1": j + 1, "xp": s["o"][j + 1]}
                    break
            p = sim(b, half=xc.c1)
            t = {"sym": b["sym"], "in": d_in, "out": max(p), "path": p, "rule": b["rule"], "ret": p[max(p)] - 1,
                 "prio": (0 if ind.get(b["sym"]) in AI else 1, -(s["rs"][b["i0"] - 1] or 0) if os.environ.get("PRIO") == "rs" else s50(b))}
            if b["sym"] in HAS and prev(d_in) in up:
                fee = drag[b["sym"]] / 252
                e, pr, pv = 1 - COST, 1 - COST, {}
                for d in sorted(p):
                    e = max(0.0, e * (1 + 2 * (p[d] / pr - 1)) * (1 - fee))
                    pr = p[d]
                    pv[d] = e
                t["path"] = pv
            out.append(t)
        return out

    def port(trs, seed, lo, hi, taken=None):
        by_in = {}
        for t in trs:
            if lo <= t["in"] and t["out"] <= hi:
                by_in.setdefault(t["in"], []).append(t)
        rnd = random.Random(seed)
        cash, held, peak, mdd, eq = 1.0, [], 1.0, 0.0, 1.0
        dd = days[di[lo]:di[hi] + 1]
        for d in dd:
            still = []
            for h in held:
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                else:
                    still.append(h)
            held = still
            eq = cash + sum(h["size"] * h["v"] for h in held)
            for t in sorted(by_in.get(d, []), key=lambda t: (t["prio"], rnd.random())):
                if any(h["t"]["sym"] == t["sym"] for h in held):
                    continue
                if len(held) >= SLOTS:
                    break
                if sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                    continue
                size = min(eq / SLOTS, cash)
                if size <= 0:
                    break
                cash -= size
                if taken is not None:
                    taken.append(t)
                v0 = t["path"].get(d, 1.0)
                if t["out"] == d:
                    cash += size * v0
                    continue
                held.append({"t": t, "size": size, "v": v0})
            eq = cash + sum(h["size"] * h["v"] for h in held)
            peak = max(peak, eq)
            mdd = max(mdd, 1 - eq / peak)
        yrs = (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25
        return eq ** (1 / yrs) - 1, mdd, eq

    last3 = (dt.date.fromisoformat(days[-1]) - dt.timedelta(days=365 * 3)).isoformat()
    l3 = min(d for d in days if d >= last3)
    oct_lo = min(d for d in days if d >= "2026-09-01")
    is_hi = max(d for d in days if d <= cb.IS_END)
    oos_lo = min(d for d in days if d >= cb.OOS_START)
    yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    med = lambda xs: sorted(xs)[len(xs) // 2]
    forms = [("今のルール", None, None, None, None)]
    forms += [("P: 保有が買値から−8%かつSOXが20日の最高値から−5%の日に、その保有を翌朝に手じまう", "D", "rel8", None, None),
              ("P＋D: Pの手じまい＋SOXが10日線を上回るまで新しい買いを止める（Dの日から）", "D", "rel8", "sox10", None)]
    for k in ("A", "B", "C", "V", "D"):
        forms += [(f"{k}: 損の出ている保有を翌朝に手じまう", k, "loser", None, None),
                  (f"{k}: 全部の保有を翌朝に手じまう", k, "all", None, None),
                  (f"{k}: 損切りを買値の7%下に引き上げる", k, "tight", None, None),
                  (f"{k}: SOXが10日線を上回るまで新しい買いを止める", k, None, "sox10", None),
                  (f"{k}: AI関連が安値から+5%戻るまで新しい買いを止める", k, None, "rebound", None),
                  (f"{k}: 10取引日、新しい買いを止める", k, None, "days10", None),
                  (f"{k}: 損の出ている保有を手じまい＋SOXが10日線を上回るまで買いを止める", k, "loser", "sox10", None),
                  (f"{k}: 損切りを7%に引き上げ＋AI関連が+5%戻るまで買いを止める", k, "tight", "rebound", None)]
    L = []
    w = L.append
    tag = "（87銘柄に固定・後知恵あり）" if watch87 else ""
    w(f"---\ntype: backtest\ntitle: ショックを早く察知して手じまう・底を確かめてから買う{tag}\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage shock{' --watch87' if watch87 else ''}\n---\n")
    w(f"# 通常と違う急な下げ（ショック）を早く察知して、15%の損切りより前に手じまう形と、底を確かめるまで新しい買いを止める形{tag}\n")
    w("2026-10-16、ユーザーの指示「ショックなどの通常と違う下落をいち早く察知し、ルールの損切りに達する前に早く損切りして被害を少なくするルールを作って。"
      "こんな状態で買い判定はおかしい。もっと様子を見て底を確認すべき」。"
      "土台は今のルール（" + ("監視銘柄を今の87銘柄に固定" if watch87 else "後知恵なしの監視銘柄で、AI・半導体・データセンター関連の業種を先に買う")
      + "。4銘柄・1銘柄＝その日の資金÷4、同じ業種2銘柄まで、" + ("**同じ日の候補はRSの高い順**" if os.environ.get("PRIO") == "rs" else "50日線の傾きが小さい順") + "、案1、損切りは全部のルールで日中の逆指値15%）。"
      + ("**売買の数え方は直した形（--keep-open --overlap）**。" if bl.KEEP_OPEN and bl.OVERLAP else "売買の数え方は以前の形。")
      + "判定はその日の引けで行い、翌取引日の寄り付きで手じまう・その日の買いを止める。2015年〜（株価は2026-10-15まで）、片道0.1%込み。乱数50通り×2組の中央値。\n")
    w("ショックの判定（2015年〜でその状態だった日の割合と、2026年10月に出た日）:\n")
    for k, v in D.items():
        octd = sorted(d for d in v if d >= "2026-09-28")
        w(f"- {k}: {DN[k]}（{len(v) / N * 100:.1f}%の日）。2026-09-28以降: {('、'.join(octd)) or 'なし'}")
    w("")
    w("対応: 損の出ている保有を手じまう＝ショックの日の終値が買値より下の保有を翌朝の寄り付きで売る／全部の保有を手じまう／損切りを7%に引き上げる＝ショックの日から損切りを買値の7%下（日中の逆指値）にする。"
      "底の確認: ショックの日から、(a) SOXの終値が10日線を上回る、(b) AI関連の等金額平均が、ショックの後の一番安い終値から+5%戻る、(c) 10取引日たつ、のどれかまで、全部のルールの新しい買いを止める。\n")
    w("| 形 | 組 | 年率 | 含み損込みの最大下落率 | 2015〜2021年 | 2022年〜 | 直近3年 | 2026年9月〜（10/15まで） | 損で終わった（年） | 勝率 |")
    w("|---|---|---|---|---|---|---|---|---|---|")
    res = {}
    for nm, k, em, bh, _ in forms:
        trs = build(D[k] if (k and em != "rel8") else None, em, blocked(D[k], bh) if (k and bh) else None)
        for s0 in (5000, 7300):
            cg, mm, ii, oo, g3, go, nl, wr = [], [], [], [], [], [], [], []
            for q in range(50):
                tk = []
                g, m, _ = port(trs, s0 + q, days[0], days[-1], tk)
                cg.append(g); mm.append(m)
                ii.append(port(trs, s0 + q, days[0], is_hi)[0]); oo.append(port(trs, s0 + q, oos_lo, days[-1])[0])
                g3.append(port(trs, s0 + q, l3, days[-1])[0])
                go.append(port(trs, s0 + q, oct_lo, days[-1])[2] - 1)
                nl.append(sum(t["ret"] < 0 for t in tk)); wr.append(sum(t["ret"] > 0 for t in tk) / max(1, len(tk)))
            res[(nm, s0)] = (med(ii), med(oo))
            w(f"| {nm} | {'1組目' if s0 == 5000 else '2組目'} | {pct(med(cg))} | {pct(med(mm))} | {pct(med(ii))} | {pct(med(oo))} | {pct(med(g3))} | {pct(med(go))} | {med(nl) / yrs:.1f} | {med(wr) * 100:.0f}% |")
            print(nm, s0, file=sys.stderr)
    good = [nm for nm, *_ in forms[1:] if all(res[(nm, s)][0] > res[(forms[0][0], s)][0] and res[(nm, s)][1] > res[(forms[0][0], s)][1] for s in (5000, 7300))]
    w("\n両方の組で、2015〜2021年・2022年〜の両方とも今のルールを上回った形: " + ("、".join(good) or "なし") + "\n")
    w("- 「2026年9月〜」は、2026-09-01に空の4枠から始めて10/15までの資金の増減（今回の下げをどれだけ避けられたか）。")
    w("- 損で終わった・勝率は、4枠で実際に買えた売買を、売りの合図を含む株の損益で数えた（手じまいの損も損に入る）。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    fn = "ショックを早く察知して手じまう・底を確かめてから買う" + ("（87銘柄）" if watch87 else "") + os.environ.get("OUT_SUFFIX", "") + ".md"
    open(OUTDIR + fn, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def ddsize_stage(base, data, sim, days, ind, cache):
    """資金が最高値から大きく減ったら、戻るまで1銘柄の金額を小さくする形（2026-10-15 ユーザーの指示。運用を始めて2週間で資金が−20.5%）。
    今のルール（実際の運用に近い形・案1・日中の逆指値15%）が土台。下落率は毎日の時価（含み損込み）の最高値から"""
    import json
    from backtest_caps import THEME
    DC = {"Electrical Equipment & Parts", "Specialty Industrial Machinery", "Engineering & Construction", "Building Products & Equipment",
          "Utilities—Independent Power Producers", "REIT—Specialty"}
    AI = set(THEME) | DC
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {s for s, d in drag.items() if d < 0.15}
    up, prev = etf_up_days(cache)
    trs = []
    for b in base:
        s = data[b["sym"]]
        floor = b["px"] * (1 - STOP)
        if b["rule"] != "B":
            for j in range(b["i0"], b["i1"]):
                if s["l"][j] <= floor:
                    b = {**b, "i1": j, "xp": min(s["o"][j] if j > b["i0"] else b["px"], floor)}
                    break
        p = sim(b, half=xc.c1)
        t = {"sym": b["sym"], "in": s["date"][b["i0"]], "out": max(p), "path": p, "prio": (0 if ind.get(b["sym"]) in AI else 1, s50(b))}
        if b["sym"] in HAS and prev(t["in"]) in up:
            fee = drag[b["sym"]] / 252
            e, pr, pv = 1 - COST, 1 - COST, {}
            for d in sorted(p):
                e = max(0.0, e * (1 + 2 * (p[d] / pr - 1)) * (1 - fee))
                pr = p[d]
                pv[d] = e
            t["path"] = pv
        trs.append(t)
    by_in = {}
    for t in trs:
        by_in.setdefault(t["in"], []).append(t)
    di = {d: k for k, d in enumerate(days)}

    def port(seed, lo, hi, cut=None, back=None, mult=0.5):
        """cut: 最高値からの下落がこれ以上になったら1銘柄の金額を mult 倍にする。back: 下落がこれ未満に戻ったら元に戻す"""
        rnd = random.Random(seed)
        cash, held, peak, mdd, eq, small = 1.0, [], 1.0, 0.0, 1.0, False
        dd = days[di[lo]:di[hi] + 1]
        for d in dd:
            still = []
            for h in held:
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                else:
                    still.append(h)
            held = still
            eq = cash + sum(h["size"] * h["v"] for h in held)
            for t in sorted(by_in.get(d, []), key=lambda t: (t["prio"], rnd.random())):
                if not (lo <= t["in"] and t["out"] <= hi):
                    continue
                if any(h["t"]["sym"] == t["sym"] for h in held):
                    continue
                if len(held) >= SLOTS:
                    break
                if sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                    continue
                size = min(eq / SLOTS * (mult if small else 1.0), cash)
                if size <= 0:
                    break
                cash -= size
                v0 = t["path"].get(d, 1.0)
                if t["out"] == d:
                    cash += size * v0
                    continue
                held.append({"t": t, "size": size, "v": v0})
            eq = cash + sum(h["size"] * h["v"] for h in held)
            peak = max(peak, eq)
            ddn = 1 - eq / peak
            mdd = max(mdd, ddn)
            if cut is not None:
                if not small and ddn >= cut:
                    small = True
                elif small and ddn < back:
                    small = False
        yrs = (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25
        return eq ** (1 / yrs) - 1, mdd

    last3 = (dt.date.fromisoformat(days[-1]) - dt.timedelta(days=365 * 3)).isoformat()
    l3 = min(d for d in days if d >= last3)
    is_hi = max(d for d in days if d <= cb.IS_END)
    oos_lo = min(d for d in days if d >= cb.OOS_START)
    med = lambda xs: sorted(xs)[len(xs) // 2]
    forms = [("今のルール（いつも資金÷4）", None, None, 1.0),
             ("最高値から−20%で半分に、−10%まで戻ったら元に", 0.20, 0.10, 0.5),
             ("最高値から−20%で半分に、最高値に戻ったら元に", 0.20, 0.0001, 0.5),
             ("最高値から−15%で半分に、−5%まで戻ったら元に", 0.15, 0.05, 0.5),
             ("最高値から−10%で半分に、−5%まで戻ったら元に", 0.10, 0.05, 0.5),
             ("最高値から−20%で4分の3に、−10%まで戻ったら元に", 0.20, 0.10, 0.75)]
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 資金が減ったら1銘柄の金額を小さくする\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage ddsize\n---\n")
    w("# 資金が最高値から大きく減ったら、戻るまで1銘柄の金額を小さくする形\n")
    w("2026-10-15、運用を始めて8取引日で4銘柄すべてが損で終わり、資金が−20.5%になったのを受けて、ユーザーの指示で確かめた。"
      "今のルール（実際の運用に近い形: 後知恵なしの監視銘柄でAI・半導体・データセンター関連を先に買う、4銘柄、同じ業種2銘柄まで、50日線の傾きが小さい順、案1、損切りは全部のルールで日中の逆指値15%）"
      "で、1銘柄の金額（ふだんは資金÷4）だけを変える。下落率は毎日の時価（含み損込み）の最高値から。小さくしている間も4銘柄まで買う（使わない分は現金）。2015年〜、片道0.1%込み。乱数50通り×2組の中央値。\n")
    w("| 形 | 組 | 年率 | 含み損込みの最大下落率（中央値／最悪） | 2015〜2021年 | 2022年〜 | 直近3年 |")
    w("|---|---|---|---|---|---|---|")
    res = {}
    for nm, cut, back, mult in forms:
        for s0 in (5000, 7300):
            cg, mm, ii, oo, g3 = [], [], [], [], []
            for k in range(50):
                g, m = port(s0 + k, days[0], days[-1], cut, back, mult)
                cg.append(g); mm.append(m)
                ii.append(port(s0 + k, days[0], is_hi, cut, back, mult)[0]); oo.append(port(s0 + k, oos_lo, days[-1], cut, back, mult)[0])
                g3.append(port(s0 + k, l3, days[-1], cut, back, mult)[0])
            res[(nm, s0)] = (med(ii), med(oo))
            w(f"| {nm} | {'1組目' if s0 == 5000 else '2組目'} | {pct(med(cg))} | {pct(med(mm))}／{pct(max(mm))} | {pct(med(ii))} | {pct(med(oo))} | {pct(med(g3))} |")
            print(nm, s0, file=sys.stderr)
    good = [nm for nm, *_ in forms[1:] if all(res[(nm, s)][0] > res[(forms[0][0], s)][0] and res[(nm, s)][1] > res[(forms[0][0], s)][1] for s in (5000, 7300))]
    w("\n両方の組で、2015〜2021年・2022年〜の両方とも今のルールを上回った形: " + ("、".join(good) or "なし") + "\n")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(OUTDIR + "資金が減ったら1銘柄の金額を小さくする.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def crashstops_stage(base, data, sim, days, ind, cache, lo="2026-06-01", hi="2026-09-30", out="急落の期間の損切りの回数と続けての損切り.md", note=""):
    """今のルールで、テーマ全体の急落の期間（S2）と平常時の損切りの回数、損切りの後に買った売買がまた損切りになる割合、
    2026年6〜9月の売買の一覧（2026-10-14 ユーザーの指示「今のルールに置き換えて」）。
    今のルール: 実際の運用に近い形（後知恵なしの監視銘柄でAI・半導体・データセンター関連を先に買う）、4銘柄・1銘柄＝その日の資金÷4、
    同じ業種2銘柄まで、50日線の傾きが小さい順、案1、損切りは全部のルールで日中の逆指値15%"""
    import json
    from backtest_caps import THEME
    from backtest_lib import load_prices
    DC = {"Electrical Equipment & Parts", "Specialty Industrial Machinery", "Engineering & Construction", "Building Products & Equipment",
          "Utilities—Independent Power Producers", "REIT—Specialty"}
    AI = set(THEME) | DC
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    etf = {s: x.get("etf", "") for s, x in tab.items() if isinstance(x, dict) and "drag" in x and -x["drag"] < 0.15}
    up, prev = etf_up_days(cache)
    sox = load_prices(cache, "^SOX")
    S2 = {sox["date"][i] for i in range(60, len(sox["c"])) if sox["c"][i] / max(sox["c"][i - 59:i + 1]) - 1 <= -0.10}
    trs = []
    for b in base:
        s = data[b["sym"]]
        floor = b["px"] * (1 - STOP)
        stop = b["rule"] == "B" and b["xp"] <= floor * 1.0001
        if b["rule"] != "B":
            for j in range(b["i0"], b["i1"]):
                if s["l"][j] <= floor:
                    b = {**b, "i1": j, "xp": min(s["o"][j] if j > b["i0"] else b["px"], floor)}
                    stop = True
                    break
        p = sim(b, half=xc.c1)
        t = {"sym": b["sym"], "in": s["date"][b["i0"]], "out": max(p), "path": p, "rule": b["rule"], "stop": stop,
             "prio": (0 if ind.get(b["sym"]) in AI else 1, s50(b)), "ret": p[max(p)] - 1, "etf": ""}   # 株の損益（半分売り・かぶせ線・大陰線の売りと手数料を含む）
        if b["sym"] in etf and prev(t["in"]) in up:
            fee = drag[b["sym"]] / 252
            e, pr, pv = 1 - COST, 1 - COST, {}
            for d in sorted(p):
                e = max(0.0, e * (1 + 2 * (p[d] / pr - 1)) * (1 - fee))
                pr = p[d]
                pv[d] = e
            t["path"], t["etf"] = pv, etf[b["sym"]]
        trs.append(t)
    by_in = {}
    for t in trs:
        by_in.setdefault(t["in"], []).append(t)
    di = {d: k for k, d in enumerate(days)}

    def run(seed, log=None, curve=None):
        rnd = random.Random(seed)
        cash, held, taken, eq = 1.0, [], [], 1.0
        for d in days:
            still = []
            for h in held:
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                    if log is not None:
                        log.append(("売り", d, h["t"], h["size"] * (h["v"] - 1), eq))
                else:
                    still.append(h)
            held = still
            eq = cash + sum(h["size"] * h["v"] for h in held)
            for t in sorted(by_in.get(d, []), key=lambda t: (t["prio"], rnd.random())):
                if any(h["t"]["sym"] == t["sym"] for h in held):
                    continue
                if len(held) >= SLOTS:
                    break
                if sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                    continue
                size = min(eq / SLOTS, cash)
                if size <= 0:
                    break
                cash -= size
                taken.append(t)
                if log is not None:
                    log.append(("買い", d, t, size, eq))
                v0 = t["path"].get(d, 1.0)
                if t["out"] == d:
                    cash += size * v0
                    continue
                held.append({"t": t, "size": size, "v": v0})
            eq = cash + sum(h["size"] * h["v"] for h in held)
            if curve is not None:
                curve[d] = (eq, [h["t"]["sym"] + ("（" + h["t"]["etf"] + "）" if h["t"]["etf"] else "") for h in held])
        yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
        return eq ** (1 / yrs) - 1, taken

    med = lambda xs: sorted(xs)[len(xs) // 2]
    n_s2 = sum(1 for d in days if d in S2)
    n_no = len(days) - n_s2
    yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    KINDS = (("損で終わった売買（ルールの手じまいの損を含む。ユーザーの数え方の「損切り」）", lambda t: t["ret"] < 0),
             ("うち日中の逆指値15%の損切り", lambda t: t["stop"]))
    M = {k: {"s2": [], "no": [], "again": [], "base": [], "cl": [], "cls2": [], "yr": []} for k, _ in KINDS}
    runs = []
    for k in range(50):
        g, taken = run(5000 + k)
        runs.append((g, 5000 + k))
        for nm, f in KINDS:
            m = M[nm]
            bad = [t for t in taken if f(t)]
            ds_ = sorted(t["out"] for t in bad)
            m["yr"].append(len(bad) / yrs)
            m["s2"].append(sum(1 for d in ds_ if d in S2) / n_s2 * 21)
            m["no"].append(sum(1 for d in ds_ if d not in S2) / n_no * 21)
            after = [t for t in taken if any(0 < di[t["in"]] - di[x] <= 20 for x in ds_)]   # 損の後20取引日以内に買った売買
            m["again"].append(sum(1 for t in after if f(t)) / max(1, len(after)))
            m["base"].append(len(bad) / max(1, len(taken)))
            c2 = c2s = 0
            for i in range(1, len(ds_)):
                if di[ds_[i]] - di[ds_[i - 1]] <= 10:
                    c2 += 1
                    c2s += ds_[i] in S2
            m["cl"].append(c2)
            m["cls2"].append(c2s)
    seed = sorted(runs)[len(runs) // 2][1]
    log, curve = [], {}
    run(seed, log, curve)
    RN = {"B": "押し目（ボリンジャーIII）", "C": "急落の底", "M": "ミネルヴィニ", "V": "新高値V2"}
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 急落の期間の損切りの回数と続けての損切り\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage crashstops\n---\n")
    w("# テーマ全体の急落の期間の損切りの回数と、損切りの後に買った売買がまた損切りになる割合（今のルール）\n")
    w("2026-10-14、ユーザーの指示「7月の急落のときの損切りの回数を今のルールに置き換えて数え直して。途中で手じまいして損をしたのも損切りとして扱って」。"
      "今のルール: 実際の運用に近い形（後知恵なしの監視銘柄で、AI・半導体・データセンター関連の業種を先に買う）、4銘柄・1銘柄＝その日の資金÷4、同じ業種2銘柄まで、50日線の傾きが小さい順、"
      "案1（S&P500が20週線で上昇の局面の日だけ2倍ETF）、**損切りは全部のルールで日中の逆指値15%**（元の株の値段で判定）。2015年〜、片道0.1%込み。乱数50通りの中央値。"
      f"テーマ全体の急落の期間＝S2（SOXが直近60取引日の最高値から10%以上下）の日。2015年〜で {n_s2 / len(days) * 100:.0f}% の日。"
      "損で終わった＝元の株の買値より安く売った売買（2倍ETFで持った売買も、元の株の値段で判定）。\n")
    for nm, _ in KINDS:
        m = M[nm]
        w(f"## {nm}\n")
        w("| 期間 | 1か月（21取引日）あたり | 年に直すと |")
        w("|---|---|---|")
        w(f"| 全期間 | {med(m['yr']) / 12:.2f}回 | {med(m['yr']):.1f}回 |")
        w(f"| 平常時（S2でない日） | {med(m['no']):.2f}回 | {med(m['no']) * 12:.1f}回 |")
        w(f"| テーマ全体の急落の期間（S2の日） | **{med(m['s2']):.2f}回** | {med(m['s2']) * 12:.1f}回 |")
        w(f"| 倍率（S2÷平常時） | **{med(m['s2']) / max(1e-9, med(m['no'])):.1f}倍** | |\n")
        w(f"- 買った売買のうちの割合（全体）: {pct(med(m['base']))}")
        w(f"- その後20取引日以内に買った売買のうち、また同じ終わり方をした割合: **{pct(med(m['again']))}**")
        w(f"- 10取引日以内に2回続いたこと: 2015年〜で {med(m['cl'])} 回（年 {med(m['cl']) / yrs:.1f} 回）、そのうちS2の期間 {med(m['cls2'])} 回\n")
    w(f"## 3. {lo}〜{hi}の売買（乱数50通りのうち2015年〜の年率が中央値の1通り、{seed}）{note}\n")
    win = [d for d in days if lo <= d <= hi]
    e0 = curve[win[0]][0]
    pk = max((d for d in win if d <= "2026-07-31") if hi <= "2026-09-30" else win, key=lambda d: curve[d][0])
    tr = min((d for d in win if d >= pk), key=lambda d: curve[d][0])
    w(f"- 資金（{win[0]}＝100）: 一番高い日 {pk}（{curve[pk][0] / e0 * 100:.1f}）→ 一番低い日 {tr}（{curve[tr][0] / e0 * 100:.1f}、{(1 - curve[tr][0] / curve[pk][0]) * 100:.1f}%の下落）→ {win[-1]}（{curve[win[-1]][0] / e0 * 100:.1f}）\n")
    w("| 日付 | 売買 | 銘柄 | ルール | 2倍ETF | 買った日 | 売った日 | 株の損益 | 1枠の損益 | 売りの理由 | S2の日か |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    ns = nsell = 0
    for kind, d, t, x, eq in log:
        if not (lo <= d <= hi):
            continue
        r1 = t["path"][t["out"]] - 1
        why = "—"
        if kind == "売り":
            nsell += 1
            ns += t["ret"] < 0
            why = "**損切り（日中の逆指値15%）**" if t["stop"] else ("**損で手じまい**" if t["ret"] < 0 else "ルールの売り（利益）")
            if d == days[-1] and not t["stop"]:
                why = "（データの最終日。まだ持っている扱い）"
        w(f"| {d} | {kind} | {t['sym']} | {RN[t['rule']]} | {t['etf']} | {t['in']} | {t['out']} | {pct(t['ret'])} | {pct(r1)} | {why} | {'S2' if d in S2 else ''} |")
    w(f"\n期間中に売った {nsell} 件のうち、損で終わった（損切り）{ns} 件、そのうち日中の逆指値15% {sum(1 for k_, d_, t_, *_ in log if k_ == '売り' and lo <= d_ <= hi and t_['stop'])} 件。\n")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(OUTDIR + out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", seed, file=sys.stderr)


def themedrop_stage(base, data, sim, days, ind, members, cache):
    """テーマ全体の急落を検知したら、順張りを早めに手じまう・新しい買いを止める・逆張りだけ買う形（2026-10-14 ユーザーの指示）。
    土台は今のルール（実際の運用に近い形: 後知恵なしの監視銘柄でAI・半導体・データセンター関連を先に買う、案1、損切りは全部のルールで日中の逆指値15%）。
    テーマ全体の急落の判定（その日の引けで判定し、翌取引日から使う）:
      S1 SOX（フィラデルフィア半導体指数）が50日線より下、かつ直近10取引日で8%以上下げた
      S2 SOXが直近60取引日の最高値（終値）から10%以上下
      S3 AI・半導体・データセンター関連の業種のS&P500構成銘柄のうち50日線より上が40%未満、かつその等金額平均が50日線より下（毎朝のツールの「早めの警告」に近い形）
      S4 SOXが50日線より下（一番ゆるい）"""
    import json
    from backtest_caps import THEME
    from backtest_lib import is_member, load_prices
    DC = {"Electrical Equipment & Parts", "Specialty Industrial Machinery", "Engineering & Construction", "Building Products & Equipment",
          "Utilities—Independent Power Producers", "REIT—Specialty"}
    AI = set(THEME) | DC
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {s for s, d in drag.items() if d < 0.15}
    up, prev = etf_up_days(cache)

    # --- テーマ全体の急落の判定（日付の集合） ---
    sox = load_prices(cache, "^SOX")
    sc, sd = sox["c"], sox["date"]
    S = {"S1": set(), "S2": set(), "S3": set(), "S4": set()}
    for i in range(60, len(sc)):
        m50 = sum(sc[i - 49:i + 1]) / 50
        if sc[i] < m50:
            S["S4"].add(sd[i])
            if sc[i] / sc[i - 10] - 1 <= -0.08:
                S["S1"].add(sd[i])
        if sc[i] / max(sc[i - 59:i + 1]) - 1 <= -0.10:
            S["S2"].add(sd[i])
    ai_syms = [s for s in data if ind.get(s) in AI]
    pos_ = {s: {d: k for k, d in enumerate(data[s]["date"])} for s in ai_syms}
    idx_v, idx_d = [], []
    for d in days:
        n_up = n_all = 0
        rets = []
        for s in ai_syms:
            k = pos_[s].get(d)
            if k is None or k < 50 or not is_member(members[s], d):
                continue
            c = data[s]["c"]
            n_all += 1
            n_up += c[k] > sum(c[k - 49:k + 1]) / 50
            rets.append(c[k] / c[k - 1] - 1)
        idx_v.append((idx_v[-1] if idx_v else 1.0) * (1 + (sum(rets) / len(rets) if rets else 0.0)))
        idx_d.append(d)
        if len(idx_v) >= 50 and n_all >= 10:
            if n_up / n_all < 0.40 and idx_v[-1] < sum(idx_v[-50:]) / 50:
                S["S3"].add(d)
    di = {d: k for k, d in enumerate(days)}
    on_days = {k: sum(1 for d in days if d in v) / len(days) for k, v in S.items()}

    def build(sig=None, exit_rules=(), skip_rules=()):
        """sig: 判定の日の集合。exit_rules のルールの保有は、sig の日の翌日の寄り付きで手じまう。
        skip_rules のルールは、買う日の前の取引日が sig の日なら買わない"""
        out = []
        for b in base:
            s = data[b["sym"]]
            d_in = s["date"][b["i0"]]
            if sig is not None and b["rule"] in skip_rules and prev(d_in) in sig:
                continue
            floor = b["px"] * (1 - STOP)
            stop = b["rule"] == "B" and b["xp"] <= floor * 1.0001
            early = False
            if b["rule"] != "B":
                for j in range(b["i0"], b["i1"]):
                    if s["l"][j] <= floor:
                        b = {**b, "i1": j, "xp": min(s["o"][j] if j > b["i0"] else b["px"], floor)}
                        stop = True
                        break
            if sig is not None and b["rule"] in exit_rules:
                for j in range(b["i0"], b["i1"] - 1):
                    if s["date"][j] in sig:
                        b = {**b, "i1": j + 1, "xp": s["o"][j + 1]}
                        stop, early = False, True
                        break
            p = sim(b, half=xc.c1)
            t = {"sym": b["sym"], "in": d_in, "out": max(p), "path": p, "rule": b["rule"], "stop": stop, "early": early,
                 "prio": (0 if ind.get(b["sym"]) in AI else 1, s50(b)), "ret": p[max(p)] - 1}   # 株の損益（売りの合図・手数料を含む）
            if b["sym"] in HAS and prev(d_in) in up:
                fee = drag[b["sym"]] / 252
                e, pr, pv = 1 - COST, 1 - COST, {}
                for d in sorted(p):
                    e = max(0.0, e * (1 + 2 * (p[d] / pr - 1)) * (1 - fee))
                    pr = p[d]
                    pv[d] = e
                t["path"] = pv
            out.append(t)
        return out

    def port(trs, seed, lo, hi, taken=None):
        by_in = {}
        for t in trs:
            if lo <= t["in"] and t["out"] <= hi:
                by_in.setdefault(t["in"], []).append(t)
        rnd = random.Random(seed)
        cash, held, peak, mdd, eq = 1.0, [], 1.0, 0.0, 1.0
        dd = days[di[lo]:di[hi] + 1]
        for d in dd:
            still = []
            for h in held:
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                else:
                    still.append(h)
            held = still
            eq = cash + sum(h["size"] * h["v"] for h in held)
            for t in sorted(by_in.get(d, []), key=lambda t: (t["prio"], rnd.random())):
                if any(h["t"]["sym"] == t["sym"] for h in held):
                    continue
                if len(held) >= SLOTS:
                    break
                if sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                    continue
                size = min(eq / SLOTS, cash)
                if size <= 0:
                    break
                cash -= size
                if taken is not None:
                    taken.append(t)
                v0 = t["path"].get(d, 1.0)
                if t["out"] == d:
                    cash += size * v0
                    continue
                held.append({"t": t, "size": size, "v": v0})
            eq = cash + sum(h["size"] * h["v"] for h in held)
            peak = max(peak, eq)
            mdd = max(mdd, 1 - eq / peak)
        yrs = (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25
        return eq ** (1 / yrs) - 1, mdd

    last3 = (dt.date.fromisoformat(days[-1]) - dt.timedelta(days=365 * 3)).isoformat()
    l3 = min(d for d in days if d >= last3)
    is_hi = max(d for d in days if d <= cb.IS_END)
    oos_lo = min(d for d in days if d >= cb.OOS_START)
    yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    med = lambda xs: sorted(xs)[len(xs) // 2]
    TR, REV, ALL = ("M", "V"), ("B", "C"), ("B", "C", "M", "V")
    forms = [("今のルール", None, (), ())]
    for sg in ("S1", "S2", "S3", "S4"):
        forms += [(f"{sg}: 順張りの保有を早めに手じまう", sg, TR, ()),
                  (f"{sg}: 順張りの新しい買いを止める（逆張りは買う）", sg, (), TR),
                  (f"{sg}: 順張りを早めに手じまい、新しい買いも止める（逆張りだけ買う）", sg, TR, TR),
                  (f"{sg}: 全部の新しい買いを止める（様子見）", sg, (), ALL),
                  (f"{sg}: 全部の保有を手じまい、全部の新しい買いを止める（現金で待つ）", sg, ALL, ALL)]
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: テーマ全体の急落を検知して手じまう・買いを止める\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage themedrop\n---\n")
    w("# テーマ全体の急落を検知したら、順張りを早めに手じまう・新しい買いを止める・逆張りだけ買う\n")
    w("2026-10-14、ユーザーの指示「テーマ全体で急落を伴った場合、早めに手じまいして逆張りのエントリーをした方が勝率は上がらないか。流れを検知してルールに加えると年率は上がらないか。"
      "一部の銘柄ではなくテーマ全体が下がっているときは様子を見て入った方が良いと感じる」。"
      "土台は今のルール（実際の運用に近い形: 後知恵なしの監視銘柄で、AI・半導体・データセンター関連の業種を先に買う。4銘柄・1銘柄＝その日の資金÷4、同じ業種2銘柄まで、50日線の傾きが小さい順、"
      "案1〔S&P500が20週線で上昇の局面の日だけ2倍ETF〕、損切りは全部のルールで日中の逆指値15%）。2015年〜、片道0.1%込み。乱数50通り×2組の中央値。\n")
    w("テーマ全体の急落の判定（その日の引けで判定し、翌取引日の寄り付きで手じまう・その日の買いを止める）と、2015年〜でその状態だった日の割合:\n")
    w(f"- S1: SOX（半導体指数）が50日線より下、かつ直近10取引日で8%以上下げた（{on_days['S1'] * 100:.0f}%の日）")
    w(f"- S2: SOXが直近60取引日の最高値（終値）から10%以上下（{on_days['S2'] * 100:.0f}%）")
    w(f"- S3: AI・半導体・データセンター関連の業種のS&P500構成銘柄のうち50日線より上が40%未満、かつその等金額平均が50日線より下（毎朝のツールの「早めの警告」に近い形）（{on_days['S3'] * 100:.0f}%）")
    w(f"- S4: SOXが50日線より下（一番ゆるい）（{on_days['S4'] * 100:.0f}%）")
    w(f"- 10/14の引けの状態: " + "、".join(f"{k} {'あり' if days[-1] in v else 'なし'}" for k, v in S.items()) + f"（{days[-1]}）\n")
    w("| 形 | 組 | 年率 | 含み損込みの最大下落率 | 2015〜2021年 | 2022年〜 | 直近3年 | 買えた売買（年） | 勝率 | 損で終わった（年） | 15%の損切り（年） |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    res = {}
    for nm, sg, ex_r, sk_r in forms:
        trs = build(S[sg] if sg else None, ex_r, sk_r)
        for s0 in (5000, 7300):
            cg, mm, ii, oo, g3, nt, nw, nl, ns = [], [], [], [], [], [], [], [], []
            for k in range(50):
                tk = []
                g, m = port(trs, s0 + k, days[0], days[-1], tk)
                cg.append(g); mm.append(m)
                ii.append(port(trs, s0 + k, days[0], is_hi)[0]); oo.append(port(trs, s0 + k, oos_lo, days[-1])[0])
                g3.append(port(trs, s0 + k, l3, days[-1])[0])
                nt.append(len(tk)); nw.append(sum(t["ret"] > 0 for t in tk)); nl.append(sum(t["ret"] <= 0 for t in tk)); ns.append(sum(t["stop"] for t in tk))
            res[(nm, s0)] = (med(ii), med(oo))
            w(f"| {nm} | {'1組目' if s0 == 5000 else '2組目'} | {pct(med(cg))} | {pct(med(mm))} | {pct(med(ii))} | {pct(med(oo))} | {pct(med(g3))} | "
              f"{med(nt) / yrs:.1f} | {med(nw) / max(1, med(nt)) * 100:.0f}% | {med(nl) / yrs:.1f} | {med(ns) / yrs:.1f} |")
            print(nm, s0, file=sys.stderr)
    base_nm = forms[0][0]
    good = [nm for nm, *_ in forms[1:] if all(res[(nm, s)][0] > res[(base_nm, s)][0] and res[(nm, s)][1] > res[(base_nm, s)][1] for s in (5000, 7300))]
    w("\n両方の組で、2015〜2021年・2022年〜の両方とも今のルールを上回った形: " + ("、".join(good) or "なし") + "\n")
    w("- 勝率・損で終わった数・損切りの数は、4枠で実際に買えた売買の数え方（株の値段の損益。手じまいの損も「損で終わった」に入る）。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(OUTDIR + "テーマ全体の急落を検知して手じまう・買いを止める.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def stopfreq_stage(base, data, sim, days, ind, cache):
    """4枠の実際の運用で、日中の逆指値15%の損切りが年に何回起きるかと、運用を始めた直後に損切りが重なる確率（2026-10-14 ユーザーの指示）。
    今のルール: 実際の運用に近い形（後知恵なしの監視銘柄でAI・半導体・データセンター関連を先に買う）、案1、損切りは全部のルールで日中の逆指値15%"""
    import json
    from backtest_caps import THEME
    DC = {"Electrical Equipment & Parts", "Specialty Industrial Machinery", "Engineering & Construction", "Building Products & Equipment",
          "Utilities—Independent Power Producers", "REIT—Specialty"}
    AI = set(THEME) | DC
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {s for s, d in drag.items() if d < 0.15}
    up, prev = etf_up_days(cache)
    trs = []
    for b in base:
        s = data[b["sym"]]
        floor = b["px"] * (1 - STOP)
        stop = b["rule"] == "B" and b["xp"] <= floor * 1.0001
        if b["rule"] != "B":
            for j in range(b["i0"], b["i1"]):
                if s["l"][j] <= floor:
                    b = {**b, "i1": j, "xp": min(s["o"][j] if j > b["i0"] else b["px"], floor)}
                    stop = True
                    break
        p = sim(b, half=xc.c1)
        t = {"sym": b["sym"], "in": s["date"][b["i0"]], "out": max(p), "path": p, "rule": b["rule"], "stop": stop,
             "prio": (0 if ind.get(b["sym"]) in AI else 1, s50(b)), "etf": False}
        if b["sym"] in HAS and prev(t["in"]) in up:   # 案1
            fee = drag[b["sym"]] / 252
            e, pr, pv = 1 - COST, 1 - COST, {}
            for d in sorted(p):
                e = max(0.0, e * (1 + 2 * (p[d] / pr - 1)) * (1 - fee))
                pr = p[d]
                pv[d] = e
            t["path"], t["etf"] = pv, True
        trs.append(t)
    by_in = {}
    for t in trs:
        by_in.setdefault(t["in"], []).append(t)
    di = {d: k for k, d in enumerate(days)}

    def run(seed, lo, hi):
        """lo から空の4枠で始める。買った売買の一覧（買った順）と、日ごとの資金を返す"""
        rnd = random.Random(seed)
        cash, held, taken, curve = 1.0, [], [], {}
        for d in days[di[lo]:di[hi] + 1]:
            still = []
            for h in held:
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                else:
                    still.append(h)
            held = still
            eq = cash + sum(h["size"] * h["v"] for h in held)
            for t in sorted(by_in.get(d, []), key=lambda t: (t["prio"], rnd.random())):
                if any(h["t"]["sym"] == t["sym"] for h in held):
                    continue
                if len(held) >= SLOTS:
                    break
                if sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                    continue
                size = min(eq / SLOTS, cash)
                if size <= 0:
                    break
                cash -= size
                taken.append(t)
                v0 = t["path"].get(d, 1.0)
                if t["out"] == d:
                    cash += size * v0
                    continue
                held.append({"t": t, "size": size, "v": v0})
            curve[d] = cash + sum(h["size"] * h["v"] for h in held)
        return taken, curve

    yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    med = lambda xs: sorted(xs)[len(xs) // 2]
    RN = {"B": "押し目", "C": "急落の底", "M": "ミネルヴィニ", "V": "新高値V2"}
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 実際の4枠での損切りの回数と始めた直後の損\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage stopfreq\n---\n")
    w("# 実際の4枠の運用で、損切りは年に何回か。運用を始めた直後に損切りが重なる確率\n")
    w("2026-10-14、ユーザーの指摘「運用を始めてまもないのに、最初の売買で損切りになり、ほかの銘柄も損切り間近。確率の計算がおかしいのでは」を受けて確かめた。"
      "今のルール（実際の運用に近い形: 後知恵なしの監視銘柄で、AI・半導体・データセンター関連を先に買う。4銘柄・1銘柄＝その日の資金÷4、同じ業種2銘柄まで、50日線の傾きが小さい順、"
      "案1〔S&P500が20週線で上昇の局面の日だけ2倍ETF〕、損切りは全部のルールで日中の逆指値15%）。損切りは、日中に元の株の買値の15%下に届いて売った売買。"
      "2015年〜、片道0.1%込み。\n")
    # 1. 年あたりの回数（2015年〜を通しで、乱数50通り）
    tk, st, rs = [], [], {}
    for k in range(50):
        taken, _ = run(5000 + k, days[0], days[-1])
        tk.append(len(taken))
        st.append(sum(t["stop"] for t in taken))
        for t in taken:
            rs.setdefault(t["rule"], [0, 0])
            rs[t["rule"]][0] += 1
            rs[t["rule"]][1] += t["stop"]
    w("## 1. 4枠で実際に買えた売買と損切りの回数（2015年〜を通しで、乱数50通りの中央値）\n")
    w(f"- 買えた売買: 年 {med(tk) / yrs:.1f} 回、そのうち損切り: **年 {med(st) / yrs:.1f} 回**（買えた売買の {med(st) / med(tk) * 100:.0f}%）\n")
    w("| ルール | 買えた売買のうちの割合 | そのルールの損切りの割合 |")
    w("|---|---|---|")
    tot = sum(v[0] for v in rs.values())
    for r, (n, s_) in sorted(rs.items()):
        w(f"| {RN[r]} | {n / tot * 100:.0f}% | {s_ / n * 100:.0f}% |")
    # 2. 始めた直後（5取引日ごとに始める日をずらす）
    starts = [d for k, d in enumerate(days) if k % 5 == 0 and k + 130 < len(days)]
    first = {1: [], 2: [], 3: [], 4: []}
    r1m, r3m, worst = [], [], []
    for k, d in enumerate(starts):
        hi = days[min(len(days) - 1, di[d] + 130)]
        taken, curve = run(9000 + k, d, hi)
        f4 = taken[:4]
        if len(f4) < 4:
            continue
        ns = sum(t["stop"] for t in f4)
        for n in first:
            first[n].append(ns >= n)
        ds = sorted(curve)
        r1m.append(curve[ds[min(len(ds) - 1, 21)]] - 1)
        r3m.append(curve[ds[min(len(ds) - 1, 63)]] - 1)
        worst.append(min(curve[x] for x in ds[:64]) - 1)
    n = len(first[1])
    w(f"\n## 2. 運用を始めた直後（2015年〜、5取引日ごとに始める日をずらした {n} 通り。空の4枠から始める）\n")
    w("| 最初に買った4回の売買のうち | 起きた割合 |")
    w("|---|---|")
    for k_ in (1, 2, 3, 4):
        w(f"| 損切りが{k_}回以上 | {sum(first[k_]) / n * 100:.0f}% |")
    w("")
    w("| 始めてから | 資金がマイナスだった割合 | −10%以下だった割合 | 中央値 |")
    w("|---|---|---|---|")
    for lab, xs_ in (("1か月後（21取引日）", r1m), ("3か月後（63取引日）", r3m)):
        w(f"| {lab} | {sum(x < 0 for x in xs_) / len(xs_) * 100:.0f}% | {sum(x <= -0.10 for x in xs_) / len(xs_) * 100:.0f}% | {pct(med(xs_))} |")
    w(f"\n- 始めてから3か月の間に一番下がったところ（始めた日の資金に対して）: 中央値 {pct(med(worst))}、−10%以下まで下がった割合 {sum(x <= -0.10 for x in worst) / len(worst) * 100:.0f}%、−20%以下 {sum(x <= -0.20 for x in worst) / len(worst) * 100:.0f}%\n")
    w("- 損切りの回数は、日中の逆指値で売った売買だけを数えた（ルールの手じまい〔50日線割れなど〕で損で終わった売買は入らない）。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(OUTDIR + "実際の4枠での損切りの回数と始めた直後の損.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def stopcheck_stage(base, data, sim, port, days, cache):
    """損切りの判定の仕方（引け値か、日中の逆指値か）と幅（15%・10%）を比べる（2026-10-14 ユーザーの指示）。
    これまでのバックテストは、急落の底・ミネルヴィニ・新高値V2の損切りを「引け値が買値の15%下以下 → 翌日の寄り付きで売る」で計算していた
    （backtest_lib.gen_trades）。実際の運用は日中の逆指値（買値の15%下に届いたらその場で売る）。押し目は前から日中の逆指値"""
    import json
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {s for s, d in drag.items() if d < 0.15}
    def to2x(trs, reg=None):   # reg=(上昇の日, 前の取引日) なら案1（上昇の局面の日に買う売買だけ2倍ETF）
        out = []
        for t in trs:
            if t["sym"] not in HAS or (reg and reg[1](t["in"]) not in reg[0]):
                out.append(t)
                continue
            fee = drag[t["sym"]] / 252
            e, prev, pv = 1 - COST, 1 - COST, {}
            for d in sorted(t["path"]):
                g_ = t["path"][d]
                e = max(0.0, e * (1 + 2 * (g_ / prev - 1)) * (1 - fee))
                prev = g_
                pv[d] = e
            out.append({**t, "path": pv})
        return out

    def restop(b, pct, intraday):
        """買った日から元の売る日の前日までに、より早く損切りが出れば売る日と値段を差し替える（元の損切りより狭いか同じ幅だけ）"""
        s = data[b["sym"]]
        o, l, c = s["o"], s["l"], s["c"]
        floor = b["px"] * (1 - pct)
        for j in range(b["i0"], b["i1"]):
            if intraday and l[j] <= floor:
                return {**b, "i1": j, "xp": min(o[j] if j > b["i0"] else b["px"], floor)}
            if not intraday and c[j] <= floor and j + 1 <= b["i1"]:
                return {**b, "i1": j + 1, "xp": o[j + 1]}
        return b

    def make(spec):
        out = []
        for b in base:
            pct, intra = spec.get(b["rule"], (0.15, b["rule"] == "B"))
            b2 = b if (pct, intra) == (0.15, b["rule"] == "B") else restop(b, pct, intra)
            p = sim(b2, half=xc.c1)
            out.append({"sym": b2["sym"], "in": data[b2["sym"]]["date"][b2["i0"]], "out": max(p), "path": p,
                        "prio": s50(b2), "rule": b2["rule"], "w": 1.0, "ret": b2["xp"] / b2["px"] - 1, "pct": pct})
        return out

    reg = etf_up_days(cache)
    T15C, T15I, T10C, T10I = (0.15, False), (0.15, True), (0.10, False), (0.10, True)
    forms = [("今までのバックテスト（押し目は日中の逆指値15%、ほかは引け値で15%）", {}),
             ("実際の運用どおり（全部のルールで日中の逆指値15%）", {"C": T15I, "M": T15I, "V": T15I}),
             ("順張りだけ引け値で10%（ほかは今までどおり）", {"M": T10C, "V": T10C}),
             ("順張りだけ日中の逆指値10%（ほかは日中の逆指値15%）", {"C": T15I, "M": T10I, "V": T10I})]
    is_hi = max(d for d in days if d <= cb.IS_END)
    oos_lo = min(d for d in days if d >= cb.OOS_START)
    med = lambda xs: sorted(xs)[len(xs) // 2]
    yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 損切りの判定の仕方と幅\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage stopcheck\n---\n")
    w("# 損切りを引け値で判定するか日中の逆指値にするかと、順張りの損切りを10%にする形\n")
    w("2026-10-14、LITEが買って7取引日で損切り（日中の逆指値、930.48ドル）になり、ミネルヴィニのノートブックが「10%以内の損切りは絶対ルール」と答えたのを受けて、ユーザーの指示で確かめた。"
      "**これまでのバックテストは、急落の底・ミネルヴィニ・新高値V2の損切りを「引け値が買値の15%下以下になったら翌日の寄り付きで売る」で計算していた**（`backtest_lib.gen_trades`）。"
      "実際の運用は日中の逆指値（買値の15%下に届いたらその場で売る）で、押し目（ボリンジャーIII）だけが前から日中の逆指値で計算されていた。"
      "日中の逆指値は、届いた日に買値の15%下（寄り付きで下に窓を開けたら寄り付きの値段）で売る。損切りの後は枠が空き、次の合図を買う。"
      "土台は今のルール（4銘柄・1銘柄25%、同じ業種2銘柄まで、50日線の傾きが小さい順、2倍ETFがある銘柄は2倍ETF〔実測の目減り〕で**案1〔S&P500が20週線で上昇の局面の日に買うときだけ2倍ETF〕**。損切り・手じまいは元の株の値段で判定）。"
      "後知恵なしの監視銘柄、2015年〜、片道0.1%込み。乱数50通り×2組の中央値。\n")
    w("## 1. 資金全体\n")
    w("| 形 | 組 | 年率 | 含み損込みの最大下落率（中央値／最悪） | 確定した損益だけの最大下落率（中央値／最悪） | 2015〜2021年 | 2022年〜 |")
    w("|---|---|---|---|---|---|---|")
    res, per = {}, {}
    for nm, spec in forms:
        stock = make(spec)
        per[nm] = stock
        trs = to2x(stock, reg)   # 案1（2026-10-13 採用）
        for s0 in (5000, 7300):
            cg, mm, rm, ii, oo = [], [], [], [], []
            for k in range(50):
                rc = []
                g, m = port(trs, s0 + k, days[0], days[-1], rcurve=rc)
                pk, r = 0.0, 0.0
                for x in rc:
                    pk = max(pk, x)
                    r = max(r, 1 - x / pk)
                cg.append(g); mm.append(m); rm.append(r)
                ii.append(port(trs, s0 + k, days[0], is_hi)[0]); oo.append(port(trs, s0 + k, oos_lo, days[-1])[0])
            res[(nm, s0)] = (med(ii), med(oo))
            w(f"| {nm} | {'1組目' if s0 == 5000 else '2組目'} | {pct(med(cg))} | {pct(med(mm))}／{pct(max(mm))} | {pct(med(rm))}／{pct(max(rm))} | {pct(med(ii))} | {pct(med(oo))} |")
            print(nm, s0, file=sys.stderr)
    base_nm = forms[0][0]
    w("\n両方の組で、2015〜2021年・2022年〜の両方とも今までのバックテストを上回った形: " +
      ("、".join(nm for nm, _ in forms[1:] if all(res[(nm, s)][0] > res[(base_nm, s)][0] and res[(nm, s)][1] > res[(base_nm, s)][1] for s in (5000, 7300))) or "なし") + "\n")
    RN = {"B": "押し目", "C": "急落の底", "M": "ミネルヴィニ", "V": "新高値V2"}
    w("\n## 2. ルールごとの成績（全部の合図、株の値段で。枠に入らなかった合図も含む）\n")
    w("「損切り」は、損切りの幅以上の損（1回の損益が −幅＋1ポイント以下）で終わった売買。\n")
    w("| 形 | ルール | 合図の数 | 勝率 | 1回平均 | 損切りの数（年あたり） | 損切りの割合 |")
    w("|---|---|---|---|---|---|---|")
    for nm, _ in forms:
        for r in "CMV":
            xs = [t for t in per[nm] if t["rule"] == r]
            if not xs:
                continue
            st = [t for t in xs if t["ret"] <= -t["pct"] + 0.01]
            w(f"| {nm} | {RN[r]} | {len(xs)} | {sum(t['ret'] > 0 for t in xs) / len(xs) * 100:.0f}% | {pct(sum(t['ret'] for t in xs) / len(xs))} | {len(st)}（{len(st) / yrs:.1f}） | {len(st) / len(xs) * 100:.0f}% |")
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "損切りの判定の仕方と幅.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def replay_stage(base, data, build, ind, days, lo="2026-06-01", hi="2026-09-30"):
    """一斉の下げの期間（2026-06-22〜07-29の半導体の下げ）の売買を1件ずつ並べる（2026-10-13 ユーザーの指示）。
    今のルール（50日線の傾きが小さい順・2倍ETF込み・同じ業種2銘柄まで）、乱数50通りのうち2015年〜の年率が中央値の1通り"""
    import json
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    bmap = {(data[t["sym"]]["date"][t["i0"]], t["sym"], t["rule"]): t for t in base}
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    etf = {s: x.get("etf") or x.get("ticker") or "2倍ETF" for s, x in tab.items() if isinstance(x, dict) and "drag" in x and -x["drag"] < 0.15}
    stock = [{**t, "prio": s50(bmap[(t["in"], t["sym"], t["rule"])])} for t in build()]
    trs = []
    for t in stock:
        t = {**t, "stock_ret": t["path"][t["out"]] - 1}
        if t["sym"] in etf:
            fee = drag[t["sym"]] / 252
            e, prev, pv = 1 - COST, 1 - COST, {}
            for d in sorted(t["path"]):
                g_ = t["path"][d]
                e = max(0.0, e * (1 + 2 * (g_ / prev - 1)) * (1 - fee))
                prev = g_
                pv[d] = e
            t["path"] = pv
        trs.append(t)
    RN = {"B": "押し目（ボリンジャーIII）", "C": "急落の底", "M": "ミネルヴィニ", "V": "新高値V2"}

    def port(seed, log=None, curve=None):
        dd = days
        by_in = {}
        for t in trs:
            by_in.setdefault(t["in"], []).append(t)
        rnd = random.Random(seed)
        cash, held, eq = 1.0, [], 1.0
        for d in dd:
            still = []
            for h in held:
                v = h["t"]["path"].get(d)
                if v is not None:
                    h["v"] = v
                if h["t"]["out"] == d:
                    cash += h["size"] * h["v"]
                    if log is not None:
                        log.append(("売り", d, h["t"], h["size"] * (h["v"] - 1), eq))
                else:
                    still.append(h)
            held = still
            eq = cash + sum(h["size"] * h["v"] for h in held)
            for t in sorted(by_in.get(d, []), key=lambda t: (t["prio"], rnd.random())):
                if any(h["t"]["sym"] == t["sym"] for h in held):
                    continue
                if len(held) >= SLOTS:
                    break
                if sum(1 for h in held if ind.get(h["t"]["sym"]) == ind.get(t["sym"])) >= 2:
                    continue
                size = min(eq / SLOTS * t.get("w", 1.0), cash)
                if size <= 0:
                    break
                cash -= size
                if log is not None:
                    log.append(("買い", d, t, size, eq))
                v0 = t["path"].get(d, 1.0)
                if t["out"] == d:
                    cash += size * v0
                    continue
                held.append({"t": t, "size": size, "v": v0})
            eq = cash + sum(h["size"] * h["v"] for h in held)
            if curve is not None:
                curve[d] = (eq, [h["t"]["sym"] for h in held])
        yrs = (dt.date.fromisoformat(dd[-1]) - dt.date.fromisoformat(dd[0])).days / 365.25
        return eq ** (1 / yrs) - 1

    g = sorted((port(5000 + k), 5000 + k) for k in range(50))
    seed = g[len(g) // 2][1]
    log, curve = [], {}
    port(seed, log, curve)
    win = [d for d in days if lo <= d <= hi]
    e0 = curve[win[0]][0]
    pk_d = max((d for d in win if d <= "2026-07-31"), key=lambda d: curve[d][0])
    tr_d = min((d for d in win if d >= pk_d), key=lambda d: curve[d][0])
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 一斉の下げのときの売買（2026年6〜9月）\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage replay\n---\n")
    w("# 一斉の下げのとき、ツールは何を売り、何を買ったか（2026年6〜9月の再現）\n")
    w("2026-10-13、ユーザーの質問「一斉に下げたとき、すぐ損切りが始まり、また買ってもすぐ損切りする感じか」から確かめた。"
      "バックテストで一番大きい下落が出た2026-06-22〜07-29（半導体の一斉の下げ）の前後を、今のルール"
      "（4銘柄・1銘柄25%、同じ業種2銘柄まで、50日線の傾きが小さい順、2倍ETFがある銘柄は2倍ETF〔実測の目減り〕、損切り15%）で1件ずつ並べた。"
      f"後知恵なしの監視銘柄（全業種。実際の87銘柄とは違う）、片道0.1%込み。同じ日の候補の順番の乱数は、50通りのうち2015年〜の年率が中央値の1通り（{seed}、年率 {pct(g[len(g) // 2][0])}）。\n")
    w(f"## 1. 資金の動き（{win[0]} を100とする）\n")
    w(f"- この期間の一番高い日: {pk_d}（{curve[pk_d][0] / e0 * 100:.1f}）→ 一番低い日: {tr_d}（{curve[tr_d][0] / e0 * 100:.1f}、"
      f"{(1 - curve[tr_d][0] / curve[pk_d][0]) * 100:.1f}%の下落）→ {win[-1]}（{curve[win[-1]][0] / e0 * 100:.1f}）\n")
    w("| 週の最後の日 | 資金 | 持っている銘柄 |")
    w("|---|---|---|")
    for k, d in enumerate(win):
        if k + 1 == len(win) or dt.date.fromisoformat(win[k + 1]).isocalendar()[1] != dt.date.fromisoformat(d).isocalendar()[1]:
            w(f"| {d} | {curve[d][0] / e0 * 100:.1f} | {'・'.join(curve[d][1]) or '（なし）'} |")
    w("\n## 2. 売買の一覧（期間中に売った・買ったもの）\n")
    w("損益は1枠の損益（2倍ETFはETFの損益）。「資金比」は、その売買の損益を売った日の資金で割った値。売りの理由は、株の損益が−14%以下なら損切り、それ以外はルールの売り"
      "（順張りは50日線割れ・かぶせ線・半分売り、押し目は上部バンドの指値・大陰線、急落の底は5日線超え・大陰線）。\n")
    w("| 日付 | 売買 | 銘柄 | ルール | 2倍ETF | 買った日 | 売った日 | 株の損益 | 1枠の損益 | 資金比 | 売りの理由 |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    n_stop, n_sell, by_rule = 0, 0, {}
    for kind, d, t, x, eq in log:
        if not (lo <= d <= hi):
            continue
        r1 = t["path"][t["out"]] - 1
        if kind == "売り":
            n_sell += 1
            stop = t["stock_ret"] <= -0.14
            n_stop += stop
            by_rule.setdefault(t["rule"], []).append(r1)
            w(f"| {d} | 売り | {t['sym']} | {RN[t['rule']]} | {etf.get(t['sym'], '')} | {t['in']} | {t['out']} | {pct(t['stock_ret'])} | {pct(r1)} | {pct(x / eq)} | {'**損切り**' if stop else 'ルールの売り'} |")
        else:
            w(f"| {d} | 買い | {t['sym']} | {RN[t['rule']]} | {etf.get(t['sym'], '')} | {t['in']} | {t['out']} | {pct(t['stock_ret'])} | {pct(r1)} | — | — |")
    w(f"\n期間中に売った売買 {n_sell} 件、うち損切り {n_stop} 件。\n")
    w("| ルール | 売った件数 | 勝ち | 1回平均（1枠） |")
    w("|---|---|---|---|")
    for r, xs in sorted(by_rule.items()):
        w(f"| {RN[r]} | {len(xs)} | {sum(x > 0 for x in xs)} | {pct(sum(xs) / len(xs))} |")
    w("\n## 3. 出た合図の数（枠に入らなかったものも含む、月ごと）\n")
    w("| 月 | " + " | ".join(RN[r] for r in "BCMV") + " |")
    w("|---|---|---|---|---|")
    for m in sorted({d[:7] for d in win}):
        w(f"| {m} | " + " | ".join(str(sum(1 for t in trs if t["in"][:7] == m and t["rule"] == r)) for r in "BCMV") + " |")
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "一斉の下げのときの売買.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", seed, file=sys.stderr)


def halfadd_stage(base, data, build, port, days):
    """合図で半分買い、残りの半分は決めた日数のうちに決めた値段まで下がったら指値で買い足す（下がらなければ半分のまま）。
    2026-10-12 ユーザーの指示。手じまいは今と同じ（買い足した分も同じ日に売る）。今のルール（50日線の傾きが小さい順・2倍ETF込み）と比べる"""
    import json
    sma_ = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n
    def s50(b):
        c, j = data[b["sym"]]["c"], b["i0"] - 1
        return sma_(c, j, 50) / sma_(c, j - 20, 50) - 1 if j >= 70 else 0.0
    bmap = {(data[t["sym"]]["date"][t["i0"]], t["sym"], t["rule"]): t for t in base}
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {s: -x["drag"] for s, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {s for s, d in drag.items() if d < 0.15}
    def to2x(trs):
        out = []
        for t in trs:
            if t["sym"] not in HAS:
                out.append(t)
                continue
            fee = drag[t["sym"]] / 252
            e, prev, pv = 1 - COST, 1 - COST, {}
            for d in sorted(t["path"]):
                g_ = t["path"][d]
                e = max(0.0, e * (1 + 2 * (g_ / prev - 1)) * (1 - fee))
                prev = g_
                pv[d] = e
            out.append({**t, "path": pv})
        return out
    cur = [{**t, "prio": s50(bmap[(t["in"], t["sym"], t["rule"])])} for t in build()]
    TREND = ("M", "V")
    stats = {}

    def halfadd(trs, level, wait, rules, key):
        """level(b, s) → 指値の値段。買い足しは買った翌日から wait 取引日のうち、売る日の前日まで"""
        out, n_sig, n_add, rets = [], 0, 0, []
        for t in trs:
            if t["rule"] not in rules:
                out.append(t)
                continue
            b = bmap[(t["in"], t["sym"], t["rule"])]
            s = data[t["sym"]]
            lim = level(b, s)
            ds = s["date"]
            io = ds.index(t["out"])
            fill, fd = None, None
            for j in range(b["i0"] + 1, min(b["i0"] + wait, io - 1) + 1):
                if s["l"][j] <= lim:
                    fill, fd = min(s["o"][j], lim), ds[j]
                    break
            n_sig += 1
            p, mult = t["path"], None
            if fill:
                n_add += 1
                mult = b["px"] / fill * (1 - COST)   # 買い足した分は、買った分の値動きを買値の比で引き伸ばしたもの
            pv = {}
            for d in sorted(p):
                pv[d] = 0.5 * p[d] + (0.5 * p[d] * mult if mult and d >= fd else 0.5)
            rets.append(pv[t["out"]] - 1)
            out.append({**t, "path": pv})
        stats[key] = (n_sig, n_add, sum(rets) / max(1, len(rets)))
        return out

    pct_lv = lambda x: (lambda b, s: b["px"] * (1 - x))
    ma20 = lambda b, s: sma_(s["c"], b["i0"] - 1, 20)
    forms = [("今のルール（合図で全部買う）", None),
             ("順張り: 半分＋買値の3%下に指値（10日）", (pct_lv(0.03), 10, TREND)),
             ("順張り: 半分＋買値の5%下に指値（10日）", (pct_lv(0.05), 10, TREND)),
             ("順張り: 半分＋買値の5%下に指値（20日）", (pct_lv(0.05), 20, TREND)),
             ("順張り: 半分＋買値の8%下に指値（20日）", (pct_lv(0.08), 20, TREND)),
             ("順張り: 半分＋合図の日の20日線に指値（10日）", (ma20, 10, TREND)),
             ("順張り: 半分＋合図の日の20日線に指値（20日）", (ma20, 20, TREND)),
             ("全部のルール: 半分＋買値の5%下に指値（10日）", (pct_lv(0.05), 10, ("B", "C", "M", "V")))]
    is_hi = max(d for d in days if d <= cb.IS_END)
    oos_lo = min(d for d in days if d >= cb.OOS_START)
    med = lambda xs: sorted(xs)[len(xs) // 2]
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 半分は合図で買い残りは下がったら買い足す\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage halfadd\n---\n")
    w("# 合図で半分買い、残りの半分は下がったら買い足す（下がらなければ半分のまま）\n")
    w("2026-10-12、ユーザーの質問「買った後に半分以上の売買で下がると分かっているなら、最適なルールは作れないか」から確かめた。"
      "今は合図で1枠（資金の25%）を全部買う。比べる形は、合図で半分（12.5%）を買い、残りの半分はその枠に取っておき、買った翌日から決めた日数のうちに"
      "日中の安値が決めた値段に届いたら指値で買い足す（寄り付きで下に窓を開けたら寄り付きの値段）。届かなければ半分のまま持つ。"
      "手じまい・損切り・半分売りは今と同じ（買い足した分も同じ日に同じ割合で売る。損切りは最初の買値で判定）。買い足しは売る日の前日まで。"
      "土台は今のルール（4銘柄・1銘柄25%、同じ業種2銘柄まで、50日線の傾きが小さい順、2倍ETFがある銘柄は2倍ETF〔実測の目減り〕）。"
      "後知恵なしの監視銘柄、2015年〜、片道0.1%込み。乱数50通り×2組の中央値。\n")
    w("| 形 | 組 | 年率 | 含み損込みの最大下落率（中央値／最悪） | 確定した損益だけの最大下落率（中央値／最悪） | 2015〜2021年 | 2022年〜 |")
    w("|---|---|---|---|---|---|---|")
    res = {}
    for nm, spec in forms:
        trs = to2x(cur if spec is None else halfadd(cur, *spec, nm))
        for s0 in (5000, 7300):
            cg, mm, rm, ii, oo = [], [], [], [], []
            for k in range(50):
                rc = []
                g, m = port(trs, s0 + k, days[0], days[-1], rcurve=rc)
                pk, r = 0.0, 0.0
                for x in rc:
                    pk = max(pk, x)
                    r = max(r, 1 - x / pk)
                cg.append(g); mm.append(m); rm.append(r)
                ii.append(port(trs, s0 + k, days[0], is_hi)[0]); oo.append(port(trs, s0 + k, oos_lo, days[-1])[0])
            res[(nm, s0)] = (med(ii), med(oo))
            w(f"| {nm} | {'1組目' if s0 == 5000 else '2組目'} | {pct(med(cg))} | {pct(med(mm))}／{pct(max(mm))} | {pct(med(rm))}／{pct(max(rm))} | {pct(med(ii))} | {pct(med(oo))} |")
            print(nm, s0, file=sys.stderr)
    base_nm = forms[0][0]
    w("\n両方の組で、2015〜2021年・2022年〜の両方とも今のルールを上回った形: " +
      ("、".join(nm for nm, _ in forms[1:] if all(res[(nm, s)][0] > res[(base_nm, s)][0] and res[(nm, s)][1] > res[(base_nm, s)][1] for s in (5000, 7300))) or "なし") + "\n")
    w("\n## 買い足しが入った割合（全部の合図、株の値段で）\n")
    w("| 形 | 対象の合図 | 買い足した合図（割合） | 1枠あたりの1回平均（株） |")
    w("|---|---|---|---|")
    c_tr = [t for t in cur if t["rule"] in TREND]
    w(f"| 今のルール（順張り） | {len(c_tr)} | — | {pct(sum(t['path'][t['out']] - 1 for t in c_tr) / len(c_tr))} |")
    for nm, (n, a_, r_) in stats.items():
        w(f"| {nm} | {n} | {a_}（{a_ / n * 100:.0f}%） | {pct(r_)} |")
    w("\n- 1枠あたりの1回平均は、1枠（資金の25%）に対する損益。半分のまま終わった売買は、使わなかった半分を0%として数える。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "半分は合図で買い残りは下がったら買い足す.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def slope2_stage(base, data, build, port, ev, screen_and_confirm, days):
    """傾きの小さい順に買う形の確かめ（年ごと・2倍ETF込み）と、ルールごとに向きを変える形・似た案（2026-10-09 ユーザーの指示）"""
    import json
    import math
    med = lambda xs: sorted(xs)[len(xs) // 2]
    sma = lambda c, j, n: sum(c[j - n + 1:j + 1]) / n if j >= n - 1 else None
    rsis = {}

    def feat(t, kind):
        s, j = data[t["sym"]], t["i0"] - 1
        c = s["c"]
        if kind == "s50":
            return sma(c, j, 50) / sma(c, j - 20, 50) - 1 if j >= 70 else 0.0
        if kind == "s20":
            return sma(c, j, 20) / sma(c, j - 10, 20) - 1 if j >= 30 else 0.0
        if kind == "dev20":
            return c[j] / sma(c, j, 20) - 1 if j >= 20 else 0.0
        if kind == "r5":
            return c[j] / c[j - 5] - 1 if j >= 5 else 0.0
        if kind == "rsi14":
            if t["sym"] not in rsis:
                rsis[t["sym"]] = rsi_wilder(c, 14)
            v = rsis[t["sym"]][j]
            return v if v is not None else 50.0
    cache = {}

    def f(t, kind):
        k = (id(t), kind)
        if k not in cache:
            cache[k] = feat(t, kind)
        return cache[k]
    bmap = {(data[t["sym"]]["date"][t["i0"]], t["sym"], t["rule"]): t for t in base}
    REV = ("B", "C")

    def with_prio(trs, key):
        return [{**t, "prio": key(bmap[(t["in"], t["sym"], t["rule"])])} for t in trs]
    is_hi = max(d for d in days if d <= cb.IS_END)
    mid = {}
    for k in ("V", "M", "B", "C"):
        xs = [f(t, "s50") for t in base if t["rule"] == k and data[t["sym"]]["date"][t["i0"]] <= is_hi]
        mid[k] = med(xs) if xs else 0.0
    forms = [
        ("今のルール（同じ日の候補はランダムな順）", lambda: build()),
        ("① 50日線の傾きが小さい順", lambda: with_prio(build(), lambda b: f(b, "s50"))),
        ("② 20日線の傾きが小さい順", lambda: with_prio(build(), lambda b: f(b, "s20"))),
        ("③ 押し目・急落の底を先に（その中はランダム）、順張りは後", lambda: with_prio(build(), lambda b: 0 if b["rule"] in REV else 1)),
        ("④ 押し目・急落の底を先に50日線の傾きが小さい順、順張りは後に傾きが大きい順",
         lambda: with_prio(build(), lambda b: (0, f(b, "s50")) if b["rule"] in REV else (1, -f(b, "s50")))),
        ("⑤ 順張りを先に50日線の傾きが大きい順、押し目・急落の底は後に傾きが小さい順",
         lambda: with_prio(build(), lambda b: (1, f(b, "s50")) if b["rule"] in REV else (0, -f(b, "s50")))),
        ("⑥ 選ぶ: 順張りは50日線の傾きが大きい半分、押し目・急落の底は小さい半分だけ買う",
         lambda: build(drop=lambda b: (f(b, "s50") < mid[b["rule"]]) if b["rule"] not in REV else (f(b, "s50") >= mid[b["rule"]]))),
        ("⑦ 20日線からの乖離が小さい順（20日線より下に離れているほど先）", lambda: with_prio(build(), lambda b: f(b, "dev20"))),
        ("⑧ 直近5日の値動きが小さい順（5日で大きく下げたほど先）", lambda: with_prio(build(), lambda b: f(b, "r5"))),
        ("⑨ RSI(14)が低い順", lambda: with_prio(build(), lambda b: f(b, "rsi14"))),
    ]
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 傾きの小さい順に買う形の確かめと似た案\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage slope2\n---\n")
    w("# 傾きの小さい順に買う形の確かめ（年ごと・2倍ETF込み）と、似た案\n")
    w("2026-10-09、`傾きの大きさで選ぶ・優先する.md` で「同じ日の候補を傾きの小さい順に買う」が確かだったのを受けて、ユーザーの指示で確かめた。"
      "③は、効いているのが「傾き」なのか「逆張りの候補を先に買うこと」なのかを分けるための比べる形。後知恵なしの監視銘柄、2015年〜、4銘柄・1銘柄25%、片道0.1%込み。\n")
    w("## 1. 株だけで比べる\n")
    screen_and_confirm("候補の順番（株だけ）", forms[1:], w)
    # 2倍ETF込み（今の運用: 目減りが年15%未満の2倍ETFがある銘柄は2倍ETF）
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {u: -x["drag"] for u, x in tab.items() if isinstance(x, dict) and "drag" in x}
    HAS = {u for u, d in drag.items() if d < 0.15}

    def to2x(trs):
        out = []
        for t in trs:
            if t["sym"] not in HAS:
                out.append(t)
                continue
            fee = drag[t["sym"]] / 252
            e, prev, pv = 1 - COST, 1 - COST, {}
            for d in sorted(t["path"]):
                g_ = t["path"][d]
                e = max(0.0, e * (1 + 2 * (g_ / prev - 1)) * (1 - fee))
                prev = g_
                pv[d] = e
            out.append({**t, "path": pv})
        return out
    w(f"\n## 2. 2倍ETF込み（今の運用。目減りが年15%未満の2倍ETFがある{len(HAS)}銘柄は2倍ETF）\n")
    pick = [forms[0], forms[1], forms[2], forms[3], forms[4]]
    w("2倍ETF込みの今のルールと比べる（乱数50通り×2組の中央値。比べる元が株だけの表とは違うので、ふるいは使わない）。\n")
    w("| 形 | 1組目 年率 | 最大下落率 | 設計 | 確認 | 2組目 年率 | 最大下落率 | 設計 | 確認 |")
    w("|---|---|---|---|---|---|---|---|---|")
    for nm, fn in pick:
        trs = to2x(fn())
        e1, e2 = ev(trs, CONF1), ev(trs, CONF2)
        w(f"| {nm}（2倍ETF込み） | {pct(e1['all'])} | {pct(e1['mdd'])} | {pct(e1['is'])} | {pct(e1['oos'])} | {pct(e2['all'])} | {pct(e2['mdd'])} | {pct(e2['is'])} | {pct(e2['oos'])} |")
    # 年ごと（乱数50通りの中央値）
    w("\n## 3. 年ごとの成績（株だけ・乱数50通りの中央値）\n")
    yrs = sorted({d[:4] for d in days})
    rows = {}
    for nm, fn in pick:
        trs = fn()
        per = {y: [] for y in yrs}
        for k in range(50):
            curve = []
            port(trs, 5000 + k, days[0], days[-1], curve=curve)
            ends = {}
            for d, e in zip(days, curve):
                ends[d[:4]] = e
            prev = 1.0
            for y in yrs:
                if y in ends:
                    per[y].append(ends[y] / prev - 1)
                    prev = ends[y]
        rows[nm] = {y: med(v) for y, v in per.items() if v}
    w("| 年 | " + " | ".join(nm.split("（")[0] for nm, _ in pick) + " |")
    w("|---" * (len(pick) + 1) + "|")
    for y in yrs:
        w(f"| {y} | " + " | ".join(pct(rows[nm].get(y), 0) if rows[nm].get(y) is not None else "—" for nm, _ in pick) + " |")
    base_nm = pick[0][0]
    for nm, _ in pick[1:]:
        win = sum(1 for y in yrs if rows[nm].get(y) is not None and rows[base_nm].get(y) is not None and rows[nm][y] > rows[base_nm][y])
        w(f"\n- {nm.split('（')[0]}: 今のルールより良かった年 {win} / {len(yrs)}")
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "傾きの小さい順に買う形の確かめと似た案.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def slope_stage(cur_tr, base, data, build, screen_and_confirm, is_hi):
    """傾き（角度）の大きさで合図を選ぶ・優先するか（2026-10-09 ユーザーの指示「傾きの角度が大きいほど値動きが大きい。うまく使って年率を上げられないか」）。
    傾きは合図の日（買う前の日）の値。選ぶ境目は、ルールごとに設計期間（2015〜2021年）の合図の中央値（確認期間の値は使わない）"""
    import math

    def sma(c, j, n):
        return sum(c[j - n + 1:j + 1]) / n if j >= n - 1 else None

    def reg(c, j, n=60):   # 直近n日の終値（対数）の回帰直線の傾き（年率）
        if j < n:
            return None
        ys = [math.log(x) for x in c[j - n + 1:j + 1]]
        xm, ym = (n - 1) / 2, sum(ys) / n
        b = sum((k - xm) * (y - ym) for k, y in enumerate(ys)) / sum((k - xm) ** 2 for k in range(n))
        return b * 252

    def bbup(c, j):
        def up(k):
            m = sma(c, k, 20)
            return m + 2 * (sum((x - m) ** 2 for x in c[k - 19:k + 1]) / 20) ** 0.5
        return up(j) / up(j - 5) - 1 if j >= 25 else None

    fns = {
        "50日線の傾き（20日前からの上昇率）": lambda c, j: (sma(c, j, 50) / sma(c, j - 20, 50) - 1) if j >= 70 else None,
        "20日線の傾き（10日前からの上昇率）": lambda c, j: (sma(c, j, 20) / sma(c, j - 10, 20) - 1) if j >= 30 else None,
        "ボリンジャーの上のバンドの傾き（5日前からの上昇率）": bbup,
        "トレンドライン（直近60日の回帰直線）の角度": reg,
    }
    names = {"V": "新高値V2", "M": "ミネルヴィニ", "B": "押し目", "C": "急落の底"}
    key = {(t["sym"], data[t["sym"]]["date"][t["i0"]], t["rule"]): t for t in base}
    val = {}
    for nm, f in fns.items():
        for t in base:
            val[(nm, id(t))] = f(data[t["sym"]]["c"], t["i0"] - 1)
    med = {}
    for nm in fns:
        for k in names:
            xs = sorted(v for t in base if t["rule"] == k and data[t["sym"]]["date"][t["i0"]] <= is_hi
                        for v in [val[(nm, id(t))]] if v is not None)
            med[(nm, k)] = xs[len(xs) // 2] if xs else 0.0
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 傾きの大きさで選ぶ・優先する\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage slope\n---\n")
    w("# 傾き（角度）の大きさで合図を選ぶ・優先する\n")
    w("2026-10-09、ユーザーの質問「トレンドライン・ローソク足・ボリンジャーバンドなどの傾きの角度が大きいほど値動きが大きく動く。うまく使って年率を上げられないか」から確かめた。"
      "傾きは合図の日（買う前の日）の値。「大きい半分」「小さい半分」の境目は、ルールごとに設計期間（2015〜2021年）の合図の中央値。"
      "後知恵なしの監視銘柄、2015年〜、今の売りのルール、4銘柄・1銘柄25%、株だけ、片道0.1%込み。\n")
    w("## 1. 傾きの大きさ別の1回ごとの成績（全部の合図）\n")
    avg = lambda xs: pct(sum(xs) / len(xs), 2) if xs else "—"
    for nm in fns:
        w(f"### {nm}\n")
        w("| ルール | 傾きが小さい半分: 回数・勝率・1回平均 | 傾きが大きい半分: 回数・勝率・1回平均 | 一番大きい20%: 1回平均 |")
        w("|---|---|---|---|")
        for k in ("V", "M", "B", "C"):
            lo, hi, rows = [], [], []
            for t in cur_tr:
                if t["rule"] != k:
                    continue
                b = key[(t["sym"], t["in"], t["rule"])]
                v = val[(nm, id(b))]
                if v is None:
                    continue
                r = t["path"][t["out"]] - 1
                rows.append((v, r))
                (hi if v >= med[(nm, k)] else lo).append(r)
            rows.sort()
            top = [r for _, r in rows[len(rows) * 4 // 5:]]
            f_ = lambda xs: f"{len(xs)}・{pct(sum(1 for x in xs if x > 0) / len(xs), 0)}・{avg(xs)}" if xs else "—"
            w(f"| {names[k]} | {f_(lo)} | {f_(hi)} | {avg(top)} |")
        w("")
    w("## 2. 資金全体（今の買い方と比べる）\n")
    items = []
    for nm in fns:
        get = lambda t, nm=nm: val.get((nm, id(t)))
        items.append((f"{nm}が大きい半分だけ買う",
                      (lambda nm=nm, get=get: build(drop=lambda t: get(t) is None or get(t) < med[(nm, t["rule"])]))))
        items.append((f"{nm}が小さい半分だけ買う",
                      (lambda nm=nm, get=get: build(drop=lambda t: get(t) is None or get(t) >= med[(nm, t["rule"])]))))

        def pr(sign, nm=nm, get=get):
            out = build()
            bmap = {(data[t["sym"]]["date"][t["i0"]], t["sym"], t["rule"]): t for t in base}
            res = []
            for t in out:
                v = get(bmap[(t["in"], t["sym"], t["rule"])])
                res.append({**t, "prio": sign * (v if v is not None else 0.0)})
            return res
        items.append((f"同じ日の候補を、{nm}が大きい順に買う", (lambda pr=pr: pr(-1))))
        items.append((f"同じ日の候補を、{nm}が小さい順に買う", (lambda pr=pr: pr(1))))
    screen_and_confirm("傾きの大きさで選ぶ・優先する", items, w)
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "傾きの大きさで選ぶ・優先する.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def prio_stage(build, screen_and_confirm):
    """同じ日の候補を、ルールの期待値（1回平均）の高い順に買うか、ミネルヴィニを外すか（2026-10-09 ユーザーの指示。9/29は売りの改善前のルールで確かめた）"""
    ev_rank = {"V": 0, "C": 1, "B": 2, "M": 3}   # ルールごとの成績.md の1回平均の順（V 2.08%・C 2.07%・B 1.51%・M 0.07%）

    def ranked(trs):
        return [{**t, "prio": ev_rank[t["rule"]]} for t in trs]

    def rev(trs):   # 比べるため、逆の順（期待値の低い順）も
        return [{**t, "prio": 3 - ev_rank[t["rule"]]} for t in trs]
    items = [("同じ日の候補を、ルールの期待値の高い順に買う（新高値V2→急落の底→押し目→ミネルヴィニ）", lambda: ranked(build())),
             ("（比べるため）期待値の低い順に買う（ミネルヴィニ→押し目→急落の底→新高値V2）", lambda: rev(build())),
             ("ミネルヴィニを外す", lambda: build(drop=lambda t: t["rule"] == "M")),
             ("ミネルヴィニを外し、期待値の高い順に買う", lambda: ranked(build(drop=lambda t: t["rule"] == "M")))]
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 期待値の高いルールを優先する・ミネルヴィニを外す（今のルール）\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage prio\n---\n")
    w("# 期待値の高いルールを優先する・ミネルヴィニを外す（今のルールでのやり直し）\n")
    w("2026-10-09、ユーザーの質問「期待値が高い銘柄を優先的に買えば成績が良くなるのでは」から、今のルール（売りの改善後）で確かめ直した。"
      "今のルールの比べる元は、同じ日の候補をランダムな順に買う形（乱数で何通りも試す）。9/29に売りの改善前のルールで試したときは、どの順でも差はランダムの幅の中だった（`ミネルヴィニを外す確認と優先順位.md`）。"
      "後知恵なしの監視銘柄、2015年〜、4銘柄・1銘柄25%、株だけ、片道0.1%込み。\n")
    screen_and_confirm("候補の優先順位とミネルヴィニ", items, w)
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "期待値の高いルールを優先する・ミネルヴィニを外す.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def recover_stage(cur_tr):
    """買った後に買値を下回った売買が、何日後に買値まで戻ったか（2026-10-08 ユーザーの質問「下がった後、大体何日後に上がっているか」）"""
    names = {"V": "新高値V2", "M": "ミネルヴィニ", "B": "押し目（ボリンジャーIII）", "C": "急落の底"}
    med = lambda xs: sorted(xs)[len(xs) // 2] if xs else None
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 下がった後に買値まで戻るまでの日数\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage recover\n---\n")
    w("# 買った後に下がった売買は、何日後に買値まで戻ったか\n")
    w("後知恵なしの監視銘柄、2015年〜、今の売りのルール、片道0.1%込み。ルールの全部の合図の1回ごと。日数は取引日（土日・祝日を除く。20取引日≒1か月）。"
      "「下がった」＝保有中の引け値が一度でも買値の97%以下（-3%以下）になった売買。「戻った」＝その後、売る前に引け値が買値以上に戻った。\n")
    w("| ルール | 合図の数 | -3%以下に下がった | そのうち売る前に買値まで戻った | 戻るまでの日数（中央値／4分の3が戻るまで） | 戻らずに売った（その平均の損益） | 一番下がるまでの日数（中央値） |")
    w("|---|---|---|---|---|---|---|")
    for k in ("V", "M", "B", "C"):
        ts = [t for t in cur_tr if t["rule"] == k]
        dip, rec_days, norec, bottom = 0, [], [], []
        for t in ts:
            ds = sorted(d for d in t["path"] if d <= t["out"])
            v = [t["path"][d] for d in ds]
            first = next((i for i, x in enumerate(v) if x <= 0.97), None)
            if first is None:
                continue
            dip += 1
            bottom.append(min(range(len(v)), key=lambda i: v[i]))
            back = next((i for i in range(first + 1, len(v) - 1) if v[i] >= 1.0), None)
            if back is None:
                norec.append(v[-1] - 1)
            else:
                rec_days.append(back - first)
        q3 = sorted(rec_days)[len(rec_days) * 3 // 4] if rec_days else None
        w(f"| {names[k]} | {len(ts)} | {dip}（{pct(dip / len(ts), 0)}） | {len(rec_days)}（{pct(len(rec_days) / dip, 0) if dip else '—'}） | "
          f"{med(rec_days)}日／{q3}日 | {len(norec)}（{pct(sum(norec) / len(norec), 1) if norec else '—'}） | {med(bottom)}日 |")
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "下がった後に買値まで戻るまでの日数.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def pullback_stage(cur_tr, base, data, build, screen_and_confirm, rec, idx):
    """新高値V2の合図の後、すぐ買わずに、ピボット（抜けた高値）近くまで下がるのを待って指値で買うか（2026-10-08 ユーザーの指示）。
    指値は合図の翌日から毎晩置き直し、待つ日数のうちに届かなければ見送る。手じまいは今と同じ（引けで50日線割れ・引けで買値の15%下→翌日の寄り付き、かぶせ線・半分売り）"""
    def trig(t):
        s, j = data[t["sym"]], t["i0"] - 1
        return max(max(s["c"][max(0, j - 20):j]), max(s["h"][max(0, j - 500):j]))

    def wait_trades(above, days):
        out, info = [], {"signals": 0, "filled": 0, "miss": []}
        vb = [t for t in base if t["rule"] == "V"]
        cur = {(t["sym"], t["in"]): t for t in cur_tr if t["rule"] == "V"}
        for t in vb:
            s, sym = data[t["sym"]], t["sym"]
            o, l, c, n = s["o"], s["l"], s["c"], len(s["c"])
            lim = trig(t) * (1 + above)
            info["signals"] += 1
            k = next((k for k in range(t["i0"], min(n - 1, t["i0"] + days)) if l[k] <= lim), None)
            if k is None:
                ct = cur.get((sym, s["date"][t["i0"]]))
                if ct:
                    info["miss"].append(ct["path"][ct["out"]] - 1)
                continue
            px = min(o[k], lim)
            floor, j = px * (1 - STOP), None
            for jj in range(k, n - 1):
                if c[jj] <= floor or (s["ma50"][jj] is not None and c[jj] < s["ma50"][jj]):
                    j = jj
                    break
            if j is None:
                continue
            info["filled"] += 1
            out.append({**rec(sym, k, j + 1, px, o[j + 1], "V"), "pb": True})   # 待って買った売買（drop で今の買い方の分だけ外すための印）
        return out, info

    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 新高値V2で下がるのを待って買う\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage pullback\n---\n")
    w("# 新高値V2の合図の後、ピボット近くまで下がるのを待って買う\n")
    w("2026-10-08、ユーザーの質問「損で終わる方が多い（下がる）なら、下がった時に買った方が効率が良いのでは」から確かめた。"
      "今は合図の翌日の寄り付き（または逆指値）で買う。比べる形は、合図の後、ピボット（直前20日の最高値（終値）と直前2年の最高値の高い方）"
      "の近くに指値の買いを置き、決めた日数のうちに届いたら買い、届かなければ見送る。手じまいは今と同じ。後知恵なしの監視銘柄、2015年〜、片道0.1%込み。\n")
    combos = [(0.0, 10), (0.0, 20), (0.02, 10), (0.02, 20), (0.05, 10)]
    w("## 1. 1回ごとの成績（新高値V2の全部の合図）\n")
    r0 = [t["path"][t["out"]] - 1 for t in cur_tr if t["rule"] == "V"]
    avg = lambda xs: pct(sum(xs) / len(xs), 2) if xs else "—"
    w(f"今の買い方（合図の翌日に買う）: {len(r0)}回、勝率 {pct(sum(1 for x in r0 if x > 0) / len(r0), 0)}、1回平均 {avg(r0)}\n")
    w("| 待つ形 | 買えた回数（合図に対する割合） | 勝率 | 1回平均 | 買えなかった合図を今の買い方で買った場合の1回平均 |")
    w("|---|---|---|---|---|")
    items = []
    for above, days in combos:
        tr, info = wait_trades(above, days)
        lab = f"ピボット{'+' + str(int(above * 100)) + '%' if above else ''}まで下がったら買う（{days}日待つ）"
        built = build(drop=lambda t: t["rule"] == "V" and not t.get("pb"), add=tr)
        rr = [t["path"][t["out"]] - 1 for t in built if t["rule"] == "V"]
        w(f"| {lab} | {len(rr)}（{pct(len(rr) / info['signals'], 0)}） | {pct(sum(1 for x in rr if x > 0) / len(rr), 0) if rr else '—'} | {avg(rr)} | {avg(info['miss'])}（{len(info['miss'])}回） |")
        items.append((lab, (lambda tr=tr: build(drop=lambda t: t["rule"] == "V" and not t.get("pb"), add=tr))))
    w("")
    w("## 2. 資金全体（今の買い方と比べる）\n")
    screen_and_confirm("新高値V2で下がるのを待って買う", items, w)
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "新高値V2で下がるのを待って買う.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def exits_stage(cur_tr):
    """ルールごとに、損で終わった売買のうち損切り（買値の15%下）まで行った回数と割合（2026-10-08 ユーザーの質問）"""
    names = {"V": "新高値V2", "M": "ミネルヴィニ（ベースの上抜け）", "B": "押し目（ボリンジャーIII）", "C": "急落の底"}
    yrs = 11.7
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 損切りまで行った回数\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage exits\n---\n")
    w("# 損切り（買値の15%下）まで行った回数と、損で終わった売買の内訳\n")
    w("後知恵なしの監視銘柄、2015年〜（約11.7年）、今の売りのルール、片道0.1%込み。ルールの全部の合図の1回ごと（資金の枠に入らなかった合図も含む）。"
      "1回の損益が-14%以下を「損切りまで行った」とした（損切り15%に、手数料と、損切り前に半分売った分のずれを見込んだ近似。窓を開けて15%より大きく下げた回も入る）。\n")
    w("| ルール | 合図の数 | 勝ち | 損で終わった | 0〜-5% | -5〜-10% | -10〜-14% | **損切りまで（-14%以下）** | 損切りの割合（全部の売買に対して） | 損の合計のうち損切りの分 |")
    w("|---|---|---|---|---|---|---|---|---|---|")
    for k in ("V", "M", "B", "C"):
        r = [t["path"][t["out"]] - 1 for t in cur_tr if t["rule"] == k]
        if not r:
            continue
        lose = [x for x in r if x <= 0]
        b1 = sum(1 for x in lose if x > -0.05)
        b2 = sum(1 for x in lose if -0.10 < x <= -0.05)
        b3 = sum(1 for x in lose if -0.14 < x <= -0.10)
        st = [x for x in lose if x <= -0.14]
        w(f"| {names[k]} | {len(r)}（年{len(r) / yrs:.0f}回） | {len(r) - len(lose)}（{pct((len(r) - len(lose)) / len(r), 0)}） | {len(lose)}（{pct(len(lose) / len(r), 0)}） | "
          f"{b1} | {b2} | {b3} | **{len(st)}（年{len(st) / yrs:.1f}回）** | {pct(len(st) / len(r), 0)} | {pct(sum(st) / sum(lose), 0) if lose else '—'} |")
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "損切りまで行った回数.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def pivot_stage(cur_tr, base, data, build, screen_and_confirm):
    """新高値V2で、ピボット（直前20日の最高値（終値）と直前2年の最高値の高い方）から離れすぎた買いを見送るか
    （2026-10-05 ミネルヴィニがHPEを「ピボット67.10から+3.3%の高値追い（第10章）」で【様子見】にしたため。ユーザーの指示）"""
    def trig(t):
        s, j = data[t["sym"]], t["i0"] - 1
        return max(max(s["c"][max(0, j - 20):j]), max(s["h"][max(0, j - 500):j]))
    vb = [t for t in base if t["rule"] == "V"]
    key = {(t["sym"], data[t["sym"]]["date"][t["i0"]]): t for t in vb}
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 新高値V2でピボットから離れた買いを見送るか\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage pivot\n---\n")
    w("# 新高値V2で、ピボットから離れすぎた買いを見送るか\n")
    w("2026-10-05、ミネルヴィニがHPE（新高値V2、10/2の終値69.33）を「ピボット67.10から+3.3%の高値追い（第10章）」で【様子見】にした。"
      "前日（10/4）の同じデータでは【買い】だった。ルールにこの見送りを入れた方が良いかを確かめた。"
      "ピボット＝直前20日の最高値（終値）と直前2年の最高値（高値）の高い方（毎朝のツールの逆指値の価格と同じ）。後知恵なしの監視銘柄、2015年〜、今の売りのルール、片道0.1%込み。\n")
    w("## 1. ピボットからの離れ具合ごとの成績（新高値V2の全部の合図、1回ごと）\n")
    for basis, f in (("合図の日の終値", lambda t, b: data[t["sym"]]["c"][b["i0"] - 1]), ("買った値段（翌日の寄り付き）", lambda t, b: b["px"])):
        w(f"### {basis}がピボットから何%上か\n")
        w("| 離れ具合 | 回数 | 勝率 | 1回平均 | 設計／確認の1回平均 |")
        w("|---|---|---|---|---|")
        bins = (("+1%未満", -1, 0.01), ("+1〜2%", 0.01, 0.02), ("+2〜3%", 0.02, 0.03), ("+3〜5%", 0.03, 0.05), ("+5%以上", 0.05, 9))
        for lab, lo, hi in bins:
            g = []
            for t in cur_tr:
                if t["rule"] != "V":
                    continue
                b = key[(t["sym"], t["in"])]
                x = f(t, b) / trig(b) - 1
                if lo <= x < hi:
                    g.append(t)
            if not g:
                continue
            r = [t["path"][t["out"]] - 1 for t in g]
            de = [t["path"][t["out"]] - 1 for t in g if t["in"] <= cb.IS_END]
            co = [t["path"][t["out"]] - 1 for t in g if t["in"] >= cb.OOS_START]
            avg = lambda xs: pct(sum(xs) / len(xs), 2) if xs else "—"
            w(f"| {lab} | {len(g)} | {pct(sum(1 for x in r if x > 0) / len(r), 0)} | {avg(r)} | {avg(de)}／{avg(co)} |")
        w("")
    w("## 2. 見送りをルールに入れて、資金全体で試す（今のルールと比べる）\n")
    items = []
    for lim in (0.03, 0.05):
        items.append((f"合図の日の終値がピボット+{lim * 100:.0f}%を超えたら見送り",
                      (lambda lim=lim: build(drop=lambda t: t["rule"] == "V" and data[t["sym"]]["c"][t["i0"] - 1] > trig(t) * (1 + lim)))))
        items.append((f"翌日の寄り付きがピボット+{lim * 100:.0f}%を超えたら見送り",
                      (lambda lim=lim: build(drop=lambda t: t["rule"] == "V" and t["px"] > trig(t) * (1 + lim)))))
    screen_and_confirm("新高値V2で、ピボットから離れた買いを見送る", items, w)
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "新高値V2でピボットから離れた買いを見送るか.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def rsi_wilder(c, n):
    """終値の列からワイルダーのRSI(n)を作る（moomooの既定はRSI 6/12/24）"""
    out = [None] * len(c)
    if len(c) <= n:
        return out
    g = [max(c[k] - c[k - 1], 0) for k in range(1, len(c))]
    d = [max(c[k - 1] - c[k], 0) for k in range(1, len(c))]
    ag, ad = sum(g[:n]) / n, sum(d[:n]) / n
    for k in range(n, len(c)):
        if k > n:
            ag = (ag * (n - 1) + g[k - 1]) / n
            ad = (ad * (n - 1) + d[k - 1]) / n
        out[k] = 100.0 if ad == 0 else 100 - 100 / (1 + ag / ad)
    return out


def rsi_stage(cur_tr, base, data, build, ev, CUR, screen_and_confirm, TREND, REV):
    """買う前の日（合図の日）のRSIが80を超えていた売買は、成績が悪いのか（2026-10-04 ユーザーの質問。HPEのRSI(6)が81.6）"""
    for sym in {t["sym"] for t in base}:
        s = data[sym]
        for n in (6, 14):
            if f"rsi{n}" not in s:
                s[f"rsi{n}"] = rsi_wilder(s["c"], n)
    key = {(t["sym"], data[t["sym"]]["date"][t["i0"]], t["rule"]): t for t in base}
    names = {"B": "押し目", "C": "急落の底", "M": "ミネルヴィニ", "V": "新高値V2"}
    is_hi, oos_lo = cb.IS_END, cb.OOS_START

    def rsi_at(t, n):
        b = key[(t["sym"], t["in"], t["rule"])]
        return data[t["sym"]][f"rsi{n}"][b["i0"] - 1]

    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 買う日のRSIが80を超えていたとき\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage rsi\n---\n")
    w("# 買う日のRSIが80を超えていたとき（過熱して見える日に買った成績）\n")
    w("2026-10-04、HPE（新高値V2で【買い】、合図の日のRSI(6) 81.6）について、ユーザーから「RSIが80を超えていて、すぐ下がりそう。バックテストでは下がってもまた上がる方が多いのか」と質問があり、確かめた。")
    w("RSIは合図の日（買う前の日）の終値で計算（ワイルダー方式。moomooの既定のRSI 6/12/24と同じ計算）。後知恵なしの監視銘柄、2015年〜、今の売りのルール、片道0.1%込み。\n")
    for n in (6, 14):
        w(f"## 1. ルールごと・RSI({n})の高さ別の成績（全部の合図、1回ごと）\n")
        w("| ルール | RSI | 回数 | 勝率 | 1回平均 | 設計／確認の1回平均 | 途中で買値から5%以上下げた割合 | そのうち最後は勝った割合 |")
        w("|---|---|---|---|---|---|---|---|")
        for k in ("V", "M", "B", "C"):
            ts = [t for t in cur_tr if t["rule"] == k and rsi_at(t, n) is not None]
            for lab, f in ((f"{n}: 70未満", lambda x: x < 70), ("70〜80", lambda x: 70 <= x < 80), ("80以上", lambda x: x >= 80)):
                g = [t for t in ts if f(rsi_at(t, n))]
                if not g:
                    continue
                r = [t["path"][t["out"]] - 1 for t in g]
                de = [t["path"][t["out"]] - 1 for t in g if t["in"] <= is_hi]
                co = [t["path"][t["out"]] - 1 for t in g if t["in"] >= oos_lo]
                dip = [t for t in g if min(t["path"].values()) <= 0.95]
                dip_win = [t for t in dip if t["path"][t["out"]] > 1]
                avg = lambda xs: pct(sum(xs) / len(xs), 2) if xs else "—"
                w(f"| {names[k]} | {lab.split(': ')[-1]} | {len(g)} | {pct(sum(1 for x in r if x > 0) / len(r), 0)} | {avg(r)} | {avg(de)}／{avg(co)} | "
                  f"{pct(len(dip) / len(g), 0)} | {pct(len(dip_win) / len(dip), 0) if dip else '—'} |")
        w("")
    w("「途中で買値から5%以上下げた」は、保有中の終値ベースの値（半分売った後は残りの分も含めた資金の値）が、一度でも買値の95%以下になった売買。\n")
    w("## 2. RSIが80以上の日は買わない、を資金全体で試す（今のルールと比べる）\n")
    items = []
    for n in (6, 14):
        for rl, lab in ((TREND, "順張り（ミネルヴィニ・新高値V2）"), (TREND + REV, "全部のルール")):
            items.append((f"{lab}で、合図の日のRSI({n})が80以上なら買わない",
                          (lambda n=n, rl=rl: build(drop=lambda t: t["rule"] in rl and data[t["sym"]][f"rsi{n}"][t["i0"] - 1] is not None
                                                     and data[t["sym"]][f"rsi{n}"][t["i0"] - 1] >= 80))))
    screen_and_confirm("RSIが80以上なら買わない", items, w)
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    os.makedirs(OUTDIR, exist_ok=True)
    open(OUTDIR + "買う日のRSIが80を超えていたとき.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def rule_stats(trs, days, port, ev, CUR, seeds, is_hi, oos_lo):
    """今のルール（売りの改善後）で、ルールごとの成績を出す。毎朝のレポートの「過去の成績」の列に使う（`新分析ツール/ルールの成績.json`）"""
    import json
    yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    names = {"B": "押し目（ボリンジャーIII）", "C": "急落の底", "M": "ミネルヴィニ（ベースの上抜け）", "V": "新高値V2"}
    out, L = {}, []
    w = L.append
    w(f"---\ntype: backtest\ntitle: ルールごとの成績（今のルール）\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage stats\n---\n")
    w("# ルールごとの成績（売りの改善後の今のルール）\n")
    w("後知恵なしの監視銘柄、2015年〜。今の売りのルール（押し目の指値売り・押し目と急落の底の大陰線、順張りのかぶせ線・半分売り、損切り15%）で計算した、"
      "全部の合図の1回ごとの成績（枠に入らなかった合図も含む）。片道0.1%込み。「設計／確認」は 2015〜2021年／2022年〜 に買った合図の1回平均。\n")
    w("| 順位 | ルール | 合図の数（年あたり） | 勝率 | 1回平均 | PF（利益÷損失） | 1回平均 設計／確認 | 保有日数（中央値） |")
    w("|---|---|---|---|---|---|---|---|")
    rows = []
    for k, nm in names.items():
        ts = [t for t in trs if t["rule"] == k]
        rets = [t["path"][t["out"]] - 1 for t in ts]
        win = [x for x in rets if x > 0]
        loss = [-x for x in rets if x <= 0]
        des = [t["path"][t["out"]] - 1 for t in ts if t["in"] <= is_hi]
        con = [t["path"][t["out"]] - 1 for t in ts if t["in"] >= oos_lo]
        hold = sorted((dt.date.fromisoformat(t["out"]) - dt.date.fromisoformat(t["in"])).days for t in ts)
        r = {"name": nm, "n_per_year": round(len(ts) / yrs, 1), "win": round(len(win) / len(rets), 3), "avg": round(sum(rets) / len(rets), 4),
             "pf": round(sum(win) / sum(loss), 2) if loss else None, "avg_design": round(sum(des) / len(des), 4) if des else None,
             "avg_confirm": round(sum(con) / len(con), 4) if con else None, "hold_days": hold[len(hold) // 2]}
        rows.append((k, r))
    rows.sort(key=lambda x: -x[1]["avg"])
    for rank, (k, r) in enumerate(rows, 1):
        r["rank"] = rank
        out[k] = r
        w(f"| {rank} | {r['name']} | {r['n_per_year']} | {pct(r['win'], 0)} | {pct(r['avg'], 2)} | {r['pf']} | "
          f"{pct(r['avg_design'], 2)}／{pct(r['avg_confirm'], 2)} | {r['hold_days']}日 |")
    c = CUR[seeds]
    w(f"\n資金全体（4銘柄・25%、乱数50通りの中央値）: 年率 {pct(c['all'])}、最大下落率 {pct(c['mdd'])}、設計期間 {pct(c['is'])}、確認期間 {pct(c['oos'])}\n")
    w("順位は1回平均（1回の売買で平均いくら増えるか）の順。勝率だけでは、勝つと大きいルール（新高値V2など）を低く見てしまうため。")
    w("保有日数は暦日。最大下落率は、期間全体（2015年〜）で資金全体が直前の最高値から一番下がった割合。")
    w("\n- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    out["_meta"] = {"updated": str(dt.date.today()), "source": "新分析ツール/バックテスト結果/ルールごとの成績.md",
                    "cagr": round(c["all"], 4), "mdd": round(c["mdd"], 4)}
    open("新分析ツール/ルールの成績.json", "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    open(OUTDIR + "ルールごとの成績.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し: 新分析ツール/ルールの成績.json・ルールごとの成績.md", file=sys.stderr)


def robust(stage, data, base, build, port, ev, CUR, CONF, days, is_hi, oos_lo, sim, TREND, REV, safe):
    """Geminiの指摘に応える頑健さの確認（2026-10-03）: 1 取引コスト 2 モンテカルロ 3 年ごと・ウォークフォワード 4 生存者バイアス ／ earn: 5 決算"""
    import json
    import math
    g = globals()
    L = []
    w = L.append
    years = sorted({d[:4] for d in days})
    yrs_all = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    S0, NS = CONF
    if stage == "earn":
        return earnings_stage(data, base, build, ev, CUR, CONF, safe)

    def curves(trs):
        out = []
        for k in range(NS):
            c = []
            port(trs, S0 + k, days[0], days[-1], curve=c)
            out.append(c)
        return out

    def yearly(cs):
        di = {d: k for k, d in enumerate(days)}
        res = {}
        for y in years:
            ks = [di[d] for d in days if d[:4] == y]
            vals = sorted(c[ks[-1]] / (c[ks[0] - 1] if ks[0] > 0 else 1.0) - 1 for c in cs)
            res[y] = (vals[len(vals) // 2], vals[0], vals[-1])
        return res

    w(f"---\ntype: backtest\ntitle: 頑健さの確認（コスト・モンテカルロ・年ごと・生存者バイアス）\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage robust\n---\n")
    w("# 頑健さの確認（Geminiの第三者検証の指摘に応える）\n")
    w("Gemini ディープリサーチの検証（2026-10-03）で勧められた追加の検証。土台は今のルール（2026-10-02 時点）。乱数50通り。\n")

    # ---- 1. 取引コスト ----
    w("## 1. 取引コスト（片道）を上げたらどうなるか\n")
    w("| 片道のコスト | 年率 | 最大下落率 | 設計期間 | 確認期間 |")
    w("|---|---|---|---|---|")
    old = g["COST"]
    be = None
    try:
        for c_ in (0.001, 0.002, 0.003, 0.005, 0.0075, 0.01, 0.015):
            g["COST"] = c_
            e = ev(build(), CONF)
            w(f"| {c_ * 100:.2f}% | {pct(e['all'])} | {pct(e['mdd'])} | {pct(e['is'])} | {pct(e['oos'])} |")
            if be is None and e["is"] <= 0:
                be = c_
            print("コスト", c_, file=sys.stderr)
    finally:
        g["COST"] = old
    w(f"\n設計期間（2015〜2021年）の年率が0以下になる片道コスト: {'1.5%でもプラス' if be is None else f'{be * 100:.2f}%'}。"
      "片道0.1%は、手数料0〜0.05%＋値段のずれ（スリッページ）を見込んだ仮定。\n")

    # ---- 2. モンテカルロ ----
    base_tr = build()
    cs = curves(base_tr)
    rets = [[c[i] / (c[i - 1] if i else 1.0) - 1 for i in range(len(c))] for c in cs]
    n, B, R = len(days), 20, random.Random(42)
    sims = []
    for _ in range(10000):
        r_ = rets[R.randrange(NS)]
        eq, pk, mdd, k = 1.0, 1.0, 0.0, 0
        while k < n:
            st = R.randrange(0, n - B)
            for x in r_[st:st + B]:
                eq *= 1 + x
                pk = max(pk, eq)
                mdd = max(mdd, 1 - eq / pk)
            k += B
        sims.append((eq ** (1 / yrs_all) - 1, mdd))
    ca = sorted(x[0] for x in sims)
    md = sorted(x[1] for x in sims)
    q = lambda v, p: v[min(len(v) - 1, int(len(v) * p))]
    w("## 2. モンテカルロ（日々の損益の順番をばらばらにして10,000通りの11.7年を作る）\n")
    w("今のルールの資金の推移（乱数50通り）から、20日ずつのかたまりを、ランダムに選んでつなぎ直した（ブロック・ブートストラップ）。"
      "連敗の続き方・大きな下げの重なり方が変わったとき、年率と最大下落率がどこまでぶれるかを見る。\n")
    w("| | 5%の確率でこれより悪い | 中央値 | 5%の確率でこれより良い |")
    w("|---|---|---|---|")
    w(f"| 年率 | {pct(q(ca, 0.05))} | {pct(q(ca, 0.5))} | {pct(q(ca, 0.95))} |")
    w(f"| 最大下落率 | {pct(q(md, 0.95))} | {pct(q(md, 0.5))} | {pct(q(md, 0.05))} |")
    w("")
    for th in (0.3, 0.4, 0.5, 0.6):
        w(f"- 最大下落率が{int(th * 100)}%を超える確率: {pct(sum(1 for x in md if x > th) / len(md), 1)}")
    w(f"- 11.7年の年率がマイナスになる確率: {pct(sum(1 for x in ca if x < 0) / len(ca), 1)}")
    w(f"- 年率が10%に届かない確率: {pct(sum(1 for x in ca if x < 0.10) / len(ca), 1)}\n")
    print("モンテカルロ", file=sys.stderr)

    # ---- 3. 年ごと・ウォークフォワード ----
    yr = yearly(cs)
    w("## 3-1. 年ごとの成績（乱数50通りの中央値と、一番悪い・良い通り）\n")
    w("| 年 | 中央値 | 一番悪い通り | 一番良い通り |")
    w("|---|---|---|---|")
    for y in years:
        m_, lo_, hi_ = yr[y]
        w(f"| {y}{'（9月まで）' if y == years[-1] else ''} | {pct(m_, 0)} | {pct(lo_, 0)} | {pct(hi_, 0)} |")
    neg = [y for y in years if yr[y][0] < 0]
    w(f"\nマイナスの年（中央値）: {'、'.join(neg) if neg else 'なし'}。\n")
    roll = []
    for k in range(len(years) - 3):
        g3 = 1.0
        for y in years[k:k + 3]:
            g3 *= 1 + yr[y][0]
        roll.append((f"{years[k]}〜{years[k + 2]}", g3 ** (1 / 3) - 1))
    w("3年ずつの年率（中央値の年の成績をつないだもの）: " + "、".join(f"{a_} {pct(b_, 0)}" for a_, b_ in roll) + "\n")

    variants = [("今のルール", {}), ("かぶせ線なし", {"full_dc": False}), ("半分売りなし", {"half": None}),
                ("大陰線なし", {"bear_rev": False}), ("3つともなし（10-01より前の売り）", {"full_dc": False, "half": None, "bear_rev": False})]
    vy = {}
    for lab, kw in variants:
        vy[lab] = yearly(curves(build(**kw)))
        print("ウォークフォワード", lab, file=sys.stderr)
    w("## 3-2. ウォークフォワード（その時点で分かっていた成績だけで、売りの改善を使うかを毎年選び直す）\n")
    w("毎年の初めに、直前3年の成績が一番良かった形（今のルール／かぶせ線なし／半分売りなし／大陰線なし／3つともなし）を選び、その年に使う。"
      "後から見て一番良い形を選ぶのではなく、その時点で選べた形の成績になる。\n")
    w("| 年 | 選ばれた形（直前3年で一番） | その年の成績 | 今のルールのその年の成績 |")
    w("|---|---|---|---|")
    wf, cur_g, chosen = 1.0, 1.0, {}
    for k, y in enumerate(years):
        if k < 3:
            continue
        best = max(vy, key=lambda lb: math.prod(1 + vy[lb][yy][0] for yy in years[k - 3:k]))
        chosen[best] = chosen.get(best, 0) + 1
        r1, r0 = vy[best][y][0], vy["今のルール"][y][0]
        wf *= 1 + r1
        cur_g *= 1 + r0
        w(f"| {y} | {best} | {pct(r1, 0)} | {pct(r0, 0)} |")
    span = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(f"{years[3]}-01-01")).days / 365.25
    w(f"\n{years[3]}年〜の年率: ウォークフォワード {pct(wf ** (1 / span) - 1)}、今のルールをずっと使う {pct(cur_g ** (1 / span) - 1)}。"
      "選ばれた回数: " + "、".join(f"{a_} {b_}回" for a_, b_ in chosen.items()) + "\n")
    w("各形の年ごとの成績（中央値）:\n")
    w("| 形 | " + " | ".join(years) + " |")
    w("|---|" + "---|" * len(years))
    for lab, _ in variants:
        w(f"| {lab} | " + " | ".join(pct(vy[lab][y][0], 0) for y in years) + " |")

    # ---- 4. 生存者バイアス ----
    w("\n## 4. 生存者バイアス\n")
    w("過去のS&P500構成銘柄のうち、Yahooから株価が取れない約150銘柄の多くは、買収（買収価格で上場廃止。損は小さい）か、ティッカーの変更（新しいティッカーでデータがある。例: ABC→COR、ANTM→ELV）。"
      "Claudeの知識で、構成銘柄の期間（2015年〜）に倒産・株価の崩壊があった銘柄を挙げると: SVB（SIVB、2023年3月）、シグネチャー銀行（SBNY、2023年3月）、ファースト・リパブリック（FRC、2023年5月）、"
      "エンド（ENDP）、マリンクロット（MNK）、フロンティア（FTR）、チェサピーク（CHK）、ダイヤモンド・オフショア（DO）、サウスウエスタン（SWN）、ウィンドストリーム（WIN）、デンベリー（DNR）など。"
      "このうち **FRC（OTCのFRCBの株価）とセンチュリーリンク（CTL、今のLUMEN）は、2026-10-03に株価を取れたのでデータに加えた**。ほかは取れない。\n")
    fx = [t for t in base_tr if t["sym"] in ("FRC", "CTL")]
    w(f"- 加えたFRC・CTLの合図: {len(fx)}件" + ("（" + "、".join(f"{t['sym']} {t['in']}〜{t['out']} {pct(t['path'][t['out']] - 1, 1)}" for t in fx[:10]) + "）" if fx else "") + "。")
    e_with = CUR[CONF]
    e_wo = ev(build(drop=lambda t: t["sym"] in ("FRC", "CTL")), CONF)
    w(f"- FRC・CTLを入れた年率 {pct(e_with['all'])}（最大下落率 {pct(e_with['mdd'])}）、入れない年率 {pct(e_wo['all'])}（{pct(e_wo['mdd'])}）。\n")
    w("**取れない倒産銘柄の影響の見積もり（ストレステスト）**: 倒産で1枠（資金の25%）を丸ごと失う出来事が、11.7年の間にランダムな日に起きたとしたら。"
      "実際には損切り（買値の15%下）があるので、丸ごと失うのは、取引が止まって売れない場合（2023年のSVB・シグネチャー銀行）だけ。\n")
    w("| 1枠を丸ごと失う回数 | 年率 | 最大下落率 |")
    w("|---|---|---|")
    R2 = random.Random(7)
    for kk in (0, 1, 2, 3):
        cag, mds = [], []
        for c in cs:
            hits = sorted(R2.randrange(len(c)) for _ in range(kk))
            eq_, pk, md_, f = 1.0, 1.0, 0.0, 1.0
            for i, v in enumerate(c):
                while hits and hits[0] == i:
                    f *= 0.75
                    hits.pop(0)
                eq_ = v * f
                pk = max(pk, eq_)
                md_ = max(md_, 1 - eq_ / pk)
            cag.append(eq_ ** (1 / yrs_all) - 1)
            mds.append(md_)
        w(f"| {kk}回 | {pct(sorted(cag)[len(cag) // 2])} | {pct(sorted(mds)[len(mds) // 2])} |")
    w("\n- 2023年の銀行の破綻（SVB・シグネチャー・FRC）は、どれも2022年から株価が大きく下がり（RSが低く、30週線も下向き）、後知恵なしの監視銘柄の条件（RS≧90・上昇トレンド）から外れていた可能性が高い（FRCはデータで確認できる）。"
      "2015〜2017年の製薬・エネルギーの崩壊（ENDP・MNK・CHKなど）も、崩壊の前から下げていた銘柄が多い。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(OUTDIR + "頑健さの確認.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し: 頑健さの確認.md", file=sys.stderr)


def etf2x_stage(build, port, ev, CUR, SEEDSETS, days, is_hi, oos_lo, only_set=None, tag="", drag=None):
    """2倍ETFがある銘柄だけ2倍ETFにした場合（今のルール、2026-10-03）。株の値動きの2倍で再現（毎日合わせ直し、経費 年1%、0より下にならない）"""
    import backtest_2x as b2
    import json
    meas = {}
    if drag == "measured":
        meas = {u: -x["drag"] for u, x in json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8")).items() if isinstance(x, dict) and "drag" in x}   # _meta などを除く
    dflt = 0.01 if drag is None else 0.12 if drag == "measured" else float(drag)
    fee_of = lambda sym: meas.get(sym, dflt) / 252

    def to2x(trs, only):
        out = []
        for t in trs:
            if only is not None and t["sym"] not in only:
                out.append(t)
                continue
            ds = sorted(t["path"])
            e, prev, pv = 1 - COST, 1 - COST, {}
            FEE = fee_of(t["sym"])
            for d in ds:
                g_ = t["path"][d]
                e = max(0.0, e * (1 + 2 * (g_ / prev - 1)) * (1 - FEE))
                prev = g_
                pv[d] = e
            out.append({**t, "path": pv})
        return out

    HAS = only_set or b2.HAS_2X
    base = build()
    forms = [("株（今のルール）", base), (f"2倍ETFがある銘柄（{len(HAS)}銘柄{'・' + tag if tag else ''}）だけ2倍ETF、ほかは株", to2x(base, HAS)),
             ("（参考）全部の銘柄を2倍ETF", to2x(base, None))]
    n_etf = sum(1 for t in base if t["sym"] in HAS)
    yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    years = sorted({d[:4] for d in days})
    di = {d: k for k, d in enumerate(days)}
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 2倍ETFがある銘柄だけ2倍ETFにする（今のルール{'・' + tag if tag else ''}）\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage etf2x\n---\n")
    w(f"# 2倍ETFがある銘柄だけ2倍ETFにする（今のルール{'・' + tag if tag else ''}）\n")
    w("買い・売りの合図と日付は今のルールのまま（元の株で判定）。2倍ETFがある銘柄（Claudeが把握している2026年時点の個別株2倍ETFの対象: "
      + "・".join(sorted(HAS)) + "。実際に買えるかは証券会社で確認が必要）だけ、株の代わりに2倍ETFを持つ。"
      f"2倍ETFは元の株の日々の値動きの2倍で再現（毎日合わせ直し、0より下にならない）。目減り（経費・借入のコストなど）は{'直近1年の実測（`個別株2倍ETFの比べ方.md`、ないものは年12%）' if meas else f'年{dflt * 100:.0f}%'}。損切りは株の15%下のまま（ETFでは約30%下）。"
      f"1枠は資金の25%。全部の合図 {len(base)}件のうち、2倍ETFがある銘柄の合図は {n_etf}件。片道0.1%。\n")
    w("## 1. 乱数3組の結果（含み損を入れた最大下落率）\n")
    w("| 形 | 組 | 年率 | 最大下落率 | 設計期間 | 確認期間 |")
    w("|---|---|---|---|---|---|")
    res = {}
    for lab, trs in forms:
        for sd in SEEDSETS:
            e = ev(trs, sd)
            res[(lab, sd)] = e
            w(f"| {lab} | {sd[0]}番台・{sd[1]}通り | {pct(e['all'])} | {pct(e['mdd'])} | {pct(e['is'])} | {pct(e['oos'])} |")
        print("ETF", lab, file=sys.stderr)
    w("\n## 2. 確定した損益だけの最大下落率・年ごとの成績・モンテカルロ（乱数50通り）\n")
    S0, NS = SEEDSETS[1]
    w("| 形 | 確定した損益だけの最大下落率（中央値／最悪） | 含み損込み（中央値／最悪） | 一番悪い年 | 2022年 | モンテカルロ 年率の悪い方5% | 最大下落率が50%を超える確率 | 60%を超える確率 |")
    w("|---|---|---|---|---|---|---|---|")
    ytab = {}
    for lab, trs in forms:
        rm, mm, cs = [], [], []
        for k in range(NS):
            c, rc = [], []
            port(trs, S0 + k, days[0], days[-1], curve=c, rcurve=rc)
            cs.append(c)
            for arr, x in ((mm, c), (rm, rc)):
                pk, m = x[0], 0.0
                for v in x:
                    pk = max(pk, v)
                    m = max(m, 1 - v / pk)
                arr.append(m)
        yr = {}
        for y in years:
            ks = [di[d] for d in days if d[:4] == y]
            vals = sorted(c[ks[-1]] / (c[ks[0] - 1] if ks[0] > 0 else 1.0) - 1 for c in cs)
            yr[y] = vals[len(vals) // 2]
        ytab[lab] = yr
        rets = [[c[i] / (c[i - 1] if i else 1.0) - 1 for i in range(len(c))] for c in cs]
        R, n, B, sims = random.Random(42), len(days), 20, []
        for _ in range(5000):
            r_ = rets[R.randrange(NS)]
            eq, pk, md, k = 1.0, 1.0, 0.0, 0
            while k < n:
                st = R.randrange(0, n - B)
                for x in r_[st:st + B]:
                    eq *= 1 + x
                    pk = max(pk, eq)
                    md = max(md, 1 - eq / pk)
                k += B
            sims.append((max(eq, 1e-9) ** (1 / yrs) - 1, md))
        ca = sorted(x[0] for x in sims)
        md_ = [x[1] for x in sims]
        med = lambda v: sorted(v)[len(v) // 2]
        worst_y = min(yr, key=yr.get)
        w(f"| {lab} | {pct(med(rm))}／{pct(max(rm))} | {pct(med(mm))}／{pct(max(mm))} | {worst_y} {pct(yr[worst_y], 0)} | {pct(yr['2022'], 0)} | "
          f"{pct(ca[int(len(ca) * 0.05)])} | {pct(sum(1 for x in md_ if x > 0.5) / len(md_), 1)} | {pct(sum(1 for x in md_ if x > 0.6) / len(md_), 1)} |")
        print("ETF2", lab, file=sys.stderr)
    w("\n## 3. 年ごとの成績（乱数50通りの中央値）\n")
    w("| 形 | " + " | ".join(years) + " |")
    w("|---|" + "---|" * len(years))
    for lab, _ in forms:
        w(f"| {lab} | " + " | ".join(pct(ytab[lab][y], 0) for y in years) + " |")
    st_ = forms[0][0]
    e0 = res[(forms[1][0], SEEDSETS[1])]
    w(f"\n18,000ドルが最後にいくらになるか（組2の年率で計算）: 株 {18000 * (1 + res[(st_, SEEDSETS[1])]['all']) ** yrs:,.0f}ドル、"
      f"2倍ETFがある銘柄だけETF {18000 * (1 + e0['all']) ** yrs:,.0f}ドル（約{yrs:.1f}年）。\n")
    w("- 2倍ETFの多くは2022年以降の上場で、それより前は実在しない。元の株の値動きから作った仮の値。")
    w("- 実物の2倍ETFは、値段の差（スプレッド）や、毎日の合わせ直しのずれで、ここより少し悪くなることがある。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(OUTDIR + f"2倍ETFがある銘柄だけ2倍ETF（今のルール{'・' + tag if tag else ''}）.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def etf_rule_stage(build, port, ev, SEEDSETS, days, HAS):
    """2倍ETFを使う例外の決まり（ルールごと・目減りの大きいETFを除く）を比べる（2026-10-04）。目減りは実測（2倍ETFの対応表.json）"""
    import json
    tab = json.load(open(os.path.join(os.path.dirname(OUTDIR.rstrip("/")), "2倍ETFの対応表.json"), encoding="utf-8"))
    drag = {u: -x["drag"] for u, x in tab.items() if isinstance(x, dict) and "drag" in x}   # _meta などを除く

    def to2x(trs, ok):
        out = []
        for t in trs:
            if t["sym"] not in HAS or not ok(t):
                out.append(t)
                continue
            FEE = drag.get(t["sym"], 0.12) / 252
            ds = sorted(t["path"])
            e, prev, pv = 1 - COST, 1 - COST, {}
            for d in ds:
                g_ = t["path"][d]
                e = max(0.0, e * (1 + 2 * (g_ / prev - 1)) * (1 - FEE))
                prev = g_
                pv[d] = e
            out.append({**t, "path": pv})
        return out

    base = build()
    dg = lambda t: drag.get(t["sym"], 0.12)
    forms = [("株だけ（今のルール）", lambda t: False),
             ("A. 2倍ETFがある銘柄は全部ETF", lambda t: True),
             ("B. 急落の底だけETF", lambda t: t["rule"] == "C"),
             ("C. 押し目・急落の底（逆張り）だけETF", lambda t: t["rule"] in ("B", "C")),
             ("D. 順張り（ミネルヴィニ・新高値V2）だけETF", lambda t: t["rule"] in ("M", "V")),
             ("E. 目減りが年20%以上のETFは使わない", lambda t: dg(t) < 0.20),
             ("F. 目減りが年15%以上のETFは使わない", lambda t: dg(t) < 0.15),
             ("G. 逆張りだけETF、目減り年20%以上は使わない", lambda t: t["rule"] in ("B", "C") and dg(t) < 0.20)]
    S0, NS = SEEDSETS[1]
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 2倍ETFを使う決まり\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage etfrule\n---\n")
    w("# 2倍ETFを使う決まり（ルールごと・目減りの大きいETFを除く）\n")
    w(f"2倍ETFがある{len(HAS)}銘柄（ユーザーがムームー証券で買えることを確認）: " + "・".join(sorted(HAS)) + "。"
      "目減りは直近1年の実測（`個別株2倍ETFの比べ方.md`、表にないものは年12%）。合図・売る日は今のルールのまま。乱数3組。\n")
    w("| 形 | 年率（3組） | 設計期間（3組） | 確認期間（3組） | 含み損込みの最大下落率（組2） | 確定した損益だけの最大下落率（組2の中央値／最悪） | ETFで買った合図の数 |")
    w("|---|---|---|---|---|---|---|")
    rows = []
    for lab, ok in forms:
        trs = to2x(base, ok)
        es = [ev(trs, sd) for sd in SEEDSETS]
        rm = []
        for k in range(NS):
            rc = []
            port(trs, S0 + k, days[0], days[-1], rcurve=rc)
            pk, m = rc[0], 0.0
            for v in rc:
                pk = max(pk, v)
                m = max(m, 1 - v / pk)
            rm.append(m)
        rm.sort()
        n_ = sum(1 for t in base if t["sym"] in HAS and ok(t))
        rows.append((lab, es, rm))
        f3 = lambda key: "／".join(pct(e[key]) for e in es)
        w(f"| {lab} | {f3('all')} | {f3('is')} | {f3('oos')} | {pct(es[1]['mdd'])} | {pct(rm[len(rm) // 2])}／{pct(rm[-1])} | {n_} |")
        print("ETF決まり", lab, file=sys.stderr)
    w("\n- 確定した損益だけの最大下落率は、持っている株（ETF）を買った額のまま数え、売って確定した損益だけで資金が増減するとした場合。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(OUTDIR + "2倍ETFを使う決まり.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し", file=sys.stderr)


def earnings_stage(data, base, build, ev, CUR, CONF, safe):
    """5. 決算をまたぐか（Nasdaqの決算カレンダーから取った過去の決算日。`tools/fetch_earnings_history.py`）"""
    import json
    earn = json.load(open(os.path.join(DEFAULT_CACHE, "earnings.json")))
    nd = 0
    for sym, s in data.items():
        ev_ = earn.get(sym) or earn.get(sym.replace(".", "-")) or []
        pos = {d: k for k, d in enumerate(s["date"])}
        rset = set()
        for d, tm in ev_:
            # 反応する日: 寄り付き前・時刻不明はその日、引け後は翌営業日
            k = pos.get(d)
            if k is None:
                import bisect
                k = bisect.bisect_right(s["date"], d)
                if k >= len(s["date"]) or k == 0:
                    continue
            elif tm == "time-after-hours":
                k += 1
            rset.add(k)
        s["earn_r"] = rset
        nd += bool(rset)
    have = sum(1 for t in base if data[t["sym"]]["earn_r"])
    L = []
    w = L.append
    w(f"---\ntype: backtest\ntitle: 決算をまたぐかどうか\ncreated: {dt.date.today()}\nscript: tools/backtest_retest.py --stage earn\n---\n")
    w("# 決算をまたぐかどうか\n")
    w(f"過去の決算日は Nasdaq の決算カレンダー（1日ごと、2015年〜）から取った（`tools/fetch_earnings_history.py`）。決算日のある銘柄 {nd}、"
      f"決算日が分かる銘柄の合図 {have}件 / {len(base)}件。決算が寄り付き前・時刻不明ならその日、引け後なら翌営業日を「決算で株価が動く日」とした。\n")
    tr = build()
    cross, nocross = [], []
    for t0, t1 in zip(base, tr):
        rs_ = data[t0["sym"]]["earn_r"]
        i1 = data[t0["sym"]]["date"].index(t1["out"])
        r = t1["path"][t1["out"]] - 1
        (cross if any(t0["i0"] <= k <= i1 for k in rs_) else nocross).append((t0["rule"], r))
    w("## 決算をまたいだ売買と、またがなかった売買（今のルール、全部の合図）\n")
    w("| | 件数 | 勝率 | 1回平均 | 15%以上の損の割合 |")
    w("|---|---|---|---|---|")
    for lab, xs_ in (("決算をまたいだ", cross), ("またがなかった", nocross)):
        r_ = [x for _, x in xs_]
        if r_:
            w(f"| {lab} | {len(r_)} | {pct(sum(1 for x in r_ if x > 0) / len(r_), 0)} | {pct(sum(r_) / len(r_), 2)} | {pct(sum(1 for x in r_ if x <= -0.15) / len(r_), 0)} |")
    w("")

    def soon(t, n_):
        rs_ = data[t["sym"]]["earn_r"]
        return any(t["i0"] <= k <= t["i0"] + n_ for k in rs_)

    def pre_earn(s, j):
        return (j + 2) in s.get("earn_r", ())

    items = [("決算の5営業日前までに入る合図は買わない", lambda: build(drop=lambda t: soon(t, 5))),
             ("決算の10営業日前までに入る合図は買わない", lambda: build(drop=lambda t: soon(t, 10))),
             ("決算の20営業日前までに入る合図は買わない", lambda: build(drop=lambda t: soon(t, 20))),
             ("保有中は決算の前日の寄り付きで全部売る（全部のルール）", lambda: build(extra=(pre_earn,), extra_rules=TREND_ALL)),
             ("保有中は決算の前日の寄り付きで全部売る（順張りだけ）", lambda: build(extra=(pre_earn,), extra_rules=("M", "V"))),
             ("保有中は決算の前日の寄り付きで全部売る（押し目・急落の底だけ）", lambda: build(extra=(pre_earn,), extra_rules=("B", "C")))]
    w("## 決算の前に買わない・決算の前に売る\n")
    c0 = CUR[CONF]
    w(f"今のルール: 年率 {pct(c0['all'])}、最大下落率 {pct(c0['mdd'])}、設計期間 {pct(c0['is'])}、確認期間 {pct(c0['oos'])}（乱数50通り）\n")
    w("| 形 | 年率 | 最大下落率 | 設計期間 | 確認期間 | 両方の期間で上回ったか |")
    w("|---|---|---|---|---|---|")
    for lab, mk in items:
        e = ev(mk(), CONF)
        ok = e["is"] > c0["is"] and e["oos"] > c0["oos"]
        w(f"| {lab} | {pct(e['all'])} | {pct(e['mdd'])} | {pct(e['is'])} | {pct(e['oos'])} | {'はい' if ok else ''} |")
        print("決算", lab, file=sys.stderr)
    w("\n- 決算の前日の寄り付きで売る形は、決算の2営業日前の引けで判定する（引け後の決算なら決算日の寄り付き、寄り付き前の決算なら前日の寄り付きで売ることになる）。")
    w("- この結果はルールの条件どおりに機械的に計算したもので、Claudeによる個別銘柄の売買判断ではない。")
    open(OUTDIR + "決算をまたぐかどうか.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("書き出し: 決算をまたぐかどうか.md", file=sys.stderr)


TREND_ALL = ("B", "C", "M", "V")


if __name__ == "__main__":
    main()
