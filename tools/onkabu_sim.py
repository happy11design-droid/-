#!/usr/bin/env python3
"""恩株ツールの資金の再現（速い版）。合図は前もって日ごとの銘柄の一覧にしておく。

決まり:
  - 合図はその日の終値で判定。買い方（entry）:
      "open"    翌日の寄り付きで買う
      "dip5"    10取引日以内に、合図の日の終値の−5%まで下がったら買う（指値）。下がらなければ買わない
      "dip10"   20取引日以内に −10%（同上）
      "dipX_N"  N取引日以内に −X%（同上。2026-11-08 ユーザーの指示「下落したので今からエントリーした方が恩株化できる確率は上がる？」）
      "confirm" 翌日の終値が合図の日の終値より高ければ、その次の日の寄り付きで買う
      "half"    翌日の寄り付きで半分、買値の+10%になったら残り半分（枠は1つ）
  - 1回に買う金額 = （待っている現金＋持っている株の買値の合計）÷ 枠の数
  - 2倍（買値の2倍の終値）で税引き後に元本が戻る株数（55.7%）を売り、残りは恩株（枠から外れる）
  - 損切り stop: 終値が買値の (1−stop) 以下で売る。時間 T: T取引日たっても2倍にならなければ売る
  - 乗り換え rot: 枠が埋まっているときに新しい合図が出たら、持っている株のうち値上がり率が一番低いものが rot 未満なら売って乗り換える
  - 売りは終値。売買コスト片道0.1%。利益に20.315%の税（損失との通算はしない）
  - 待っている現金は cash_px（日付→価格）に置く（値上がりへの税は考えない）。None なら0%
  2026-11-08 ユーザーの指示「qqqの損失が30%の損切りに達した時損切りするの？…損切りした直後にqqqをまた買うの？」→「テストして」:
  - qtax: 待っているQQQを売った分の利益にも税（売るたびに利益の20.315%。損との通算はしない）、QQQの売り買いにも手数料
  - qstop=(X, "cost"|"peak"): QQQが買値の平均（cost）か、持ってからの高値（peak）から −X% の終値で全部売って現金にし、
    QQQの終値が上向きの50日線（50日線が10取引日前より上）を上回ったら、その終値で買い直す（現金のあいだの利息はなし）
  - qoff=N: 株を損切りした日から N 取引日は、待っている現金をQQQに置かない（現金）
  - skip=N: 株を損切りした日から N 取引日は、新しい合図を買わない
  2026-12-07 ユーザーの指示「検証して」（ブレッドスで買う金額を変える形）:
  - size_fn(銘柄, 合図の日) → 0〜1: 合図の翌日の寄り付きで買う金額を「いつもの金額×この値」にする（残りは待っている現金のまま）。None なら今までどおり
  - onk_exit: 恩株（2倍で55.7%を売った残り）を売る条件。("hi52", X) は終値が52週高値（終値）の (1−X) 以下、("ma200", None) は終値が200日線より下
    （feats に "ma200r"＝終値÷200日線 が要る）。売った代金は待っている現金に戻し、買値からの利益に税。None なら今までどおり持ち続ける
  - onk_side=True: 恩株を売った代金（税引き後）を、次の売買には使わず、別にQQQで持つ（恩株の代わり。売り方の効き目だけを見るため）
  - onk_back: 恩株を売った後の買い戻し（2026-12-07）。売った代金（税引き後）はその銘柄の分として別にQQQで持ち、
    "nh"（終値が52週高値）か "ma200"（終値が200日線より上）になった日の終値で、そのQQQを売って（利益に税・手数料）全額で買い戻し、恩株に戻す。
    買い戻した後も onk_exit の条件でまた売る。onk_exit と一緒に使う
  - be_stop=(X, "px"|"ma50", Y): 終値が買値の+X以上になった後は、"px" なら終値が買値の (1+Y) 以下、"ma50" なら終値が50日線より下で売る（2026-12-07）
  2026-12-09 ユーザーの指示「検証できてない案件は全て検証して」（reports/株ブログと投資記事からの改善策.md の O1〜O38・V1〜V7）。
  どれも None・既定の値なら今までと同じ結果になる:
  - entry "close"（合図の日の引けで買う）・"delayN"（N取引日後の寄り付きで買う。delay1 は "open" と同じ）・
    "hold3"（3日続けて終値が合図の日の終値以上なら、その翌朝に買う。途中で下回ったら買わない）
  - gap_max=X: 翌朝の寄り付きが合図の日の終値の (1+X) より高ければ買わない
  - x2_mult・x2_fn: 恩株にする倍率（既定2倍）と売る割合（既定は元本が税引き後に戻る割合。x2_fn(銘柄, 日, k, 持ち株) → 1.0 なら全部売る）
  - exit_fn(銘柄, 日, k, 持ち株, t) → None か (理由, 割合[, "open"]): 損切りの後に調べる売り。割合が1未満なら一部だけ売って持ち続ける。
    "open" なら翌朝の寄り付きで売る
  - time_fn(銘柄, 持ち株, 日, k, t) → True なら期限（T）が来ても持ち続ける。stop_ok(…) → False ならその日は損切りしない
  - onk_fn(銘柄, 日, k, info) → 恩株を売る割合（0〜1）か (割合, "open")。info: t0（恩株になった t）・px（恩株の買値）・peak（恩株になってからの最高値）・
    t・eq（その日の資産の関数）・st（その銘柄の状態を置く辞書）
  - filt_fn(銘柄, 日) → False なら合図を買わない。order_fn(銘柄, 日) → 小さい順に買う（order より優先）
  - wait_fn(銘柄, 日) → None・"skip"・日付（その日の寄り付きまで買うのを待つ。枠は取っておく）
  - q_want(日) → False なら待っている現金をQQQに置かない。cash_rate（日→年率%）: QQQに置いていない現金の利息（短期国債）
  - tax_mode="tokutei": 特定口座（源泉徴収あり）のように、売るたびにその年の損益を通算した税との差額を払う（損が出れば戻る）。
    年の損は3年繰り越し、益の年に当てて税を戻す（確定申告。翌年の最初の取引日に戻る。最後の年の分は最後の日に足す）。
    harvest=True: 12月の最後の取引日に含み損の株・恩株・QQQを売って同じ値で買い直す（損を確定させる。売り買いの手数料あり）
  - cc=(K, 割合, 倍率): 恩株の「割合」に、毎月の最初の取引日に1か月先・+K の行使価格のコールを売る（近似。値段はブラック・ショールズで、
    変動率は直近60日の実現の値動き×倍率、金利は ^IRX。翌月の最初の取引日に差金で決済し、プレミアムから払った分を引いた利益に税）
  - sell_open=True: 2倍・損切り・時間の売りを、終値で判定して翌朝の寄り付きで売る
"""
import math
import random

