"""答え合わせ（2026-12-13、tools/recon_live_trades.py と一緒に使う）: バックテストの「空の枠から始めた資金」を、売買の一覧（買値・売値）と株価・QQQの値段だけから別に計算し直し、
バックテストの資金と一致するかを確かめる（待っている現金のQQQ・2倍ETF・手数料・最終日の数え方の確かめ）。
使い方: python3 tools/recon_resim.py EQ.json 形の名前 QQQに置くか(0/1) [乱数の番号（0から）…]
半分売り・かぶせ線で途中に売る売買や、テーマの外の乗り換え・異常の売りがある形では一致しないことがある（その売買の途中の値は数えていない）。"""
import json, sys, os

eqp, nm, use_q = sys.argv[1], sys.argv[2], sys.argv[3] == '1'
seeds = [int(x) for x in sys.argv[4:]] or [0]
E = json.load(open(eqp))
o = E[nm]
days = o['days']
P = os.path.expanduser('~/.cache/stock_backtest/prices/')
COST = 0.001
tab = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '新分析ツール', '2倍ETFの対応表.json'), encoding='utf-8'))
_px = {}


def px(sym):
    if sym not in _px:
        rows = json.load(open(P + sym + '.json'))
        _px[sym] = {r[0]: {k: x * (r[6] / r[4] if len(r) > 6 and r[4] else 1.0) for k, x in zip('ohlc', r[1:5])} for r in rows}
    return _px[sym]


q = px('QQQ')


def path(t):
    p = px(t['sym'])
    k0, k1 = days.index(t['in']), days.index(t['out'])
    pv = {}
    for k in range(k0, k1 + 1):
        d = days[k]
        if k == k1:
            pv[d] = (1 - COST) * t['xp'] / t['px'] * (1 - COST)
        else:
            pv[d] = (1 - COST) * p[d]['c'] / t['px']
    if t['L'] == 2:
        fee = -tab[t['sym']]['drag'] / 252
        e, pr, out = 1 - COST, 1 - COST, {}
        for d in sorted(pv):
            e = max(0.0, e * (1 + 2 * (pv[d] / pr - 1)) * (1 - fee))
            pr = pv[d]
            out[d] = e
        pv = out
    return pv


for sd in seeds:
    trs = [dict(zip(['in', 'out', 'why', 'sym', 'rule', 'L', 'x', 'szm', 'ret', 'px', 'xp'], x)) for x in o['live_trades'][sd]]
    for t in trs:
        t['pv'] = path(t)
    live = o['live'][sd]
    k_st = next(k for k, v in enumerate(live) if v is not None)
    d0 = days[k_st]
    cash, held, eqs = 1.0, [], {}
    for k in range(k_st + 1, len(days)):
        d, dp = days[k], days[k - 1]
        if use_q and cash > 0:
            cash *= q[d]['o'] / q[dp]['c']
        still = []
        for h in held:
            h['v'] = h['t']['pv'].get(d, h['v'])
            if h['t']['out'] == d:
                cash += h['size'] * h['v']
            else:
                still.append(h)
        held = still
        eq = cash + sum(h['size'] * h['v'] for h in held)
        # その日に買った売買（買う順番はバックテストの記録どおりでなくてよい: 同じ日の買いは同じ eq/4）
        for t in [t for t in trs if t['in'] == d]:
            size = min(eq / 4 * (t['szm'] or 1.0), cash)
            cash -= size
            if use_q:
                cash -= min(cash, size * COST)
            v0 = t['pv'][d]
            if t['out'] == d:
                cash += size * v0
                continue
            held.append({'t': t, 'size': size, 'v': v0})
        if use_q and cash > 0:
            cash *= q[d]['c'] / q[d]['o']
        eqs[d] = cash + sum(h['size'] * h['v'] for h in held)
    mine = eqs[days[-1]] - 1
    bt = live[-1] / live[k_st] - 1
    worst = max(abs(eqs[d] - live[k] / live[k_st]) for k, d in enumerate(days) if d in eqs)
    fd = next((d for k, d in enumerate(days) if d in eqs and abs(eqs[d] - live[k] / live[k_st]) > 5e-4), None)
    print("  最初にずれた日", fd, [(t["sym"], t["in"], t["out"], t["L"]) for t in trs if fd and (t["in"] == fd or t["out"] == fd)])
    print(f"乱数{sd + 1}通り目: 別に計算した {d0}→{days[-1]} の増減 {mine * 100:+.2f}%、バックテスト {bt * 100:+.2f}%、毎日の資金の差の最大 {worst * 100:.2f}pt")
