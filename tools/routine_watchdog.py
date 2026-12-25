#!/usr/bin/env python3
"""毎朝のRoutineが動いたかの点検（2026-12-25 ユーザーの指示「二度とこのようなことが起きないように」）

使い方:
  python3 tools/routine_watchdog.py [--days 10] [--now YYYY-MM-DDTHH:MM（日本時間。省略は今）] [--no-fetch] [--no-probe]

点検するもの（どれも、動かなかったことを本人が気づく前に知らせるため）:
  1. テーマ監視: 記録ブランチ claude/ecstatic-tesla-660dhs の テーマ監視/<日付>/record.json が、直近の平日すべてにあるか。
     あっても、候補の著者の判定が【未判定】のままなら「一部だけ」と出す
  2. 相場天気予報: 相場天気予報/<日付>.md が直近の平日すべてにあるか
  3. 週次レビュー: 直近の土曜の テーマ監視/週次レビュー/<日付>.md があるか
  4. 恩株ツール: ブランチ claude/onkabu-daily の 恩株ツール/通知/<日付>.md が直近の平日すべてにあるか
  5. NotebookLM用のVPS: 環境変数 NLM_VPS_CDP_BASE の https 版 /json/version がChromeの応答を返すか（証明書・接続・応答）
  6. 期限: 新分析ツール/期限一覧.json の期限が14日以内、または過ぎていて未対応（resolved でない）か

出力の1行目は「⚠️ 異常あり: N件」か「✅ 異常なし」。異常があれば終了コード1。
今日の分は、日本時間の7:40より前は点検しない（テーマ監視が7:15に始まり、終わるのに10分ほどかかるため）。
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.parse

REC = "origin/claude/ecstatic-tesla-660dhs"
ONK = "origin/claude/onkabu-daily"
JST = dt.timezone(dt.timedelta(hours=9))
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def git(*a):
    r = subprocess.run(["git", "-C", ROOT, "-c", "core.quotepath=false", *a], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def names(branch, path):
    out = git("ls-tree", "--name-only", branch, path + "/")
    return {x.rsplit("/", 1)[-1] for x in out.splitlines()} if out else set()


def weekdays(now, n, cutoff_today=(7, 40)):
    """日本時間の直近の平日 n 日（今日は7:40以降だけ入れる）"""
    out, d = [], now.date()
    if now.weekday() >= 5 or (now.hour, now.minute) < cutoff_today:
        d -= dt.timedelta(days=1)
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d)
        d -= dt.timedelta(days=1)
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=10)
    ap.add_argument("--now", default=None)
    ap.add_argument("--no-fetch", action="store_true")
    ap.add_argument("--no-probe", action="store_true")
    a = ap.parse_args()
    now = dt.datetime.fromisoformat(a.now).replace(tzinfo=JST) if a.now else dt.datetime.now(JST)
    if not a.no_fetch:
        git("fetch", "-q", "origin", "claude/ecstatic-tesla-660dhs", "claude/onkabu-daily")
    bad, warn, ok = [], [], []
    days = weekdays(now, a.days)
    iso = lambda d: d.isoformat()

    # 1. テーマ監視
    have = names(REC, "テーマ監視")
    miss = [d for d in days if iso(d) not in have]
    if miss:
        bad.append(f"テーマ監視の記録がない日（平日）: {'、'.join(f'{d.month}/{d.day}' for d in miss)}（記録ブランチ `テーマ監視/<日付>/` に無い。Routineが止まったか保存に失敗）")
    else:
        ok.append(f"テーマ監視: 直近{len(days)}平日すべて記録あり")
    part = []
    for d in days:
        if iso(d) in have:
            txt = git("show", f"{REC}:テーマ監視/{iso(d)}/record.json")
            try:
                r = json.loads(txt)
            except (TypeError, ValueError):
                part.append(f"{d.month}/{d.day}（record.jsonが読めない）")
                continue
            n_un = sum(1 for c in r.get("candidates", []) if c.get("verdict") == "未判定")
            if n_un:
                part.append(f"{d.month}/{d.day}（候補{n_un}件が著者の判定なし）")
    if part:
        warn.append("テーマ監視で著者の判定が取れていない日: " + "、".join(part))

    # 2. 相場天気予報
    have = {x.replace(".md", "") for x in names(REC, "相場天気予報")}
    miss = [d for d in days if iso(d) not in have]
    if miss:
        bad.append(f"相場天気予報の記録がない日（平日）: {'、'.join(f'{d.month}/{d.day}' for d in miss)}")
    else:
        ok.append("相場天気予報: 直近すべて記録あり")

    # 3. 週次レビュー（直近の土曜。土曜8:05＋10分以降に点検）
    sat = (now - dt.timedelta(days=(now.weekday() - 5) % 7)).date()
    if sat == now.date() and (now.hour, now.minute) < (8, 30):
        sat -= dt.timedelta(days=7)
    have = {x.replace(".md", "") for x in names(REC, "テーマ監視/週次レビュー")}
    if iso(sat) not in have:
        bad.append(f"週次レビューの記録がない: {sat.month}/{sat.day}（土）")
    else:
        ok.append(f"週次レビュー: {sat.month}/{sat.day} あり")

    # 4. 恩株ツール
    have = {x.replace(".md", "") for x in names(ONK, "恩株ツール/通知")}
    miss = [d for d in days if iso(d) not in have]
    if miss:
        bad.append(f"恩株ツールの通知がない日（平日）: {'、'.join(f'{d.month}/{d.day}' for d in miss)}")
    else:
        ok.append("恩株ツール: 直近すべて通知あり")

    # 5. NotebookLM用のVPS
    if not a.no_probe:
        base = os.environ.get("NLM_VPS_CDP_BASE", "")
        if not base:
            bad.append("NotebookLM用のVPS: 環境変数 NLM_VPS_CDP_BASE が設定されていない（環境「分析」の設定を確認）")
        else:
            url = base.replace("wss:", "https:", 1).rstrip("/") + "/json/version"
            r = subprocess.run(["curl", "-sS", "-m", "20", url], capture_output=True, text=True)
            host = urllib.parse.urlparse(url).hostname
            if r.returncode != 0:
                msg = (r.stderr.strip().splitlines() or ["不明"])[0]
                bad.append(f"NotebookLM用のVPS（{host}）に安全に接続できない: {msg}。テーマ監視は著者に送れない。GCPコンソールで `nlm-server` の状態（停止・削除・無料トライアルの終了）を確認")
            else:
                try:
                    v = json.loads(r.stdout)
                    ok.append(f"NotebookLM用のVPS: Chromeが応答（{v.get('Browser', '?')}）")
                except ValueError:
                    bad.append(f"NotebookLM用のVPS（{host}）が、Chrome以外の応答を返した（別のサーバーに変わった可能性）: {r.stdout[:60]!r}")

    # 6. 期限
    p = os.path.join(ROOT, "新分析ツール", "期限一覧.json")
    if os.path.exists(p):
        for e in json.load(open(p, encoding="utf-8")):
            if e.get("resolved"):
                continue
            left = (dt.date.fromisoformat(e["date"]) - now.date()).days
            if left < 0:
                bad.append(f"期限が過ぎている: {e['name']}（{e['date']}、{-left}日前）— {e.get('note', '')}")
            elif left <= 14:
                warn.append(f"期限が近い: {e['name']}（{e['date']}、あと{left}日）— {e.get('note', '')}")

    head = f"⚠️ 異常あり: {len(bad)}件" if bad else ("✅ 異常なし" + (f"（注意 {len(warn)}件）" if warn else ""))
    print(head + f"（{now.strftime('%Y-%m-%d %H:%M')} 日本時間に点検）")
    for x in bad:
        print(f"- ❌ {x}")
    for x in warn:
        print(f"- ⚠️ {x}")
    for x in ok:
        print(f"- ✅ {x}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