TAX = 0.20315
SELL_AT_2X = 1 / (2 - TAX)
COST = 0.001


def simulate(feats, days, sig_by_day, slots=4, stop=None, T=252, rot=None, entry="open", cash_px=None, seed=0,
             capital=6000.0, collect=False, order="random", qtax=False, qstop=None, qoff=None, skip=None, size_fn=None, onk_exit=None, onk_side=False,
             onk_back=None, be_stop=None, x2_mult=2.0, x2_fn=None, exit_fn=None, time_fn=None, stop_ok=None, onk_fn=None,
             filt_fn=None, order_fn=None, wait_fn=None, gap_max=None, q_want=None, cash_rate=None, tax_mode=None, harvest=False,
             cc=None, sell_open=False, irx=None):
    """order: 枠より多く合図が出たときの選び方。"random"・"mom_desc"（6カ月の上昇が大きい順）・"mom_asc"（小さい順）・
    "rev_desc"（売上の伸びが大きい順）・"vol_asc"（直近1カ月の上昇が小さい順）"""
    rnd = random.Random(seed)
    pos = {}
    for s, f in feats.items():
        pos[s] = {d: k for k, d in enumerate(f["date"])}
    cash = capital
    active = {}      # sym -> dict(sh, px, t, add)
    onk = {}         # sym -> 株数
    onk_px = {}      # sym -> 恩株の買値（税の計算用。onk_exit のときだけ使う）
    side = 0.0       # 恩株を売った代金を別に置いたQQQ（onk_side）
    rsv = {}         # sym -> [QQQで持つ金額, 取得金額]（onk_back: 買い戻しを待つ代金）
    pending = []     # (sym, kind, 価格, 期限のt)
    frac_ = {}       # sym -> 買う金額の割合（size_fn。2026-12-07）
    curve, log = [], []
    n_onk = 0
    x2_frac = 1 / (x2_mult - TAX * (x2_mult - 1))   # 税引き後に元本が戻る割合（2倍なら SELL_AT_2X）
    psell = {}       # sym -> (理由, 割合): 翌朝の寄り付きで売る（持ち株）
    onk_psell = {}   # sym -> 割合: 翌朝の寄り付きで売る（恩株）
    onk_t0, onk_peak, onk_st = {}, {}, {}
    ytax = {"g": 0.0, "w": 0.0, "carry": [], "y": None}   # tax_mode="tokutei": その年の損益・源泉徴収した税・繰り越した損（年, 額）
    calls = {}       # cc: sym -> (株数, 行使価格, プレミアム)

    def tx(gain):    # 税。tokutei なら特定口座（源泉徴収あり）と同じく、その年の損益を通算して源泉徴収の差額を払う（損が出れば戻る）
        if tax_mode == "tokutei":
            ytax["g"] += gain
            tgt = TAX * max(0.0, ytax["g"])
            dlt = tgt - ytax["w"]
            ytax["w"] = tgt
            return dlt
        return TAX * max(0.0, gain)

    def year_end():   # tokutei: 年の損益が損なら3年繰り越す。益なら繰り越した損を当てて、源泉徴収された税を戻す（確定申告。翌年の最初の日に戻る）
        net = ytax["g"]
        cy = int(ytax["y"])
        carry = [(y, v) for y, v in ytax["carry"] if cy - y <= 3]
        ref = 0.0
        if net > 0:
            for i, (y, v) in enumerate(carry):
                use = min(v, net)
                net -= use
                ref += TAX * use
                carry[i] = (y, v - use)
            carry = [(y, v) for y, v in carry if v > 1e-9]
        elif net < 0:
            carry.append((cy, -net))
        ytax.update(carry=carry, g=0.0, w=0.0)
        return ref

    # 待っているQQQの状態（2026-11-08）。qB＝持っているQQQの取得金額の合計、inq＝現金をQQQに置いているか
    st_ = {"inq": bool(cash_px), "qB": capital, "qpeak": None, "qstopped": False, "off": -1, "skip": -1, "nq": 0}
    if cash_px:
        qd_ = sorted(cash_px)
        qi_ = {d: i for i, d in enumerate(qd_)}
        qp_ = [cash_px[d] for d in qd_]

    def q_up(d):   # QQQの終値が上向きの50日線より上
        i = qi_.get(d)
        if i is None or i < 60:
            return False
        m = sum(qp_[i - 49:i + 1]) / 50
        return qp_[i] > m > sum(qp_[i - 59:i - 9]) / 50

    def cash_add(x):   # 売った代金を待っている現金に入れる（QQQに置いているならQQQを買う）
        nonlocal cash
        if st_["inq"] and qtax:
            x *= 1 - COST
        if st_["inq"]:
            st_["qB"] += x
        cash += x

    def cash_sub(x):   # 待っている現金から x を使う（QQQに置いているならQQQを売る。利益に税）
        nonlocal cash
        if st_["inq"] and cash > 0:
            f = min(1.0, x / cash)
            gain = x - st_["qB"] * f
            st_["qB"] *= 1 - f
            cash -= x
            if qtax:
                cash -= tx(gain) + x * COST
        else:
            cash -= x

    def price(s, d, key="c"):
        k = pos[s].get(d)
        return None if k is None else feats[s][key][k]

    def sell(s, d, px, why, frac=1.0):
        nonlocal cash
        p = active[s]
        sh = p["sh"] * frac
        proceeds = sh * px * (1 - COST)
        cash_add(proceeds - tx(proceeds - sh * p["px"]))
        if why == "損切り":
            t_ = days.index(d) if isinstance(days, list) else 0
            if qoff:
                st_["off"] = max(st_["off"], t_ + qoff)
            if skip:
                st_["skip"] = max(st_["skip"], t_ + skip)
        if collect:
            log.append((s, p["d0"], d, px / p["px"], why))
        if frac < 1.0:
            prev = onk.get(s, 0.0)
            onk_px[s] = (prev * onk_px.get(s, p["px"]) + (p["sh"] - sh) * p["px"]) / (prev + p["sh"] - sh)
            onk[s] = prev + p["sh"] - sh
            if s not in onk_t0:
                t_ = days.index(d) if isinstance(days, list) else 0
                onk_t0[s], onk_peak[s], onk_st[s] = t_, px, {}
        del active[s]
        psell.pop(s, None)

    def trim(s, d, px, why, frac):   # 一部だけ売って持ち続ける（exit_fn）
        p = active[s]
        sh = p["sh"] * frac
        proceeds = sh * px * (1 - COST)
        cash_add(proceeds - tx(proceeds - sh * p["px"]))
        p["sh"] -= sh
        if collect:
            log.append((s, p["d0"], d, px / p["px"], why))

    def sell_onk(s, d, px, frac, why="恩株の売り"):
        sh = onk[s] * min(1.0, frac)
        proceeds = sh * px * (1 - COST)
        cash_add(proceeds - tx(proceeds - sh * onk_px[s]))
        if collect:
            log.append((s, d, d, px / onk_px[s], why))
        onk[s] -= sh
        if onk[s] <= 1e-9 or frac >= 1.0:
            del onk[s]
            onk_t0.pop(s, None)
            onk_peak.pop(s, None)
            onk_st.pop(s, None)
        onk_psell.pop(s, None)

    def buy(s, d, px, t, amt=None):
        nonlocal cash
        basis = cash + sum(p["sh"] * p["px"] for p in active.values())
        a = min(cash, amt if amt is not None else basis / slots)
        if a < 50:
            return
        px *= (1 + COST)
        if s in active:     # half の買い増し
            p = active[s]
            tot = p["sh"] * p["px"] + a
            p["sh"] += a / px
            p["px"] = tot / p["sh"]
            p["add"] = False
        else:
            active[s] = {"sh": a / px, "px": px, "t": t, "add": entry == "half", "d0": d}
        cash_sub(a)

    for t, d in enumerate(days):
        if cash_px and st_["inq"] and t > 0 and cash > 0 and d in cash_px and days[t - 1] in cash_px:
            cash *= cash_px[d] / cash_px[days[t - 1]]
        if cash_px and side > 0 and t > 0 and d in cash_px and days[t - 1] in cash_px:
            side *= cash_px[d] / cash_px[days[t - 1]]
        if cash_px and rsv and t > 0 and d in cash_px and days[t - 1] in cash_px:
            for r_ in rsv.values():
                r_[0] *= cash_px[d] / cash_px[days[t - 1]]
        if cash_rate and not st_["inq"] and cash > 0 and t > 0:
            cash *= 1 + cash_rate.get(d, 0.0) / 100 / 252
        if tax_mode == "tokutei":
            if ytax["y"] is None:
                ytax["y"] = d[:4]
            elif d[:4] != ytax["y"]:
                ref_ = year_end()
                ytax["y"] = d[:4]
                if ref_ > 0:
                    cash_add(ref_)
        if cc and calls and t > 0 and d[:7] != days[t - 1][:7]:   # 先月売ったコールを差金で決済
            for s, (n_, k_, prem_) in list(calls.items()):
                c_ = price(s, d)
                if c_ is None:
                    c_ = feats[s]["c"][-1] if d > feats[s]["date"][-1] else k_
                pay_ = n_ * max(0.0, c_ - k_)
                cash_sub(pay_ + tx(prem_ - pay_))
                if collect:
                    log.append((s, d, d, prem_ - pay_, "コールの決済"))
            calls.clear()
        # 0) 前の日の終値で決めた売りを寄り付きで（exit_fn の "open"・onk_fn の "open"・sell_open）
        for s, (why_, fr_) in list(psell.items()):
            o = price(s, d, "o")
            if s in active and o is not None:
                if fr_ >= 1.0 or why_ == "2倍":
                    sell(s, d, o, why_, fr_)
                else:
                    trim(s, d, o, why_, fr_)
                    psell.pop(s, None)
            elif s not in active:
                psell.pop(s, None)
        for s, fr_ in list(onk_psell.items()):
            o = price(s, d, "o")
            if s in onk and o is not None:
                sell_onk(s, d, o, fr_)
            elif s not in onk:
                onk_psell.pop(s, None)
        # 1) 寄り付き・指値の約定
        keep = []
        for s, kind, lim, exp in pending:
            if s in active or (len(active) >= slots and kind != "add"):
                continue
            if kind == "openat" and t < exp or kind == "opendate" and d < lim:
                keep.append((s, kind, lim, exp))
                continue
            o, l = price(s, d, "o"), price(s, d, "l")
            if o is None:
                continue
            if kind in ("openat", "opendate"):
                buy(s, d, o, t)
            elif kind == "hold":
                keep.append((s, kind, lim, exp))      # 終値で判定する（下の 2b）
            elif kind == "open":
                if gap_max is not None and lim > 0 and o > lim * (1 + gap_max):
                    frac_.pop(s, None)
                    if collect:
                        log.append((s, d, d, o / lim, "窓で見送り"))
                    continue
                fr = frac_.pop(s, 1.0)
                if fr >= 1.0:
                    buy(s, d, o, t)
                elif fr > 0:
                    basis = cash + sum(p["sh"] * p["px"] for p in active.values())
                    buy(s, d, o, t, amt=basis / slots * fr)
            elif kind == "half":
                basis = cash + sum(p["sh"] * p["px"] for p in active.values())
                buy(s, d, o, t, amt=basis / slots / 2)
            elif kind == "limit":
                if l <= lim:
                    buy(s, d, min(o, lim), t)
                elif t < exp:
                    keep.append((s, kind, lim, exp))
            elif kind == "confirm":
                keep.append((s, kind, lim, exp))      # 終値で判定する（下の 2b）
        pending = keep
        # 2) 終値で 2倍・損切り・時間・買い増し・上場廃止
        for s in list(active):
            p = active[s]
            c = price(s, d)
            if c is None:
                if d > feats[s]["date"][-1]:
                    sell(s, d, feats[s]["c"][-1], "上場廃止")
                continue
            if s in psell:
                continue
            k = pos[s][d]
            def out_(why, fr=1.0):
                if sell_open:
                    psell[s] = (why, fr)
                else:
                    sell(s, d, c, why, fr)
            if c >= x2_mult * p["px"]:
                fr2 = x2_frac if x2_fn is None else x2_fn(s, d, k, p)
                out_("2倍", fr2 if fr2 < 1.0 else 1.0)
                if fr2 < 1.0:
                    n_onk += 1
            elif stop is not None and c <= p["px"] * (1 - stop) and (stop_ok is None or stop_ok(s, p, d, k, t)):
                out_("損切り")
            elif exit_fn is not None and (ex_ := exit_fn(s, d, k, p, t)) is not None:
                if len(ex_) > 2 and ex_[2] == "open":
                    psell[s] = (ex_[0], ex_[1])
                elif ex_[1] >= 1.0:
                    sell(s, d, c, ex_[0])
                else:
                    trim(s, d, c, ex_[0], ex_[1])
            elif be_stop is not None and p.get("be") and (
                    c <= p["px"] * (1 + be_stop[2]) if be_stop[1] == "px" else feats[s]["ma50"][k] < 1.0):
                sell(s, d, c, "引き上げた損切り")
            elif t - p["t"] >= T and not (time_fn is not None and time_fn(s, p, d, k, t)):
                out_("時間")
            elif be_stop is not None and not p.get("be") and c >= p["px"] * (1 + be_stop[0]):
                p["be"] = True
            elif p.get("add") and c >= p["px"] * 1.10:
                # 残り半分（簡単のため、翌日の寄り付きでなく今日の終値で買う）
                basis = cash + sum(q["sh"] * q["px"] for q in active.values())
                buy(s, d, c, p["t"], amt=basis / slots / 2)
        # 2b) confirm: 合図の翌日の終値が合図の日の終値より高ければ、次の日の寄り付きで買う
        keep = []
        for q in pending:
            if q[1] == "confirm":
                c = price(q[0], d)
                if c is not None and c > q[2]:
                    keep.append((q[0], "open", 0, t + 1))
            elif q[1] == "hold":   # hold3: 3日続けて終値が合図の日の終値以上なら翌朝に買う
                c = price(q[0], d)
                if c is None or c < q[2]:
                    continue
                keep.append((q[0], "open", 0, t + 1) if t >= q[3] else q)
            else:
                keep.append(q)
        pending = keep
        eqc_ = {}
        def eq_now():   # その日の終値での資産（onk_fn の比重の計算用）
            if "v" not in eqc_:
                v_ = cash + side + sum(r_[0] for r_ in rsv.values())
                for s_, p_ in active.items():
                    c_ = price(s_, d)
                    v_ += p_["sh"] * (c_ if c_ is not None else feats[s_]["c"][-1])
                for s_, sh_ in onk.items():
                    c_ = price(s_, d)
                    v_ += sh_ * (c_ if c_ is not None else feats[s_]["c"][-1])
                eqc_["v"] = v_
            return eqc_["v"]
        for s in list(onk):
            if d > feats[s]["date"][-1]:
                c = feats[s]["c"][-1]
                if tax_mode == "tokutei":
                    pr_ = onk[s] * c * (1 - COST)
                    cash_add(pr_ - tx(pr_ - onk[s] * onk_px[s]))
                else:
                    cash_add(onk[s] * c * (1 - COST) * (1 - TAX))
                del onk[s]
            elif onk_fn is not None:
                k_ = pos[s].get(d)
                if k_ is None or s in onk_psell:
                    continue
                c = feats[s]["c"][k_]
                if s not in onk_t0:
                    onk_t0[s], onk_peak[s], onk_st[s] = t, c, {}
                onk_peak[s] = max(onk_peak[s], c)
                r_ = onk_fn(s, d, k_, {"t0": onk_t0[s], "px": onk_px[s], "peak": onk_peak[s], "t": t, "eq": eq_now,
                                       "st": onk_st[s], "sh": onk[s]})
                if isinstance(r_, tuple):
                    if r_[0] > 0:
                        onk_psell[s] = r_[0]
                elif r_ and r_ > 0:
                    sell_onk(s, d, c, r_)
                    eqc_.clear()
            elif onk_exit is not None:
                k_ = pos[s].get(d)
                if k_ is None:
                    continue
                kind_, x_ = onk_exit
                f_ = feats[s]
                hit_ = (f_["hi52"][k_] <= 1 - x_) if kind_ == "hi52" else (f_["ma200r"][k_] < 1.0)
                if hit_:
                    c = f_["c"][k_]
                    proceeds = onk[s] * c * (1 - COST)
                    net_ = proceeds - TAX * max(0.0, proceeds - onk[s] * onk_px[s])
                    if onk_back is not None:
                        if qtax:
                            net_ *= 1 - COST
                        r_ = rsv.setdefault(s, [0.0, 0.0])
                        r_[0] += net_
                        r_[1] += net_
                    elif onk_side:
                        side += net_
                    else:
                        cash_add(net_)
                    if collect:
                        log.append((s, d, d, c / onk_px[s], "恩株の売り"))
                    del onk[s]
        for s in list(rsv):   # 買い戻し（その日に売った銘柄は、条件が両立しないので同じ日に買い戻すことはない）
            k_ = pos[s].get(d)
            if k_ is None:
                continue
            f_ = feats[s]
            if (f_["nh"][k_] if onk_back == "nh" else f_["ma200r"][k_] > 1.0):
                amt_, b_ = rsv.pop(s)
                net_ = amt_ * (1 - COST) - TAX * max(0.0, amt_ - b_) if qtax else amt_
                px_ = f_["c"][k_] * (1 + COST)
                sh_ = net_ / px_
                prev = onk.get(s, 0.0)
                onk_px[s] = (prev * onk_px.get(s, px_) + sh_ * px_) / (prev + sh_)
                onk[s] = prev + sh_
                if collect:
                    log.append((s, d, d, f_["c"][k_], "恩株の買い戻し"))
        # 3) 合図
        today = [s for s in sig_by_day.get(d, ()) if s not in active and not any(q[0] == s for q in pending)] if t > st_["skip"] else []
        rnd.shuffle(today)
        if order != "random":
            key = {"mom_desc": ("r126", -1), "mom_asc": ("r126", 1), "rev_desc": ("rev", -1), "vol_asc": ("r21", 1)}[order]
            def kv(x):
                v = feats[x][key[0]][pos[x][d]]
                return 9e9 if v != v else key[1] * v
            today.sort(key=kv)
        if filt_fn is not None:
            today = [x for x in today if filt_fn(x, d)]
        if order_fn is not None:
            today.sort(key=lambda x: order_fn(x, d))
        free = slots - len(active) - sum(1 for q in pending if q[1] != "add")
        for s in today:
            if free <= 0 and rot is not None and active:
                worst = min(active, key=lambda x: (price(x, d) or active[x]["px"]) / active[x]["px"])
                wc = price(worst, d)
                if wc is not None and wc / active[worst]["px"] - 1 < rot:
                    sell(worst, d, wc, "乗り換え")
                    free += 1
            if free <= 0:
                break
            c = price(s, d)
            if wait_fn is not None:
                w_ = wait_fn(s, d)
                if w_ == "skip":
                    continue
                if w_:
                    pending.append((s, "opendate", w_, t + 400))
                    free -= 1
                    continue
            if entry == "open":
                pending.append((s, "open", c if gap_max is not None else 0, t + 1))
                if size_fn is not None:
                    frac_[s] = size_fn(s, d)
            elif entry == "close":
                if size_fn is not None:
                    fr = size_fn(s, d)
                    if fr <= 0:
                        continue
                    if fr < 1.0:
                        basis = cash + sum(p["sh"] * p["px"] for p in active.values())
                        buy(s, d, c, t, amt=basis / slots * fr)
                    else:
                        buy(s, d, c, t)
                else:
                    buy(s, d, c, t)
                eqc_.clear()
            elif entry.startswith("delay"):
                pending.append((s, "openat", 0, t + int(entry[5:])))
            elif entry == "hold3":
                pending.append((s, "hold", c, t + 3))
            elif entry == "half":
                pending.append((s, "half", 0, t + 1))
            elif entry == "dip5":
                pending.append((s, "limit", c * 0.95, t + 10))
            elif entry == "dip10":
                pending.append((s, "limit", c * 0.90, t + 20))
            elif entry.startswith("dip") and "_" in entry:   # 2026-11-08: "dipX_N" = N取引日以内に合図の日の終値の −X% まで下がったら買う（指値）
                x_, n_ = entry[3:].split("_")
                pending.append((s, "limit", c * (1 - int(x_) / 100), t + int(n_)))
            elif entry == "confirm":
                pending.append((s, "confirm", c, t + 1))   # 翌日の終値で判定
            free -= 1
        # 4) 待っているQQQの損切り・買い直し・損切りの後の現金（その日の終値）
        if cash_px and d in cash_px:
            q = cash_px[d]
            if st_["inq"]:
                st_["qpeak"] = q if st_["qpeak"] is None else max(st_["qpeak"], q)
                if qstop and cash > 0:
                    x_, md_ = qstop
                    hit = (cash <= st_["qB"] * (1 - x_)) if md_ == "cost" else (q <= st_["qpeak"] * (1 - x_))
                    if hit:
                        st_["qstopped"] = True
                        st_["nq"] += 1
                        if collect:
                            log.append(("QQQ", d, d, cash / st_["qB"] if st_["qB"] else 1.0, "QQQの損切り"))
            elif st_["qstopped"] and q_up(d):
                st_["qstopped"] = False
            want = (not st_["qstopped"]) and t > st_["off"] and (q_want is None or q_want(d))
            if want != st_["inq"]:
                if not want:   # QQQを全部売って現金に
                    if qtax and cash > 0:
                        cash -= tx(cash - st_["qB"]) + cash * COST
                    st_["inq"], st_["qB"], st_["qpeak"] = False, 0.0, None
                else:          # 現金でQQQを買う
                    if qtax:
                        cash *= 1 - COST
                    st_["inq"], st_["qB"], st_["qpeak"] = True, cash, q
        # 5) 年末の損出し（tokutei のときだけ）: 12月の最後の取引日に、含み損を確定させて同じ値で持ち直す（売りと買いの手数料）
        if harvest and tax_mode == "tokutei" and t + 1 < len(days) and days[t + 1][:4] != d[:4]:
            due_ = 0.0
            for s, p in active.items():
                c = price(s, d)
                if c is not None and c * (1 - COST) < p["px"]:
                    v_ = p["sh"] * c
                    due_ += tx(v_ * (1 - COST) - p["sh"] * p["px"])
                    p["px"] = c * (1 + COST)
                    p["sh"] = v_ * (1 - COST) / p["px"]
            for s in list(onk):
                c = price(s, d)
                if c is not None and c * (1 - COST) < onk_px[s]:
                    v_ = onk[s] * c
                    due_ += tx(v_ * (1 - COST) - onk[s] * onk_px[s])
                    onk_px[s] = c * (1 + COST)
                    onk[s] = v_ * (1 - COST) / onk_px[s]
            if st_["inq"] and cash > 0 and cash * (1 - COST) < st_["qB"]:
                due_ += tx(cash * (1 - COST) - st_["qB"])
                cash *= (1 - COST) ** 2
                st_["qB"] = cash
            if due_ < 0:
                cash_add(-due_)
            elif due_ > 0:
                cash_sub(due_)
        # 6) カバードコール（cc）: 毎月の最初の取引日に、恩株の一部に1か月先のコールを売る（近似）
        if cc and onk and (t == 0 or d[:7] != days[t - 1][:7]):
            kx_, fr_, iv_ = cc
            r_ = (irx or {}).get(d, 2.0) / 100
            for s, sh in onk.items():
                k_ = pos[s].get(d)
                if k_ is None or s in calls:
                    continue
                sig_ = feats[s]["vol60"][k_] * iv_
                if not sig_ == sig_ or sig_ <= 0:
                    continue
                S_ = feats[s]["c"][k_]
                K_ = S_ * (1 + kx_)
                T_ = 21 / 252
                d1 = (math.log(S_ / K_) + (r_ + sig_ * sig_ / 2) * T_) / (sig_ * math.sqrt(T_))
                d2 = d1 - sig_ * math.sqrt(T_)
                N_ = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
                prem_ = (S_ * N_(d1) - K_ * math.exp(-r_ * T_) * N_(d2)) * sh * fr_
                calls[s] = (sh * fr_, K_, prem_)
                cash_add(prem_)
        eq = cash + side + sum(r_[0] for r_ in rsv.values())
        for s, p in active.items():
            c = price(s, d)
            eq += p["sh"] * (c if c is not None else feats[s]["c"][-1])
        for s, sh in onk.items():
            c = price(s, d)
            eq += sh * (c if c is not None else feats[s]["c"][-1])
        for s, (n_, k_, prem_) in calls.items():   # 売っているコールの今の価値（行使したときの差額）を引く
            c = price(s, d)
            eq -= n_ * max(0.0, (c if c is not None else feats[s]["c"][-1]) - k_)
        curve.append(eq)
    if tax_mode == "tokutei" and ytax["y"] is not None and curve:
        curve[-1] += year_end()
    return {"curve": curve, "n_onk": n_onk, "log": log, "onk": onk, "nq": st_["nq"]}


def metrics(curve, days):
    import datetime as dt
    yrs = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days / 365.25
    peak = mdd = 0.0
    for v in curve:
        peak = max(peak, v)
        mdd = max(mdd, 1 - v / peak)
    return (curve[-1] / curve[0]) ** (1 / yrs) - 1, mdd
