"""答え合わせ（改善のまとめ 5節7の4.、2026-12-13）: opt2 の OPT_EQDUMP（OPT_EQDUMP_ALL=1）の live_trades（OPT_EQDUMP_START の引けに空の枠から始めた売買）を、
株価・守りの合図の日（OPT_DUMPFLAGS）・決めた数え方（5節6）で確かめる。
確かめること: 買値（順張り・押し目は寄り付き、急落の底は合図の日の終値の2%下の指値か寄り付き）・損切り（買値×0.85、窓は寄り付き）・
損切りの値段に届いたのに売っていない日・株の損益＝売値÷買値×(1−0.1%)²−1・守りの日の保有2銘柄まで・4枠・同じ銘柄・同じ業種は2銘柄まで・
最終日の保有を最終日の終値で数える・始めた日より前の売買がない・守りの合図の前は今のルールと同じ売買。
使い方: python3 tools/recon_live_trades.py EQ.json FLAGS.json 今のルールの名前 確かめる形の名前 OUT.md"""
import json, sys, os, statistics as st
from collections import Counter, defaultdict

eqp, flp, REF, FORM, outp = sys.argv[1:6]
E = json.load(open(eqp))
FL = json.load(open(flp))
P = os.path.expanduser('~/.cache/stock_backtest/prices/')
COST = 0.001
_px = {}


def px(sym):
    if sym not in _px:
        rows = json.load(open(P + sym + '.json'))
        d = {}
        for r in rows:
            f = r[6] / r[4] if len(r) > 6 and r[4] else 1.0
            d[r[0]] = {'o': r[1] * f, 'h': r[2] * f, 'l': r[3] * f, 'c': r[4] * f, 'raw_c': r[4], 'f': f}
        _px[sym] = d
    return _px[sym]


days = E[REF]['days']
di = {d: k for k, d in enumerate(days)}
flag = set(FL[os.environ.get('RECON_FLAG', 'V60d10e20')])   # 守りの合図の名前（OPT_FLAGUNION の名前）
L = []
w = L.append
RN = {'V': '新高値V2', 'M': 'ミネルヴィニ', 'B': 'ボリンジャーIII（押し目）', 'C': '急落の底', 'S': 'SOXX', 'R': 'R'}
RS = {'stop': '損切り15%', 'rule': 'ルールの手じまい', 'abn': '異常の売り', 'open': '保有中'}


def short(nm):
    return nm.replace(REF, '今のルール') if nm != REF else '今のルール'


def tr(x):
    # [in, out, reason, sym, rule, L, outside, szm, ret, px, xp]
    return dict(zip(['in', 'out', 'why', 'sym', 'rule', 'L', 'x', 'szm', 'ret', 'px', 'xp'], x + [None] * (11 - len(x))))


def held_on(trs, d):   # その日の買いの後に持っている売買（その日に売ったものは除く。その日に買って売ったものは数える）
    return [t for t in trs if t['in'] <= d and (t['out'] is None or t['out'] > d or t['in'] == t['out'] == d)]


def chk_price(t):
    """買値・売値を株価で確かめる。返り値: 問題の文（なければ空）"""
    msg = []
    if t['px'] is None or t['sym'] not in os.listdir(P) and not os.path.exists(P + t['sym'] + '.json'):
        return msg
    p = px(t['sym'])
    b = p.get(t['in'])
    if not b:
        return [f"{t['sym']} 買った日 {t['in']} の株価がない"]
    if t['rule'] == 'C':   # 急落の底: 合図の日の終値の2%下の指値（3日間）
        k = di[t['in']]
        ok = abs(t['px'] - b['o']) < 1e-6 * b['o'] or any(
            abs(t['px'] - p[days[k - j]]['c'] * 0.98) < 1e-6 * t['px'] for j in (1, 2, 3) if days[k - j] in p)
        if not ok:
            msg.append(f"{t['sym']} 急落の底の買値 {t['px']:.2f} が寄り付き {b['o']:.2f} とも、前の1〜3日の終値の2%下とも合わない")
        if t['px'] > b['o'] * (1 + 1e-9):
            msg.append(f"{t['sym']} 急落の底の買値が寄り付きより高い")
        if b['l'] > t['px'] * (1 + 1e-9):
            msg.append(f"{t['sym']} 急落の底の買値 {t['px']:.2f} にその日の安値 {b['l']:.2f} が届いていない")
    else:
        if abs(t['px'] - b['o']) > 1e-6 * b['o']:
            msg.append(f"{t['sym']} {RN.get(t['rule'])} の買値 {t['px']:.2f} が寄り付き {b['o']:.2f} と違う")
    if t['out'] and t['xp'] is not None and t['why'] in ('stop', 'rule'):
        s_ = p.get(t['out'])
        fl = t['px'] * 0.85
        if t['why'] == 'stop':
            exp = min(s_['o'], fl) if t['out'] != t['in'] else fl
            if abs(t['xp'] - exp) > 1e-6 * exp:
                msg.append(f"{t['sym']} 損切りの売値 {t['xp']:.2f} が min(寄り付き, 買値×0.85)={exp:.2f} と違う")
            # 損切りより前に安値が損切りの値段に届いた日がないか
            k0, k1 = di[t['in']], di[t['out']]
            early = [days[k] for k in range(k0, k1) if p.get(days[k]) and p[days[k]]['l'] <= fl * (1 - 1e-9)]
            if early:
                msg.append(f"{t['sym']} 損切りの値段に {early[0]} に届いていたのに {t['out']} に売った")
        elif t['why'] == 'rule' and t['L'] == 1 and t['ret'] is not None:
            pass
    # 損切りで終わっていない売買で、保有中に安値が損切りの値段に届いた日がないか
    if t['why'] != 'stop' and t['px'] and t['rule'] != 'B':
        k0 = di[t['in']]
        k1 = di[t['out']] if t['out'] else len(days) - 1
        fl = t['px'] * 0.85
        hit = [days[k] for k in range(k0, k1) if p.get(days[k]) and p[days[k]]['l'] <= fl * (1 - 1e-9)]
        if hit:
            msg.append(f"{t['sym']} 安値が損切りの値段に {hit[0]} に届いたのに損切りになっていない（{RS.get(t['why'])}）")
    return msg


