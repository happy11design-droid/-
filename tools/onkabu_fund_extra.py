#!/usr/bin/env python3
"""恩株ツールの検証用に、SEC の決算データから株数・総資産・営業キャッシュフロー・設備投資・営業利益・減価償却を取る（2026-12-09）

ユーザーの指示「検証できてない案件は全て検証して」（reports/株ブログと投資記事からの改善策.md の O27〜O29・N28 は SEC の新しいデータが要る）。
キャッシュ（~/.cache/stock_backtest/onkabu_fund_extra/<銘柄>.json）になければ data.sec.gov から取って置き、あればそれを使う。
売上（onkabu_fund/）と同じ銘柄（onkabu_fund にある銘柄）だけ取る。

保存の形: {"key": [[提出日, 始まり（瞬間の値は ""）, 期末, 値], ...]}
  shares  … 発行済み株数（dei:EntityCommonStockSharesOutstanding、瞬間の値）と希薄化後の平均株数（期間の値）
  assets  … 総資産（瞬間の値）
  ocf     … 営業キャッシュフロー（期間の値。年初からの累計のことがある）
  capex   … 設備投資（期間の値）
  opinc   … 営業利益（期間の値）
  da      … 減価償却費（期間の値）

分割: 株数は提出した時点の単位なので、株価（分割に合わせて調整済み）と合わせるには、その後の分割の倍率を掛ける必要がある。
  --splits で Yahoo の chart API（events=split）から分割と最初の取引日を取り、onkabu_fund_extra/_splits.json に置く
  （{銘柄: {"splits": [[日, 倍率]], "first": 最初の取引日}}。取れない銘柄は null）

使い方: python3 tools/onkabu_fund_extra.py [--workers 3] [--splits]
"""
import argparse
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backtest_onkabu as ob
from backtest_lib import DEFAULT_CACHE

CONCEPTS = {
    "shares": ("dei/EntityCommonStockSharesOutstanding", "us-gaap/WeightedAverageNumberOfDilutedSharesOutstanding"),
    "assets": ("us-gaap/Assets",),
    "ocf": ("us-gaap/NetCashProvidedByUsedInOperatingActivities", "us-gaap/NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"),
    "capex": ("us-gaap/PaymentsToAcquirePropertyPlantAndEquipment", "us-gaap/PaymentsToAcquireProductiveAssets"),
    "opinc": ("us-gaap/OperatingIncomeLoss",),
    "da": ("us-gaap/DepreciationDepletionAndAmortization", "us-gaap/DepreciationAndAmortization", "us-gaap/DepreciationAmortizationAndAccretionNet"),
}


def facts_of(units):
    rows = []
    for u, fs in units.items():
        if not isinstance(fs, list):
            continue
        for f in fs:
            if f.get("filed") and f.get("val") is not None and f.get("end"):
                rows.append((f["filed"], f.get("start", ""), f["end"], f["val"]))
    return rows


def fetch_splits(a):
    import datetime as dt
    import subprocess
    from backtest_lib import UA
    src = os.path.join(DEFAULT_CACHE, "onkabu_fund")
    path = os.path.join(DEFAULT_CACHE, "onkabu_fund_extra", "_splits.json")
    have = json.load(open(path)) if os.path.exists(path) else {}
    syms = sorted(f[:-5] for f in os.listdir(src) if f.endswith(".json") and f[:-5] not in have)

    def one(sym):
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym.replace('.', '-')}?interval=1mo&range=max&events=split"
        for attempt in range(3):
            r = subprocess.run(["curl", "-sS", "--max-time", "30", "-A", UA, url], capture_output=True, text=True)
            try:
                res = json.loads(r.stdout)["chart"]["result"][0]
            except Exception:
                time.sleep(1 + attempt)
                continue
            ev = (res.get("events") or {}).get("splits", {})
            sp = sorted((dt.datetime.utcfromtimestamp(x["date"]).strftime("%Y-%m-%d"), x["numerator"] / x["denominator"]) for x in ev.values())
            ft = res.get("meta", {}).get("firstTradeDate")
            return sym, {"splits": sp, "first": dt.datetime.utcfromtimestamp(ft).strftime("%Y-%m-%d") if ft else None}
        return sym, None

    with ThreadPoolExecutor(a.workers) as ex:
        for sym, v in ex.map(one, syms):
            have[sym] = v
    json.dump(have, open(path + ".new", "w"))
    os.replace(path + ".new", path)
    print(f"分割: {len(have)} 銘柄（取れた {sum(1 for v in have.values() if v)}、分割あり {sum(1 for v in have.values() if v and v['splits'])}）")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--splits", action="store_true")
    a = ap.parse_args()
    if a.splits:
        return fetch_splits(a)
    src = os.path.join(DEFAULT_CACHE, "onkabu_fund")
    out_dir = os.path.join(DEFAULT_CACHE, "onkabu_fund_extra")
    os.makedirs(out_dir, exist_ok=True)
    syms = sorted(f[:-5] for f in os.listdir(src) if f.endswith(".json"))
    tick = json.loads(ob.sec_get("https://www.sec.gov/files/company_tickers.json"))
    cik = {v["ticker"].upper(): v["cik_str"] for v in tick.values()}

    def one(sym):
        path = os.path.join(out_dir, sym + ".json")
        if os.path.exists(path):
            return "あり"
        c = cik.get(sym.replace(".", "-").upper())
        res = {k: [] for k in CONCEPTS}
        if not c:
            json.dump(res, open(path, "w"))
            return "CIKなし"
        for key, tags in CONCEPTS.items():
            rows = []
            for tag in tags:
                t = ob.sec_get(f"https://data.sec.gov/api/xbrl/companyconcept/CIK{c:010d}/{tag}.json")
                time.sleep(0.12)
                if t:
                    rows += facts_of(json.loads(t).get("units", {}))
            res[key] = sorted(set(map(tuple, rows)))
        if not any(res.values()):   # companyconcept が空を返す会社（KOなど）は companyfacts から
            t = ob.sec_get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c:010d}.json")
            facts = json.loads(t or "{}").get("facts", {})
            for key, tags in CONCEPTS.items():
                rows = []
                for tag in tags:
                    tx, nm = tag.split("/")
                    rows += facts_of(facts.get(tx, {}).get(nm, {}).get("units", {}))
                res[key] = sorted(set(map(tuple, rows)))
        json.dump(res, open(path + ".new", "w"))
        os.replace(path + ".new", path)
        return "取得"

    t0 = time.time()
    with ThreadPoolExecutor(a.workers) as ex:
        out = list(ex.map(one, syms))
    n = {k: sum(1 for s in syms if json.load(open(os.path.join(out_dir, s + ".json"))).get(k)) for k in CONCEPTS}
    print(f"{len(syms)} 銘柄（取得 {out.count('取得')}・前からあり {out.count('あり')}・CIKなし {out.count('CIKなし')}）、"
          f"値のある銘柄の数: {n}、{time.time() - t0:.0f}秒")


if __name__ == "__main__":
    main()
