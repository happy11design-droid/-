#!/usr/bin/env python3
"""バックテストのデータ（株価・業種・決算日）を作り直す・GitHubに保存する・戻す（2026-11-06 ユーザーの指示
「何度も検証で使うのだからどのセッションでも使用できるようきちんと保存して」）

データは ~/.cache/stock_backtest/ に置く（backtest_lib.DEFAULT_CACHE）。この場所はセッションの作業環境（コンテナ）の中にあり、
環境が入れ替わると消える。そこで、ファイルのまま GitHub のデータ用ブランチ（DATA_BRANCH）に普通のコミットで保存し、次のセッションで戻す。
（強制の上書きはしない。2回目以降の保存は変わった分だけが増える）

使い方:
  tools/backtest_cache.py restore            # GitHubから戻す（約1分）。バックテストを始める前にまずこれ
  tools/backtest_cache.py build              # インターネットから全部作り直す（約30〜60分）
  tools/backtest_cache.py refresh [--until YYYY-MM-DD]
                                             # 株価を最新に取り直す（until の日を含めない。米国の引け前は今日を入れない）
  tools/backtest_cache.py save               # 今のデータをGitHubのデータ用ブランチに足して保存（普通のコミット。ほかのセッションが保存したものは消さない）
  tools/backtest_cache.py status             # 今のデータの中身（銘柄数・最終日）
  tools/backtest_cache.py keep <ファイル>...  # 計算に時間のかかった結果（OPT_ROLL・OPT_EQDUMP などのjson）を results/ に入れる（次の save で保存される。1つ20MBまで）

作り直す中身（build）:
  1. S&P500の2015年以降の構成銘柄と日足（backtest_lib fetch）＋ SPY・QQQ・^VIX
  2. 時価総額10億ドル以上の米国株の業種（universe.json）と日足（theme_universe fetch）
  3. 指数・ETF（^GSPC・^SOX・^NDX・^TNX・SOXX・HYG・IEI・LQD・BKLN・業種ETF）と監視銘柄（テーマ監視銘柄.md）の日足
  4. universe.json にないS&P500の構成銘柄の業種（industry_extra.json。Yahoo から取れたものだけ）
  5. 過去の決算発表日（fetch_earnings_history）
  6. 恩株ツールの売上（SECの決算データ。backtest_onkabu_features fetch・onkabu_fund_predecessor）
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import backtest_lib as bl

CACHE = bl.DEFAULT_CACHE
DATA_BRANCH = "data/backtest-cache"
EXTRA = ["SPY", "QQQ", "^VIX", "^GSPC", "^SOX", "^NDX", "^IXIC", "^TNX", "^MOVE", "SOXX", "SMH", "TQQQ", "HYG", "IEI", "LQD", "BKLN", "JNK", "TLT",
         "XLE", "XLV", "XLU", "XLP", "XLF", "XLI", "XLB", "XLY", "XLK", "XLC", "XLRE"]


def run(cmd):
    print("$", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, cwd=ROOT)
    if r.returncode:
        print(f"（終了コード {r.returncode}。続ける）", flush=True)


def watch_syms():
    out = []
    for line in open(os.path.join(ROOT, "新分析ツール", "テーマ監視銘柄.md"), encoding="utf-8"):
        m = re.match(r"^\| ([A-Z][A-Z.]*) \|", line)
        if m:
            out.append(m.group(1))
    return sorted(set(out))


def _rows(path):
    try:
        return json.load(open(path))
    except Exception:
        return []


def looks_short(new_path, old_path):
    """新しく取った株価が、今ある株価より明らかに短いか（始まりが30日以上遅く、行数が半分未満）。
    2026-11-18 の refresh で、Yahoo が分割の直前の SNDK や、合併・買収の後の BKH・NWE・PCRX・PSKY に1〜4日分しか返さず、
    長い株価が上書きされて消えた（2026-11-20 に見つけた）。このときは今ある株価を残す"""
    new, old = _rows(new_path), _rows(old_path)
    if not old:
        return False
    if not new:
        return True
    late = dt.date.fromisoformat(new[0][0]) - dt.date.fromisoformat(old[0][0]) > dt.timedelta(days=30)
    return late and len(new) < 0.5 * len(old)


SHORT = []   # 短いデータが返ったため、取り直さずに残した銘柄


def fetch_syms(syms, force=False, until=None):
    os.makedirs(os.path.join(CACHE, "prices"), exist_ok=True)
    def one(s):
        p = os.path.join(CACHE, "prices", s + ".json")
        tmp = p + ".new"
        if os.path.exists(tmp):
            os.remove(tmp)
        if os.path.exists(p) and not force:
            return True
        ok = bl.fetch_one(s.replace(".", "-") if not s.startswith("^") else s, tmp)
        if not ok or not os.path.exists(tmp):
            return os.path.exists(p)
        if until:
            rows = [r for r in json.load(open(tmp)) if r[0] < until]
            json.dump(rows, open(tmp, "w"))
        if looks_short(tmp, p):
            SHORT.append(s)
            os.remove(tmp)
            return True
        os.replace(tmp, p)
        return True
    with ThreadPoolExecutor(8) as ex:
        ok = list(ex.map(one, syms))
    if SHORT:
        print(f"取り直しで短いデータが返ったため、前の株価を残した: {' '.join(sorted(SHORT))}", flush=True)
    return sum(ok), len(syms)


def cmd_build(a):
    t0 = time.time()
    os.makedirs(CACHE, exist_ok=True)
    run([sys.executable, "tools/backtest_lib.py", "fetch"])
    run([sys.executable, "tools/theme_universe.py", "fetch"])
    n, m = fetch_syms(EXTRA + watch_syms())
    print(f"指数・ETF・監視銘柄の日足 {n}/{m}", flush=True)
    # universe.json にない構成銘柄の業種
    uni = json.load(open(os.path.join(CACHE, "universe.json")))
    have = {os.path.basename(p)[:-5] for p in glob.glob(os.path.join(CACHE, "prices", "*.json"))}
    members = bl.load_members(CACHE)
    todo = sorted(s for s in members if s in have and s not in uni)
    sys.path.insert(0, HERE)
    import theme_universe as tu
    extra = {}
    with ThreadPoolExecutor(8) as ex:
        for s, p in zip(todo, ex.map(lambda s: tu.yahoo_profile(s.replace(".", "-")), todo)):
            if p and p["industry"]:
                extra[s] = p
    json.dump(extra, open(os.path.join(CACHE, "industry_extra.json"), "w"), ensure_ascii=False, indent=0)
    print(f"universe.json にない構成銘柄 {len(todo)} 銘柄のうち、業種が取れた {len(extra)}", flush=True)
    run([sys.executable, "tools/fetch_earnings_history.py"])
    run([sys.executable, "tools/backtest_onkabu_features.py", "fetch"])   # 恩株ツールの売上（SECの決算データ、S&P500の構成銘柄）
    run([sys.executable, "tools/onkabu_fund_predecessor.py"])          # ティッカーを変えた会社の、変更前の売上を足す
    trim_open_day()
    print(f"作り直し {time.time() - t0:.0f}秒", flush=True)
    cmd_status(a)


def open_day():
    """米国の引け（16:30 ET）前なら今日の日付（その日の行は途中の値なので入れない）、引け後なら None"""
    from zoneinfo import ZoneInfo
    now = dt.datetime.now(ZoneInfo("America/New_York"))
    return now.date().isoformat() if now.hour * 60 + now.minute < 16 * 60 + 30 else None


def trim_open_day():
    d = open_day()
    if not d:
        return
    n = 0
    for p in glob.glob(os.path.join(CACHE, "prices", "*.json")):
        rows = json.load(open(p))
        if rows and rows[-1][0] >= d:
            json.dump([r for r in rows if r[0] < d], open(p + ".new", "w"))
            os.replace(p + ".new", p)
            n += 1
    print(f"引け前のため {d} の行を外した: {n} 銘柄", flush=True)


WATCH_INDEX = ["SPY", "QQQ", "^GSPC", "^NDX", "^SOX", "SOXX", "^VIX", "^IRX"]


def watch_syms(rec_dir=None):
    """監視の87銘柄・指数と、毎朝の記録（record.json）に出た候補・保有の銘柄（2026-12-03: どのセッションでも候補の検証ができるように）"""
    import re as _re
    out = set(WATCH_INDEX)
    wl = os.path.join(ROOT, "新分析ツール", "テーマ監視銘柄.md")
    if os.path.exists(wl):
        for line in open(wl, encoding="utf-8"):
            m = _re.match(r"^\| ([A-Z][A-Z.]*) \|", line)
            if m:
                out.add(m.group(1))
    if rec_dir:
        for f in glob.glob(os.path.join(rec_dir, "**", "*.json"), recursive=True):
            try:
                r = json.load(open(f, encoding="utf-8"))
            except (ValueError, OSError):
                continue
            if isinstance(r, dict):
                for k in ("candidates", "holdings", "omitted"):
                    for c in r.get(k) or []:
                        if isinstance(c, dict) and c.get("sym"):
                            out.add(c["sym"])
    return sorted(out)


def cmd_refresh(a):
    syms = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(CACHE, "prices", "*.json")))
    if getattr(a, "watch", False) or getattr(a, "records", None):   # 2026-12-03: 監視銘柄と記録の銘柄だけ取り直す（数分）
        syms = watch_syms(a.records)
    until = a.until or open_day() or "9999-12-31"
    n, m = fetch_syms(syms, force=True, until=until)
    print(f"取り直し {n}/{m}（{until} より前まで）")
    cmd_status(a)


def cmd_status(a):
    ps = glob.glob(os.path.join(CACHE, "prices", "*.json"))
    last = {}
    for s in ("SPY", "^SOX", "NVDA"):
        p = os.path.join(CACHE, "prices", s + ".json")
        if os.path.exists(p):
            last[s] = json.load(open(p))[-1][0]
    files = {f: os.path.exists(os.path.join(CACHE, f)) for f in ("members.csv", "universe.json", "industry_extra.json", "earnings.json")}
    print(f"データ: {CACHE}  株価 {len(ps)} 銘柄、最終日 {last}、{files}")


def cmd_keep(a):
    d = os.path.join(CACHE, "results")
    os.makedirs(d, exist_ok=True)
    for f in a.files:
        if os.path.getsize(f) > 20 * 1024 * 1024:
            print(f"大きすぎるので入れない（20MB超）: {f}")
            continue
        shutil.copy2(f, os.path.join(d, os.path.basename(f)))
        print(f"results/ に入れた: {os.path.basename(f)}")


def git_url():
    return subprocess.run(["git", "remote", "get-url", "origin"], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def _clone(dst):
    """データ用ブランチを浅く取る。ブランチがまだなければ False"""
    for attempt in range(4):
        r = subprocess.run(["git", "clone", "-q", "--depth", "1", "--single-branch", "--branch", DATA_BRANCH, git_url(), dst],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return True
        if "not found" in (r.stderr or "").lower() or "couldn't find remote ref" in (r.stderr or "").lower():
            return False
        shutil.rmtree(dst, ignore_errors=True)
        time.sleep(2 ** (attempt + 1))
    sys.exit(f"GitHubのデータ用ブランチ {DATA_BRANCH} を取れませんでした")


# 2026-11-08: long（指数・経済指標の長い日足）・results（時間のかかった計算の結果）・news（過ぎた期間のニュースの見出し）も保存する
# （ユーザーの指示「全てのセッションで使用できるように保存して」）。*.pkl・*.new は保存しない（_merge_copy）


def _last_day(path):
    try:
        rows = json.load(open(path))
        return rows[-1][0] if rows else ""
    except Exception:
        return ""


def _merge_copy(src, dst):
    """src（このセッションのキャッシュ）を dst（ブランチの cache/）に足す。ブランチにだけあるファイルは消さない
    （2026-11-08: ほかのセッションが先に保存したデータを消さないため）。株価（prices/*.json）は、最終日が新しい方を残す。
    ただし、片方が明らかに短い（始まりが30日以上遅く行数が半分未満、looks_short）ときは長い方を残す（2026-11-20）"""
    n_new = n_upd = n_keep = n_short = n_fix = 0
    for root, dirs, files in os.walk(src):
        rel = os.path.relpath(root, src)
        os.makedirs(os.path.join(dst, rel), exist_ok=True)
        for f in files:
            if f.endswith((".pkl", ".new")):
                continue
            s_, d_ = os.path.join(root, f), os.path.join(dst, rel, f)
            if not os.path.exists(d_):
                n_new += 1
            elif rel == "prices" and f.endswith(".json") and looks_short(s_, d_):
                n_short += 1   # このセッションの株価が明らかに短い（Yahoo が途中から返した。2026-11-20）。ブランチの長い株価を残す
                continue
            elif rel == "prices" and f.endswith(".json") and looks_short(d_, s_):
                n_fix += 1     # ブランチの株価が明らかに短い（以前に短いデータで上書きされた）。このセッションの長い株価で直す
            elif rel == "prices" and f.endswith(".json") and _last_day(d_) > _last_day(s_):
                n_keep += 1   # ブランチの方が新しい株価
                continue
            elif open(s_, "rb").read() == open(d_, "rb").read():
                continue
            else:
                n_upd += 1
            shutil.copy2(s_, d_)
    print(f"足したファイル {n_new}、新しくしたファイル {n_upd}、ブランチの方が新しいので残した株価 {n_keep}"
          + (f"、このセッションの方が明らかに短いので残した株価 {n_short}" if n_short else "")
          + (f"、ブランチの短い株価を長い株価で直した {n_fix}" if n_fix else ""))


def cmd_save(a):
    """ファイルのまま（圧縮せず）データ用ブランチに普通のコミットで保存する。強制の上書きはしない（2回目以降は変わった分だけ増える）。
    2026-11-08: ブランチの今の中身に足す形にした（ほかのセッションが保存したデータを消さない）"""
    for attempt in range(3):
        tmp = tempfile.mkdtemp()
        try:
            repo = os.path.join(tmp, "repo")
            if not _clone(repo):
                os.makedirs(repo)
                subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
                subprocess.run(["git", "checkout", "-q", "--orphan", "data"], cwd=repo, check=True)
            dst = os.path.join(repo, "cache")
            _merge_copy(CACHE, dst)
            ps = glob.glob(os.path.join(dst, "prices", "*.json"))
            spy = os.path.join(dst, "prices", "SPY.json")
            man = {"saved_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "prices": len(ps),
                   "last_day": json.load(open(spy))[-1][0] if os.path.exists(spy) else None}
            json.dump(man, open(os.path.join(repo, "manifest.json"), "w"), ensure_ascii=False, indent=1)
            open(os.path.join(repo, "README.md"), "w", encoding="utf-8").write(
                "# バックテストのデータ（`tools/backtest_cache.py` が書くブランチ）\n\n"
                "`cache/` は ~/.cache/stock_backtest/ の中身（株価・業種・決算日・指数の長い日足・ニュースの見出し・計算の結果）。"
                "戻すのは `python3 tools/backtest_cache.py restore`、保存は `save`（ブランチの中身に足す。ほかのセッションが保存したものは消さない）。手で編集しない。\n")
            g = lambda *c: subprocess.run(["git", *c], cwd=repo, check=True)
            g("add", "-A")
            if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=repo).returncode == 0:
                print("変わったところがないので保存しない")
                return
            g("-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-q", "-m",
              f"バックテストのデータ（株価 {man['prices']} 銘柄、最終日 {man['last_day']}）")
            r = subprocess.run(["git", "push", "-q", git_url(), f"HEAD:refs/heads/{DATA_BRANCH}"], cwd=repo)
            if r.returncode == 0:
                print(f"保存しました: {DATA_BRANCH}（株価 {man['prices']} 銘柄、最終日 {man['last_day']}）")
                return
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        time.sleep(2 ** (attempt + 1))
    sys.exit("GitHubへの保存に3回失敗しました")


def cmd_restore(a):
    tmp = tempfile.mkdtemp()
    try:
        repo = os.path.join(tmp, "repo")
        if not _clone(repo):
            sys.exit(f"データ用ブランチ {DATA_BRANCH} がまだありません（build してから save）")
        man = json.load(open(os.path.join(repo, "manifest.json")))
        if os.path.exists(CACHE) and not a.keep:
            shutil.rmtree(CACHE)
        shutil.copytree(os.path.join(repo, "cache"), CACHE, dirs_exist_ok=True)
        print(f"戻しました: 保存 {man['saved_at']}、株価 {man['prices']} 銘柄、最終日 {man['last_day']}")
        cmd_status(a)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build")
    r = sub.add_parser("refresh")
    r.add_argument("--until", help="この日付より前の行だけ入れる（既定: 今日。米国の引け前に取ると今日の値が途中の値になるため）")
    r.add_argument("--watch", action="store_true", help="監視の87銘柄と指数だけ取り直す（全部は数十分かかる）")
    r.add_argument("--records", help="毎朝の記録（record.json）のディレクトリ。そこに出た候補・保有の銘柄も取り直す（--watch と一緒に使う）")
    sub.add_parser("save")
    rs = sub.add_parser("restore")
    rs.add_argument("--keep", action="store_true", help="今のデータを消さずに上書きする")
    sub.add_parser("status")
    k = sub.add_parser("keep")
    k.add_argument("files", nargs="+")
    a = ap.parse_args()
    {"build": cmd_build, "refresh": cmd_refresh, "save": cmd_save, "restore": cmd_restore, "status": cmd_status, "keep": cmd_keep}[a.cmd](a)


if __name__ == "__main__":
    main()