def ret_check(t):
    """株（1倍）で、売買が1回で終わる形なら、損益＝売値÷買値×(1−0.1%)²−1 になるはず"""
    if t['L'] != 1 or t['xp'] is None or t['px'] is None or t['ret'] is None or not t['out']:
        return None
    exp = t['xp'] / t['px'] * (1 - COST) ** 2 - 1
    return exp, t['ret']


for nm in (REF, FORM):
    o = E[nm]
    live = [[tr(x) for x in s] for s in o['live_trades']]
    w(f"\n## {short(nm)}\n")
    fin = [v[-1] / [x for x in v if x is not None][0] - 1 for v in o['live']]
    w(f"- 2026-10-02 の引けに空の枠から始めた資金の 12/11 までの増減: 乱数30通りの中央値 {st.median(fin)*100:+.1f}%（最良 {max(fin)*100:+.1f}%、最悪 {min(fin)*100:+.1f}%）")
    cnt = Counter((t['sym'], t['in']) for s in live for t in s)
    w(f"- 乱数30通りに出た売買: {len(cnt)} 種類（1通りあたり平均 {sum(len(s) for s in live)/30:.1f} 回）\n")
    w("### 乱数1通り目の売買（10/05〜12/11）\n")
    w("| 銘柄 | ルール | 2倍ETF | テーマの外 | 買った日 | 買値（元の株） | 売った日 | 売値（元の株） | 売った理由 | 損益（2倍ETFは2倍の値動き、手数料込み） | 30通りのうち同じ売買が出た数 |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    for t in sorted(live[0], key=lambda t: (t['in'], t['sym'])):
        w(f"| {t['sym']} | {RN.get(t['rule'], t['rule'])} | {'2倍' if t['L'] == 2 else ''} | {'外' if t['x'] else ''} | {t['in']} | "
          f"{t['px']:.2f} | {t['out'] or '—'} | {t['xp']:.2f} | {RS.get(t['why'], t['why'])} | {t['ret']*100:+.1f}% | {cnt[(t['sym'], t['in'])]}/30 |" if t['px'] is not None else
          f"| {t['sym']} | {t['rule']} | | | {t['in']} | — | {t['out']} | — | {t['why']} | {t['ret']} | |")
    # 確かめ
    probs, rets = [], []
    allt = {}
    for s in live:
        for t in s:
            allt[(t['sym'], t['in'], t['L'], t['out'], t['why'])] = t
    for t in allt.values():
        probs += chk_price(t)
        r = ret_check(t)
        if r:
            rets.append((t, r))
    bad_ret = [(t, r) for t, r in rets if abs(r[0] - r[1]) > 0.002]
    w(f"\n### 確かめ（{short(nm)}、乱数30通りに出た売買 {len(allt)} 本）\n")
    w(f"- 買値・売値・損切りの値段（株価の始値・安値・終値と照らす）: 問題 {len(probs)} 件" + ("" if not probs else "。" + "／".join(sorted(set(probs))[:20])))
    w(f"- 株（1倍）の売買 {len(rets)} 本の損益＝売値÷買値×(1−0.1%)²−1: 0.2pt より大きく違うもの {len(bad_ret)} 本"
      + ("（半分売り・かぶせ線などで途中に売った分があるもの: " + "、".join(f"{t['sym']} {t['in']} 計算 {r[0]*100:+.1f}%・バックテスト {r[1]*100:+.1f}%" for t, r in bad_ret[:10]) + "）" if bad_ret else ""))
    # 守りの日の保有2銘柄まで
    viol, nbuy_flag = [], 0
    for q, s in enumerate(live):
        for t in s:
            d = t['in']
            k = di[d]
            if days[k - 1] in flag:
                nbuy_flag += 1
                h = held_on(s, d)
                if len(h) > 2:
                    viol.append((q + 1, d, t['sym'], len(h)))
    w(f"- 守り（V60d10e20）の合図の翌日に買った売買: 乱数30通りで {nbuy_flag} 本。買った後に3銘柄以上持っていた日: {len(viol)} 件"
      + ("（" + "、".join(f"{q}通り目 {d} {sy} 保有{n}" for q, d, sy, n in viol[:10]) + "）" if viol else ""))
    # 同じ業種は2銘柄まで・同じ銘柄を2つ持たない・4枠
    over4, dup = [], []
    for q, s in enumerate(live):
        for d in sorted({t['in'] for t in s}):
            h = held_on(s, d)
            if len(h) > 4:
                over4.append((q + 1, d, len(h)))
            c_ = Counter(t['sym'] for t in h)
            if any(v > 1 for v in c_.values()):
                dup.append((q + 1, d))
    U_ = json.load(open(os.path.expanduser('~/.cache/stock_backtest/universe.json')))
    ind_ = lambda s_: (U_.get(s_) or {}).get('industry') if isinstance(U_.get(s_), dict) else U_.get(s_)
    ind3 = sum(1 for s in live for d in sorted({t['in'] for t in s}) if any(v > 2 for k, v in Counter(ind_(t['sym']) for t in held_on(s, d)).items() if k))
    w(f"- 4銘柄を超えて持った日: {len(over4)} 件、同じ銘柄を2つ持った日: {len(dup)} 件、同じ業種を3銘柄以上持った日: {ind3} 件")
    def is_open(t):
        return t['out'] == days[-1] and t['xp'] is not None and abs(t['xp'] - px(t['sym'])[days[-1]]['c']) < 1e-6 * t['xp']
    w(f"- 最終日（{days[-1]}）に持っている売買: 乱数1通り目で {sum(1 for t in live[0] if is_open(t))} 本。どれも最終日の終値で数えている（売った日＝最終日、売値＝最終日の終値）")
    early = [t for s in live for t in s if t['in'] < '2026-10-05']
    w(f"- 10/02 の引けより前に買った売買（空の枠から始めていない）: {len(early)} 本")

# 守りの合図が出る前（買う日が 11/02 より前）は、今のルールと同じ売買になるはず（違いは待っている現金のQQQだけ）
w("\n## 今のルールとの売買の違い\n")
first_flag_buy = min(days[di[d] + 1] for d in flag if d >= '2026-10-01')
same_before, diff_before, first_diff = 0, [], []
for q in range(30):
    a = sorted((x[3], x[0], x[1], x[2]) for x in E[REF]['live_trades'][q])
    b = sorted((x[3], x[0], x[1], x[2]) for x in E[FORM]['live_trades'][q])
    a0 = [x for x in a if x[1] < first_flag_buy]
    b0 = [x for x in b if x[1] < first_flag_buy]
    if a0 == b0:
        same_before += 1
    else:
        diff_before.append(q + 1)
    sa, sb = set(a), set(b)
    dd = sorted(x[1] for x in (sa ^ sb))
    if dd:
        first_diff.append(dd[0])
w(f"- 守りの合図で買いを止められる最初の日（{first_flag_buy}）より前に買った売買が今のルールと全部同じだった乱数: {same_before}/30"
  + (f"（違った乱数: {diff_before}）" if diff_before else ""))
w(f"- 今のルールと売買が最初に分かれた日: " + "、".join(f"{d}×{n}" for d, n in sorted(Counter(first_diff).items())))
q0a = {(x[3], x[0]): x for x in E[REF]['live_trades'][0]}
q0b = {(x[3], x[0]): x for x in E[FORM]['live_trades'][0]}
w("- 乱数1通り目で、今のルールだけにある売買: " + ("、".join(f"{k[0]} {k[1]}→{q0a[k][1]}（{q0a[k][8]*100:+.1f}%）" for k in sorted(set(q0a) - set(q0b), key=lambda k: k[1])) or "なし"))
w("- 乱数1通り目で、確かめる形だけにある売買: " + ("、".join(f"{k[0]} {k[1]}→{q0b[k][1]}（{q0b[k][8]*100:+.1f}%）" for k in sorted(set(q0b) - set(q0a), key=lambda k: k[1])) or "なし"))
open(outp, 'w').write("\n".join(L) + "\n")
print("\n".join(L))
