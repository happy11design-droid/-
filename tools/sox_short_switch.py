#!/usr/bin/env python3
"""SOXの指数で、下げの合図（下向きの50日線・200日線の下）の間に現金・空売りに切り替えた場合（1995年〜、2026-12-03 ユーザーの指示「空売りしていれば大儲けしているのでは？儲からないなら何故儲からないのか確認して」）
使い方: python3 tools/sox_short_switch.py（~/.cache/stock_backtest/long/index/^SOX_full.json と ^IRX_full.json を使う。先に backtest_cache.py restore）
引けで合図を判定し、翌日の寄り付きで切り替える。片道0.1%、空売りの貸株料 年1%、現金は短期国債の利息"""
import json,os,statistics as st
L=os.path.expanduser('~/.cache/stock_backtest/long/index')
f=[x for x in os.listdir(L) if x.startswith('^SOX')][0]
rows=json.load(open(os.path.join(L,f)))
rows=[r for r in rows if r[4]]
D=[r[0] for r in rows]; O=[r[1] or r[4] for r in rows]; C=[r[4] for r in rows]
irx={r[0]:r[4]/100/252 for r in json.load(open(os.path.join(L,'^IRX_full.json')))}
def sma(n):
    out=[None]*len(C); s=0
    for i,c in enumerate(C):
        s+=c
        if i>=n: s-=C[i-n]
        if i>=n-1: out[i]=s/n
    return out
m50,m200=sma(50),sma(200)
dn50=[i>=60 and m50[i] and m50[i-10] and C[i]<m50[i] and m50[i]<m50[i-10] for i in range(len(C))]
dn200=[i>=220 and m200[i] and m200[i-20] and C[i]<m200[i] and m200[i]<m200[i-20] for i in range(len(C))]
COST=0.001; BORROW=0.01/252
def run(sig, mode, lo, hi):
    """sig[i]: 下げの合図（引けで判定、翌日の寄り付きから）。mode: hold=いつも買い, cash=合図の間は現金, short=合図の間は空売り, shortonly=合図の間だけ空売り（ほかは現金）"""
    idx=[i for i,d in enumerate(D) if lo<=d<=hi]
    eq=1.0; peak=1.0; mdd=0; pos=None  # +1 long, -1 short, 0 cash
    for a,i in enumerate(idx):
        if a==0: 
            pos = 0; prev=i; continue
        p=i-1
        want = {"hold":1,"cash":(0 if sig[p] else 1),"short":(-1 if sig[p] else 1),"shortonly":(-1 if sig[p] else 0)}[mode]
        # 前の日の引けから今日の寄り付きまでは前のポジション、寄り付きで切り替え、寄り付きから引けまでは新しいポジション
        r1 = O[i]/C[p]-1; r2 = C[i]/O[i]-1
        cash_r = irx.get(D[p],0)
        def step(pos_, r): return 1 + (pos_*r if pos_!=0 else 0) + (cash_r/2 if pos_<=0 else 0) - (BORROW/2 if pos_<0 else 0)
        eq*=step(pos,r1)
        if want!=pos:
            eq*=(1-COST*abs(want-pos)); pos=want
        eq*=step(pos,r2)
        peak=max(peak,eq); mdd=max(mdd,1-eq/peak)
    yrs=(len(idx))/252
    return eq**(1/yrs)-1, mdd, eq-1
print("SOXの指数", D[0], "〜", D[-1])
for lab,lo,hi in [("1995〜2026/11","1995-01-03","2026-12-31"),("1995〜2014","1995-01-03","2014-12-31"),("2015〜2026/11","2015-01-02","2026-12-31"),("2000-03〜2002-10","2000-03-10","2002-10-09"),("2022年","2022-01-03","2022-12-30"),("2026-10-01〜","2026-10-01","2026-12-31")]:
    out=[]
    for nm,sig,mode in [("持ちっぱなし",dn50,"hold"),("50日線: 下げは現金",dn50,"cash"),("50日線: 下げは空売り",dn50,"short"),("50日線: 下げの間だけ空売り",dn50,"shortonly"),("200日線: 下げは現金",dn200,"cash"),("200日線: 下げは空売り",dn200,"short"),("200日線: 下げの間だけ空売り",dn200,"shortonly")]:
        c,m,t=run(sig,mode,lo,hi)
        out.append(f"{nm} {c*100:+.1f}%/{m*100:.0f}%" if lo<"2026" and hi>"2003" else f"{nm} 損益{t*100:+.0f}%")
    print(lab,"|"," | ".join(out))
on=[D[i] for i in range(len(D)) if dn50[i] and D[i]>="2026-09-01"]
print("2026年9月〜で50日線の下げの合図の日:", on[:3], "…", on[-2:], len(on))

print("\n下げの合図（50日線）の翌日のSOXの1日の値動き（引け→引け）")
for lab,lo,hi in [("1995〜2026","1995-01-03","2026-12-31"),("2000-03〜2002-10","2000-03-10","2002-10-09"),("2022年","2022-01-03","2022-12-30")]:
    a=[C[i]/C[i-1]-1 for i in range(1,len(C)) if lo<=D[i]<=hi and dn50[i-1]]
    b=[C[i]/C[i-1]-1 for i in range(1,len(C)) if lo<=D[i]<=hi and not dn50[i-1]]
    tot_a=1
    for x in a: tot_a*=1+x
    print(f"{lab}: 合図の翌日 {len(a)}日 平均{st.mean(a)*100:+.3f}% 1日の値動きの大きさ{st.pstdev(a)*100:.2f}% 累計{(tot_a-1)*100:+.0f}% | ほかの日 {len(b)}日 平均{st.mean(b)*100:+.3f}% 大きさ{st.pstdev(b)*100:.2f}%")
# 合図が出た回数（切り替えの回数）
sw=sum(1 for i in range(1,len(D)) if dn50[i]!=dn50[i-1] and D[i]>="1995")
print("50日線の合図の切り替え", sw, "回（1995〜）")
