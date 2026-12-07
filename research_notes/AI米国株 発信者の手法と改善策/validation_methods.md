# AI支援（Claude Code／LLM）で株の戦略を研究するときの検証・過学習防止の手法（発信者・実務家の手法と、2つのツールへの当てはめ方）

調査日: 2026-12-07。一次資料（本人の記事・ドキュメント・論文・GitHub）を優先した。二次資料しかないものはそう書いた。
「Inferences」の節に、ユーザーのツール1（S&P500モメンタム「2倍株」、2015年以降のシグナルは約15〜100件、2015〜2020年は14件、1銘柄保有、年率と最大下落率が両方良くなるときだけルールを変える）とツール2（スイング戦略、変種を数百試し済み、PBO的な確認とローリング窓を一部使用）への当てはめ方を、試せる手順として書いた。

---

## 1. Dave Mabe の手順（トレード一覧を先に作る／「シグナル台帳」）

### Takeaway
Dave Mabeのやり方は「まず絞らずに広くバックテストし、1行が1トレードで、エントリー時点の特徴量を列に持つトレード一覧を書き出し、そのあとデータを見て、成績の悪いトレードを除く単一のルールを1回に1つずつ足す」というもの。各ルールの両側に全トレードの少なくとも33%が残ることを求める（既定値）。一方で「キリの良い数字に丸めると過学習を防げる」という考えは誤りだと明言しており、ここはtradermontyのスキルと正反対。「signal ledger」という呼び方と、「範囲全体で安定しているか」の公開された判定基準は、本人の資料では見つからなかった。

### Cited Findings
- 経歴: Trade-IdeasのCTOだったコンピュータ技術者。バックテストした戦略が自分の裁量トレードに勝ったことから、システムトレードに移った — [Chat With Traders #318](https://chatwithtraders.com/episode/318-dave-mabe)
- 番組の中で「バックテストの原則、サンプルの大きさ、よくある落とし穴」（18:40〜）と「トレード日誌、バックテストと実際の成績の突き合わせ」（22:17〜）を扱っている。ただし要約ページに中身は書かれていない — [Chat With Traders #318](https://chatwithtraders.com/episode/318-dave-mabe)
- 道具（MabeKit）は3つで、トレード用クライアント、**180を超える列・フィルターのライブラリ**、Strategy Cruncher。基本の流れは「最初はフィルターなし。どのトレードを除くかはCruncherで決める」 — [MabeKit (davemabe.com)](https://davemabe.com/)、[検索結果に出た説明](https://app.davemabe.com/buy/optimizer)
- ユーザーの言葉として紹介されている要約: 「広くバックテストし、データで最適化し、実際のトレードで確かめる」（"backtest wide, optimize with data, verify with real trades"）。宣伝の中の推薦文である点に注意 — [davemabe.com](https://davemabe.com/)
- **Cruncherの入力**: バックテストソフトから書き出したトレード一覧のCSV（例 `import.csv`）。Cruncherは各列を調べて、良いトレードと悪いトレードを分ける**単一のルール**（例 `Gap >= 1.7500`）を探す。どのルールも「Baseline（ルールを足す前の元のバックテスト）」と比べて判断する — [Cruncher Docs: Welcome](http://app.davemabe.com/docs/welcome-step-one)
- **Crunchの設定**: 最適化の指標は既定が「Profit」（各トレードの損益の大きさで重み付け）、もう1つは「Win Rate」。**Aggression Factorの既定は33**で、「ルールの両側それぞれが持つべきトレードの最小の割合（%）」を表す。値が大きいほど慎重。トレードの多い新しい戦略には大きい値を、成熟した戦略には小さい値を使う。「Keep Most Trades」モードは、除く数より残す数が多いルールだけを返す。**1回のcrunchで足す新しいルールは1つ**（各ルールは単独で測ったものだから）。CruncherはClaudeと接続でき、過去のレポートから設定を読んで次の実行の変更を提案できる — [Crunch Settings](https://app.davemabe.com/docs/crunch-settings)
- **MabeKit Score**（0〜100）は「そのフィルターがこの先も効き続ける見込み」の推定。利益はわざと入れていない。0点は、残るトレードが少なすぎて判断できないとき。決まった合格点はなく、比べるのは同じレポートの中だけ。「トレードが多く年数が長いほど、フィルターが実力を示す材料が増える」。**スコアはフィルターを見つけたのと同じトレードで測っているので、アウトオブサンプルの検証ではない。アウトオブサンプルは自分で検証すること**。計算式は公開されていない — [MabeKit Score docs](https://app.davemabe.com/docs/mabekit-score)
- **丸めについて（2025-07-15）**: 過学習を防ぐためにキリの良い数字を選ぶのは「round number fallacy（キリ番の誤り）」だという。例として、Cruncherが提案したgap 5.6を6に丸めるなら、同じ理屈で10に丸めてもよいことになる、と述べる。結論は「使うべき数字は、長い過去の期間で最適だと示された数字」 — [Less Precision to Avoid Curve Fitting?](https://davemabe.com/less-precision-to-avoid-curve-fitting)
- **過学習のやり方を皮肉った記事（2025-04-16）**。裏返すと避け方になる。トレードの少ないバックテスト、銘柄1つだけでのテスト、「自分なら取らなかった」として損失トレードを消す、少しでも良くなるルールはすべて足す、相対値ではなく生の値（相対出来高ではなく出来高）を使う、悪い日を資産曲線から消す — [How to Curve Fit](https://davemabe.com/how-to-curve-fit)
- **似たフィルターが2つあるとき（2026-07-14）**: 5日と10日の値幅のフィルターは資産曲線がほぼ同じで、相関も強い（同じことを測っている）。このときは**より直近を表す方（5日）**を選ぶ — [Recency Matters](https://davemabe.com/recency-matters)
- **期間を除いてよいかの判定**: 読者の例（SPYの日中、イン・サンプル 2002/6〜2014/12、アウトオブサンプル 2015/1〜、空売り側1,456トレード、aggression 33）について。2008年を除いて成績が**良くなる**なら、出来事として特定でき（金融危機）、繰り返しにくい場合に限って過学習ではないと判断した。しかし「期間を好きなだけ除いてよいのか？もちろんだめだ」とも書いている — [Strategy Cruncher Questions](https://davemabe.com/strategy-cruncher-questions)

### Inferences
- Mabeの方法をツール1に当てはめる手順（「シグナル台帳」）:
  1. 2015年以降の全シグナル（取っていないものも含め、1銘柄保有の制約がなければ出ていた候補まで）を1行1件で書き出す。列は、エントリー日、銘柄、エントリー時点で分かっている特徴（RS、50日線からの距離、出来高比、決算までの日数、指数の状態など）、結果（保有期間リターン、最大逆行、保有日数）、「1銘柄の制約のため実際は見送った」の印。
  2. 候補のフィルターは1回に1つだけ評価する。Aggression 33に合わせて、**フィルターの両側にそれぞれ全件の33%以上**が残るものだけを候補にする（シグナルが30件なら片側10件以上）。これより少ない件数を除くだけのフィルターは、判定できないものとして扱う。
  3. Mabe自身が書いているとおり、スコアはイン・サンプルなので、採用の判定は別の期間（例: 2015〜2020で見つけたら2021年以降で確かめる、またはその逆）で行う。
  4. 似たフィルターが複数あるときは、直近を表す方を選ぶ（Mabeの判断基準）。
- 丸めについては、Mabe（最適値をそのまま使う）とtradermonty（小数の閾値を減点する、2章）、Carver（パラメータの候補を {1,2,4,8,…} のような粗い格子に先に決めておく、3章）で意見が分かれる。どれとも矛盾しない形は、「**試す値の格子をデータを見る前に決めて記録する（事前登録）**」こと。後から丸めることには意味がない（Mabeの指摘）が、粗い格子を先に決めれば試す回数が減る（Carverの指摘）。
- ツール1は件数が少ない（2015〜2020で14件）ので、Mabeが警告している「トレードの少ないバックテスト」「銘柄の少ないテスト」にそのまま当たる。台帳はS&P500の全銘柄の候補シグナルまで広げて件数を増やすべき（5章の「広い母集団」と同じ考え）。

### Gaps
- 「signal ledger」という言葉をDave Mabeが使った例は見つからなかった（[検索](https://davemabe.com/) で該当なし）。依頼の「シグナル台帳」は、彼の「トレード一覧＋列ライブラリ＋Cruncher」の流れを指すものとして整理した。
- 「範囲全体で安定しているか」の判定方法（隣の値の成績、範囲の中の平らな部分）と、サンプル数の具体的な基準は、公開されたドキュメントでは見つからなかった。MabeKit Scoreの計算式も非公開。有料講座（Better Backtesting）・ポッドキャスト本編は確認できていない。
- 本は見つからなかった（Chat With Tradersのページにも本の記載はない）。

---

## 2. AI支援の研究の流れ（Moon DevのRBI、tradermontyのClaudeスキル、塩辛botterの「別のAIに厳しく監査させる」）

### Takeaway
3つとも「AIに大量の案を作らせる → 機械的なゲートでふるう → 別の目（別モデル・決まったチェックリスト・人間による手計算）で監査する」という形。実際の数字では、塩辛botterの例で300案のうち運用できたのは5（約1.7%）、別モデルの監査で約半分が落ちた。Moon DevのRBIは「目標リターンに届くまで最適化する」作りと説明されており、過学習を自分から招く設計なので、そのまま真似してはいけない例として扱うべき。

### Cited Findings
- **塩辛botter（shiokara_botter）**: Claude Codeに株・暗号資産のbotを300個作らせた。うち50はバックテスト失敗（データ不足など）、50はマイナス、200がプラス。そこから深く調べて運用に耐えると判断したのは20、実際に運用を始めたのは5 — [Zenn: 塩辛botter](https://zenn.dev/kobao/articles/64a72dc0167ca3)
- 同記事の手順: 各botについてユニバース・取引数・Sharpe・エッジの根拠を表にまとめさせ、統計的な有意性の検定もさせる。深く調べる段階で、データスヌーピング、直近の上昇相場（日本株・原油・金）へのフィッティング、インデックスに勝てないもの、既存戦略より劣るものを落とす — [Zenn](https://zenn.dev/kobao/articles/64a72dc0167ca3)
- **別モデルの監査**: アイデア出しはClaude Code（Opus）で行い、別モデル（GPT-5.X / Codex）に批判的・客観的に評価させる。**この工程で約半分の戦略が落ちた**。カスタムコマンドにして、結果を `codex-audit.md` に残す — [Zenn](https://zenn.dev/kobao/articles/64a72dc0167ca3)
- **リークの実例**: NR7を使ってSharpe 3.0を超えた戦略はリークだった。日米の時差は比較的よく扱われたが、日本株の前場・後場の概念はよく誤解された。Sharpeが極端に高いときに自動でセルフチェックさせる仕組み（SKILL化）を提案している — [Zenn](https://zenn.dev/kobao/articles/64a72dc0167ca3)
- **AIが疑似データを作る**: 日経平均の構成銘柄を「売買代金上位50」で代用するなど、AIは勝手に疑似データを作って検証することがある。プロンプトで禁止するか、使ったときは明示させる — [Zenn](https://zenn.dev/kobao/articles/64a72dc0167ca3)
- **人間による再計算**: 運用候補は必ず自分でNotebookを作り、AIに頼らずにバックテストする。最低限、期待値と損益曲線を自分で計算し、AIの結果と合うか確かめる（AIは手を抜いたり前提を誤解したりするため）。botごとにREADMEとTODOを置き、TODOがなくなるまで検証する。名前は連番ではなくpetname形式にする（指示ミスを防ぎ、ripgrepで探しやすい） — [Zenn](https://zenn.dev/kobao/articles/64a72dc0167ca3)
- **tradermonty / backtest-expert**（評価だけをするスキル。データの取得はしない）: 5つの軸を各20点、合計100点で採点する（サンプル数: 200件以上で満点、30件未満で0点 / 期待値: PF 1.5以上が健全 / リスク: 最大下落率20%未満が最良、50%以上で0点 / 頑健性: パラメータ4つ以下かつ10年以上が最良 / 執行の現実性: スリッページを試したか） — [Backtest Expert](https://tradermonty.github.io/claude-trading-skills/en/skills/backtest-expert)
- backtest-expertのゲート（この順で判定）: ①30件未満 → NOT_EVALUABLE（ほかのすべてより優先）、②期待値0以下か最大下落率50%以上 → REJECT、③自分の許容下落率を超える → RISK_LIMIT_EXCEEDED、④スリッページ未検証・5年未満・「勝率90%超かつ下落率5%未満」→ VALIDATION_REQUIRED。そのほかの赤信号はパラメータ7つ以上。ストレステストは、スリッページを想定の1.5〜2倍にする、パラメータを範囲で動かして「鋭い山ではなく平らな台地」を探す、ウォークフォワードでアウトオブサンプルがイン・サンプルの50%未満なら過学習の疑い。年ごとに見て、過半の年で期待値がプラスであること。最低30件、望ましいのは100件以上、高い確信には200件以上 — [Backtest Expert](https://tradermonty.github.io/claude-trading-skills/en/skills/backtest-expert)
- **tradermonty / edge-strategy-reviewer**（決まった手順で戦略案をふるうゲート）: 8つの基準 C1〜C8（エッジのもっともらしさ20、過学習リスク20、サンプルの十分さ15、相場局面への依存10、出口10、集中10、執行10、無効化条件5）。C1かC2がfailなら即REJECT。信頼度70以上でfailなしならPASS、35未満ならREJECT。C2は条件数（エントリー＋トレンドフィルター）が10を超えるとwarn、12を超えるとfail。**小数の閾値（例 RSI>33.5）1つにつき−10点**。C3は年間の機会が30回未満でwarn。`--bias-checklist` で、必須の偏りチェック項目に対応していない案はPASSからREVISEに下げる — [SKILL.md](https://raw.githubusercontent.com/tradermonty/claude-trading-skills/main/skills/edge-strategy-reviewer/SKILL.md)、[review_criteria.md](https://raw.githubusercontent.com/tradermonty/claude-trading-skills/main/skills/edge-strategy-reviewer/references/review_criteria.md)
- 同スキルの過学習チェックリスト: 条件10個以上は警告、12個以上は「ほぼ確実に過学習」。小数の閾値は過学習の疑い（RSI 30/70、50日線などキリの良い数字を推奨）。年間の機会が10回未満なら統計的に信頼できない（最低でも年30回を推奨）。損切りが15%より広い、リスクリワードが1.5未満、は赤信号 — [overfitting_checklist.md](https://raw.githubusercontent.com/tradermonty/claude-trading-skills/main/skills/edge-strategy-reviewer/references/overfitting_checklist.md)
- tradermontyのスキル群には、ブレッドス（market-breadth-analyzer）、Uptrend Ratio（uptrend-analyzer）、下落・調整の長さのヒストグラム（downtrend-duration-analyzer）、パラメータ調整が行き詰まったことを見つけて構造の違う案を出す strategy-pivot-designer、戦略リターンを基本の値動きと残りのエッジに分ける residual-edge-analyzer（HAC回帰、ローリングの安定性）、シグナル後の結果を記録・分析する signal-postmortem がある。READMEにはウォークフォワードの専用スキルの記載はない — [claude-trading-skills README](https://github.com/tradermonty/claude-trading-skills)
- **Moon Dev / RBIエージェント**: YouTube・PDF・文章から戦略をLLM（DeepSeekなど）で読み取り、`backtesting.py` のバックテストのコードを書かせる。research agentが `ideas.txt` を埋め続けて「RBIが永遠に回る」作り — [moon-dev-ai-agentsのフォークのREADME](https://github.com/yolojewjitsu/moon-dev-ai-agents)
- RBIは「リターン1%以上の戦略だけを保存し、**50%の目標リターンに届くよう最適化を試みる**」と説明されている。並列版（`rbi_agent_pp_multi.py`）は18スレッドで、20を超えるデータで検証する。ただし公式リポジトリは今回取得できず（`moondevonyt/moon-dev-ai-agents` は404）、ミラーと二次資料による — [Zelray/moondev（ミラー）](https://github.com/Zelray/moondev)、[gitee mirror](https://gitee.com/chenbin2121/moon-dev-ai-agents)、[jimmysong.io](https://jimmysong.io/ai/moon-dev-ai-agents)
- Moon Dev本人は、どんなにきれいな過去のバックテストも「ゴミを除くフィルター（garbage filter）」にすぎないと強調している、と紹介されている（二次資料） — [検索結果の要約元: jimmysong.io ほか](https://jimmysong.io/ai/moon-dev-ai-agents)
- 一般的な指摘: エージェントに「バックテストのリターンが最大の戦略を作れ」と指示すれば、そのとおりのものを作る — [dev.to (Austin Starks)](https://dev.to/austin_starks/your-ai-trading-bot-will-fail-because-its-optimizing-the-wrong-thing-heres-how-to-fix-it-p3k)
- 5つのエージェントによるレビューで、勝率60%でも構造的なリスクリワードの問題で実際は損失だと分かった例 — [DEV: Building an AI Trading Bot with Claude Code](https://dev.to/ji_ai/building-an-ai-trading-bot-with-claude-code-14-sessions-961-tool-calls-4o0n)

### Inferences
- ツール2（変種を数百試し済み）にそのまま使える監査の流れ:
  1. **監査役を分ける**: 変種を作ったセッション・モデルとは別のモデルまたは別のセッションに、コードとトレード一覧だけを渡し、「リーク・先読み・疑似データ・母集団の生存者バイアス・コストの見落とし」を探させる。結果は `codex-audit.md` のように変種ごとに残す（塩辛botterの方式）。
  2. **人間（または独立したスクリプト）で再計算**: 採用候補だけは、別に書いた最小のスクリプトで、期待値と資産曲線を計算し直して一致を確かめる。
  3. **決まった手順のゲート**: tradermontyのC2・C3のように、条件の数、年間の機会の数（ツール1は年平均でおそらく数回なので、tradermontyの基準なら「統計的に信頼できない」に当たる）、極端に良い成績（Sharpe 3超、勝率90%超かつ下落率5%未満）で自動的に「要検証」の印を付ける。
- Moon Devの「目標リターンに届くまで最適化する」は、DSR・Harvey-Liuの考え（4章）から見ると、試した回数Nを増やして最良値を選び続ける作りそのもの。ツール2で数百の変種を試した記録は、裏返せば「試行回数Nを数えて割り引く材料」になる（4章）。
- tradermontyの「30件未満は評価不能」を文字どおり当てはめると、ツール1の2015〜2020（14件）は評価できない範囲になる。期間ごとの「年率と最大下落率が両方良くなる」の判定を、この件数で行う限界を示している。

### Gaps
- 塩辛botterの監査プロンプトの全文と、チェック項目の一覧は記事に載っていない。X（旧Twitter）の投稿は今回確認していない。
- Moon Devの公式リポジトリの現在のコード（rbi_agent_v3など）は確認できなかった。「50%目標」「1%で保存」はミラーの記載。
- tradermontyのbias-checklistの中身（必須項目）は確認していない。

---

## 3. 昔からの頑健性の検証（Kevin Davey、Build Alpha、Rob Carver、ウォークフォワード、インキュベーション、ホールドアウト）

### Takeaway
具体的な数値がある手法は次のとおり。Build Alphaのパラメータ ±10% の近傍チェック（中央値・25パーセンタイルが赤字なら却下）、ノイズテスト（1,000本以上）、ランダムとの比較（最良のランダム戦略に勝つ）、1〜2本遅らせた執行のテスト。Daveyはトレードの並べ替え・リサンプルのモンテカルロ（2,500回、1年目の破産確率・下落率の中央値・リターン/下落率）と、実際にお金を入れずに動かすインキュベーション（本人のサイトでは3〜6か月）。Carverは「明示的・暗黙の・無意識のフィッティング」を区別し、試したアイデアを悪いものまで全部記録すること、パラメータを粗い格子に限ることを勧めている。

### Cited Findings
- **Davey / モンテカルロ**: 過去の各トレードの結果を「紙に書いて帽子に入れて引く」ように並べ替え・リサンプルし、何千本もの資産曲線を作る。見るのは最大下落率・年リターン・破産確率。合格の基準は自分で決めた目標と比べる — [KJ Trading Systems: Monte Carlo](https://kjtradingsystems.com/monte-carlo-simulation.html)
- Daveyの無料のスプレッドシートでは、破産確率は「1年目に決済済みの資産が指定した水準を下回る確率」、下落率の中央値は「**2,500回**のシミュレーションで、1年目の最大下落率がこれを超える確率が50%となる値」。リターン/下落率の比はカルマー比に近く、高いほど良い — [Davey freemc（Scribd）](https://www.scribd.com/document/494612404/freemc)
- **Davey / インキュベーション**: お金を入れずに**3〜6か月**動かし、毎月結果を過去の資産曲線につなげ、過去と後の成績に目に見える切れ目がないかを見る（日々の結果のヒストグラムで比べるのがより統計的） — [KJ Trading Systems](https://kjtradingsystems.com/monte-carlo-simulation.html)。ほかの資料では6〜12か月 — [IBKR Campus / Algo Advantage #036](https://www.interactivebrokers.com/campus/?p=249402)、4〜12週間（コード変更禁止） — [forex.in.rs（二次資料）](https://www.forex.in.rs/algorithmic-rules-blueprint) と食い違っている。本人のサイトの3〜6か月を優先するのがよい
- Daveyは、直近のデータの一定期間を「すぐ使えるインキュベーション」としてとっておき、その後に実時間のインキュベーションに進む（フォーラムのAMAの記述） — [NexusFi AMA](https://futures.io/trading-reviews-vendors/26335-kj-trading-systems-kevin-davey-ask-me-anything-ask-me-anything-5.html?nojs=1)
- Davey: イン・サンプルで1回だけ最適化して二度と見直さない「一発のウォークフォワード」も使う — [Algo Advantage #037](https://algoadvantage.substack.com/p/037-kevin-davey-ii-selecting-optimal)
- **Build Alpha / パラメータの入れ替え**: 各パラメータを約±10%動かす（RSI 14 → 13・14・15、損切り200 → 180〜220）。良い結果が平らに広がっていれば合格。**近傍の結果のばらつきが大きい、元のバックテストが近傍の中央値より大きく上にある、近傍の中央値または25パーセンタイルが赤字、のどれかなら却下** — [Build Alpha Robustness Testing Guide](https://www.buildalpha.com/robustness-testing-guide/)
- **Build Alpha / ノイズテスト**: 元の価格のOHLCを少しずつ変えた系列を1,000本以上作る（例: 始値の40%、高値の60%、安値の50%、終値の75%を、ATRの一定の割合まで変える）。それぞれで戦略を動かす。元のバックテストの周りに狭く集まっていれば良く、広くばらついて元のバックテストが上の端にあれば「嘘をつくバックテスト」 — [Build Alpha Guide](https://www.buildalpha.com/robustness-testing-guide/)。最大でATRの33%まで、のように上限を決められる — [Build Alpha Noise Test (blog)](https://buildalpha.blogspot.com/2019/09/noise-test.html)
- **Build Alpha / Vs Random**: 「実データにランダムなシグナル」「ランダムなデータに実際のシグナル」「両方ランダム」で、ランダムの中で最良の戦略を作り、**平均ではなく最良のランダム戦略に**、最適化したのと同じ指標で勝つことを求める（例: 3%または10%以上の差）。Jaffray Woodriff（QIM）の考えによる — [Build Alpha Guide](https://www.buildalpha.com/robustness-testing-guide/)
- **Build Alpha / その他**: ランダムなアウトオブサンプル（バーをランダムにイン・サンプルとアウトオブサンプルに分け、1,000回以上）、モンテカルロの置換検定（対数リターンを並べ替えた系列1,000本以上。例: 1,000本中12本が同等以上なら p=0.012）、Vs Others（SPYならQQQ・DIAでも試す）、合成データのストレステスト（過去より大きな下落・長い回復の系列だけを残して試す）、トレード一覧の並べ替え1,000回（最終利益は同じで最大下落率の分布を見る）、復元抽出のリサンプル、出口のパラメータをトレードごとにランダムに動かすモンテカルロ、**1〜2本遅らせたエントリー・エグジット**、約定価格を平均にする流動性テスト。ウォークフォワードは「価格の道筋を1本しか試さない」「分け目で長い移動平均がイン・サンプルのバーを使う」という弱点がある — [Build Alpha Guide](https://www.buildalpha.com/robustness-testing-guide/)
- **Build Alpha / Taguchiの考え**: きれいな道筋を1本試すのではなく、局面・ボラティリティ・スリッページ・開始日・小さなパラメータの変化をわざと加え、平均とばらつきの両方で判断する — [HackerNoon (Build Alpha創業者)](https://hackernoon.com/what-traders-can-steal-from-genichi-taguchi-about-robustness)
- **Rob Carver / 3種類のフィッティング**: ①明示的（自動で最良のパラメータを選ぶ。慎重に行えば過学習を避けられる）、②暗黙の（イン・サンプルとアウトオブサンプルの両方を見た後で決める）、③無意識の（バックテストの時点では知り得なかった知識を入れる。例: モメンタムが効くと知っているので A<B に限る） — [qoppac: The three kinds of overfitting](https://qoppac.blogspot.com/2015/11/the-three-kinds-of-overfitting.html)
- Carverの勧め: 自由度を減らす（A<B、B=k·A、またはAとBを {1,2,4,8,16,32,…,256} に限る。1銘柄で65,280通りのAとBは過学習の可能性が非常に高い）、資産クラスの中でパラメータを共有する、拡大窓またはローリング窓で「タイムマシンを使わない」、証拠が弱いときは変種にほぼ均等に配分し、強いときだけ良い方に傾ける。暗黙のフィッティングを避けるため、**悪かったものを含めて試したアイデアをすべて記録する**。t値が2.0未満の結果は除く（だいたい統計的に有意な水準）。30年以上のユーロドル金利先物のデータでも除外できた変種は一部だけで、数年分のメキシコペソでは最適値が他より良いという証拠は「ほとんどなかった」 — [qoppac](https://qoppac.blogspot.com/2015/11/the-three-kinds-of-overfitting.html)
- Carverの本の要約（二次資料）: ルールの区別は、相関が高く、かつSharpeの差が大きいときでないと難しい。同じルールを全銘柄に使うのでSharpeの差が見やすくなる — [the7circles.uk](https://the7circles.uk/?p=29002)
- **ホールドアウトは一度だけ**: Arnott・Harvey・Markowitzのプロトコルは「本当のアウトオブサンプルは実際の売買でしか得られないことを理解しているか」「イン・サンプルのモデルを、後でアウトオブサンプルに合わせて直す（アウトオブサンプルの繰り返し）リスクをなくす手順があるか」を必須の確認項目にしている — [A Backtesting Protocol in the Era of Machine Learning (JFDS 2019)](https://people.duke.edu/~charvey/Research/Published_Papers/P138_A_backtesting_protocol.pdf)
- Build Alphaのイン・サンプル／アウトオブサンプルの例は、70%で作って最後の30%で1回だけ試す — [Build Alpha Guide](https://www.buildalpha.com/robustness-testing-guide/)

### Inferences
- ツール1への当てはめ（試せる手順）:
  1. **近傍チェック（Build Alpha方式）**: 採用中・候補のパラメータ（RSの順位の閾値、指値の「2%下」、「3日間」など）を±10%（整数なら±1段）動かした全組み合わせで、年率と最大下落率を出す。採用の条件に「近傍の中央値・25パーセンタイルの年率が今のルールより良い」を足す。点の値だけで「両方良くなった」とは判定しない。
  2. **遅らせた執行のテスト**: エントリーを1日・2日遅らせても、年率と最大下落率の順位が今のルールより上かを見る。
  3. **トレードのモンテカルロ（Davey・Build Alpha）**: 件数が少ない（15〜100件）ので、最大下落率は1〜3件のトレードで決まる。並べ替え1,000回・復元抽出2,500回で最大下落率の分布（中央値・95パーセンタイル）を出し、変種と今のルールを分布で比べる。
  4. **インキュベーション**: 2015年以降のデータはすでに何度も見ているので、本当のホールドアウトは残っていない（Carverのいう暗黙のフィッティング）。採用候補は、毎朝のツールの横で「影の台帳」として3〜6か月動かす（Davey）。ただしツール1のシグナルは年に数件なので、この期間で得られる件数はわずか。インキュベーションは主に「コードと実際のデータで同じ動きになるか」の確認に使い、成績の判定には使わない。
  5. **粗い格子（Carver）**: 新しいパラメータを試すときは、値の候補を {1,2,3,5,10} 日のような粗い格子にデータを見る前に決め、試した組み合わせをすべて台帳（試行の記録）に残す。
- ツール2への当てはめ: ノイズテスト（価格をATRの一定の割合だけ変えた系列を1,000本）と、Vs Random（同じ件数・同じ保有日数のランダムなエントリーの「最良」と比べる）は、変種が数百あるときにこそ有効。数百の変種から選んだ最良のものは、ランダムの最良と比べないと選択の偏りが残る。

### Gaps
- Daveyのモンテカルロの合格基準（「破産確率10%未満、下落率の中央値40%未満、リターン/下落率2以上」とよく言われる）は、今回本人の資料では確認できなかった。本（Building Winning Algorithmic Trading Systems, 2014）で確かめる必要がある。
- Carverの「handcrafting（手作りの配分）」と「予測値のスケーリング（forecast scaling）」の具体的な手順は、今回取得したブログ記事には書かれていなかった。
- Build Alphaのノイズの大きさ（ATRの何%）の標準値は、ガイドに書かれていなかった（例として33%の上限だけ）。

---

## 4. 統計的な補正（López de Prado の CPCV・PBO・Deflated Sharpe Ratio、Harvey-Liu の多重検定の割引、Arnott-Harvey-Markowitz のプロトコル）

### Takeaway
試した回数（N）を数えないと、最良のバックテストの成績は必ず水増しされる。DSRは「N回試したときに偶然出る最大のSharpe」を基準にして、選んだ戦略が本物である確率を出す。Harvey-Liuは、t値（=Sharpe×√年数）を多重検定で補正して「割り引いたSharpe」を出す（例: 20年・Sharpe 0.75でも、200回試すと0.32、約60%の割引）。PBOは、イン・サンプルで一番だった変種がアウトオブサンプルで中央より下になる確率。CPCVはウォークフォワードより過学習の確率を下げるという比較研究がある。

### Cited Findings
- **DSRの考え方**: N回の独立した試行のSharpeが平均・分散を持つ正規分布だとすると、本当のSharpeが0でも、最大値の期待値は0より大きい。式は E[max SR] ≈ √V[SR]·((1−γ)·Z⁻¹[1−1/N] + γ·Z⁻¹[1−1/(N·e)])（γ≈0.5772はオイラー・マスケローニ定数）。DSRは、この値をしきい値SR₀としたPSR: DSR = Z[ (SR̂ − SR₀)·√(T−1) / √(1 − γ̂₃·SR̂ + (γ̂₄−1)/4·SR̂²) ]。T は標本の長さ、γ̂₃ は歪度、γ̂₄ は尖度 — [Bailey & López de Prado, The Deflated Sharpe Ratio](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
- **DSRの数値例**: 5年分の日次（T=1250）で年率Sharpe 2.5の国債オークションの季節性戦略。試行回数・Sharpeの分散・負の歪度・厚い尾を考えると、本当のSharpeが0より大きい確率は約90%しかなく、95%の基準を満たさないので投資家は断る。**試行が46回だけならDSRは0.9505で基準を満たしていた**。リターンが正規分布なら、88回の試行まで許された — [Deflated Sharpe Ratio](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
- **独立な試行の数の推定**: M回の試行が互いに相関しているとき、平均相関 ρ̂ から N̂ = ρ̂ + (1−ρ̂)·M で補間する。ただし M が標本の長さ T より大きいと相関行列が不安定になるので、次元を減らすか、情報理論（エントロピー）を使う — [Deflated Sharpe Ratio, Appendix A.3](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
- **いつ検定をやめるか**: 多重検定は前もって計画し、不要な試行を増やさない。「何を試す価値があるかを決めるのは計算能力ではなく投資の理論」。最適停止（秘書問題、1/e の法則）を参照 — [Deflated Sharpe Ratio](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
- **PBO（バックテストの過学習の確率）**: Bailey・Borwein・López de Prado・Zhu（Journal of Computational Finance, 2017。SSRN 2013）。CSCV（組み合わせ的に対称な交差検証）という、モデルに依存しないノンパラメトリックな方法で求める。ホールドアウトのような通常の手法は、投資のバックテストでは信頼できず不正確になりやすいと主張 — [SSRN: The Probability of Backtest Overfitting](https://papers.ssrn.com/abstract=2326253)
- **PBOの手順**（Gortら2022による説明）: ①H個の変種の期間ごとのリターンを T×H の行列 M に並べる、②M を時間方向にS個の塊に分ける、③そのうち半分を組み合わせてイン・サンプル、残りをアウトオブサンプルにする（すべての組み合わせ）、④イン・サンプルで一番の変種の、アウトオブサンプルでの順位を相対順位 ω = 順位/(H+1) にする、⑤ロジット λ = ln(ω/(1−ω))、⑥PBO = λ≤0（アウトオブサンプルで中央より下）になる割合。この論文では M を14個に分け、有意水準 α=10% で、PBOが基準を超えるエージェントを却下した — [Gort et al., DRL for Cryptocurrency Trading: Practical Approach to Address Backtest Overfitting (arXiv 2209.05559)](https://arxiv.org/pdf/2209.05559)
- **CPCV とウォークフォワードの比較**: Arian・Norouzi Mobarekeh・Seco（Knowledge-Based Systems, 2024）は、合成データの管理された環境で、CPCVが従来の方法より過学習のリスクを下げ、PBOが低く、DSRが高いと報告した。ウォークフォワードは偽の発見を防ぐ力に弱点があり、時期による変動が大きい。S&P500の実データでも確かめた、とする（要旨のみ確認） — [検索結果: Arian et al. 2024 (DOI 10.1016/j.knosys.2024.112477)](https://www.scribd.com/document/725401650/SSRN-id4778909)、[arXiv 2512.12924 の引用](https://arxiv.org/pdf/2512.12924)
- **Harvey-Liu（2015, Journal of Portfolio Management「Backtesting」）**: t値 = μ̂/(σ̂/√T)、Sharpe = μ̂/σ̂ なので、t値 = Sharpe×√T（T は期間の数）。1回の検定の p 値 pS を、N回の独立な検定では pM = 1−(1−pS)^N に補正する。N=10で pS=0.05 なら pM=0.401。**20年の月次（T=240）で年率Sharpe 0.75なら1回の検定では p=0.0008。N=200なら pM=0.15で、割り引いたSharpeは0.32（約60%の割引）** — [Harvey & Liu, Backtesting (PDF)](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)
- Harvey-Liu: 割引は非線形で、Sharpeが非常に高いものは少しだけ、ぎりぎりのものは大きく割り引かれる。「一律50%割引」の経験則は重大な誤り。補正法は3つ。Bonferroni（p 値に検定数を掛ける。M=10、p=0.05 → 0.50）、Holm（小さい p 値から順に段階的に）、BHY（偽発見率を抑える。一番ゆるい）。文献で試された要因は少なくとも316個（HLZ） — [Harvey & Liu (PDF)](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)、[Man Institute 要約](https://www.man.com/maninstitute/backtesting)
- Harvey-Liuの利益の最低ライン（Profit_Hurdle）の例: 20年分の戦略で、多重検定を考えると月平均リターンの最低ラインはBHYで0.621%/月、3つの方法の平均で0.670%/月 — [Harvey & Liu (PDF)](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)
- **Arnott・Harvey・Markowitzのプロトコル（JFDS 2019）** の7分類のチェックリスト（抜粋）: ①研究の動機（研究の前から経済的な仮説があったか）、②多重検定（**成功も失敗も含めて試したモデル・変数をすべて記録したか**、良いモデルが見つかった時点で研究を打ち切っていないか）、③データと標本（変換・外れ値の除外・ウィンソライズのルールを前もって決めたか、1つのルールしか試していないか）、④交差検証（本当のアウトオブサンプルは実際の売買だけ、アウトオブサンプルに合わせた修正の禁止、コストを含める）、⑤モデルの変化（動いているモデルをいじらない）、⑥複雑さ（いちばん単純なモデルにしたか）、⑦研究の文化（「ほとんどのテストは失敗する」ことを理解しているか） — [A Backtesting Protocol (PDF)](https://people.duke.edu/~charvey/Research/Published_Papers/P138_A_backtesting_protocol.pdf)
- 一般的な目安: Sharpe 0.5の損益を99.9%の確信でノイズと区別するには43年分のバックテストが必要（2019年の論文） — [arXiv 1902.01802](https://arxiv.org/pdf/1902.01802.pdf)

### Inferences
- **ツール2（変種が数百）への手順**:
  1. 試した変種すべての日次リターン（または日次の資産）を1つの行列にする（`OPT_EQDUMP` のような出力があれば流用できる）。
  2. 変種どうしの平均相関 ρ̄ を出し、N̂ = ρ̄ + (1−ρ̄)·M で実質的な試行回数を出す。
  3. 採用候補のSharpe・歪度・尖度・T から DSR を計算し、0.95以上を採用の条件にする。
  4. 同じ行列で、S=10〜16の塊に分けたCSCVのPBOを出す（PBOが10〜20%を超えたら、その変種の群は過学習の疑い）。ローリング窓の評価と並べて報告する。
  5. Harvey-Liuの BHY で、変種の t値（=Sharpe×√年数）の割引後のSharpeを出す。
- **ツール1への手順**: 件数が少なくSharpeの推定が不安定なので、DSRそのものより「**これまでに試したルール変更の数を数え、記録する**」ことが先。例えば、これまで却下したブレッドス・50日線からの距離・押し目待ち・狭い損切り・入れ替え・VIX/信用/ニュース/マクロの局面フィルターは、すべて試行の数に入る。採用候補が出たら、それと同じ数だけ「ランダムに作ったフィルター」（同じ割合のトレードをランダムに除く）を試し、その中で最良のものと比べる（Vs Randomの考え。5章の手順cと同じ）。
- 「年率と最大下落率の両方が良くなる」を4つの期間（2015〜2020 / 2021〜 / NVDAを除く2015〜 / NVDAを除く2019〜）で判定する今の基準は、それ自体が複数の比較になっている。期間どうしが重なっているので独立ではないが、多重検定の考え方では「たまたま全部で良くなる」確率を、ランダムなフィルターで実際に測っておくのがよい。

### Gaps
- PBOの元論文（Bailey et al.）の全文（推奨する S の値など）は今回取得できなかった（escholarshipのPDFが空だった）。手順は、元論文を引用している Gort et al. の説明による。
- Arian et al. 2024 は要旨しか確認していない。
- López de Prado の CPCV の具体的な分け方（N個の群、k個のテスト群、道筋の数 φ = k/N·C(N,k)）は、今回一次資料で確認していない（著書 *Advances in Financial Machine Learning* 第12章）。

---

## 5. トレード数がとても少ないとき（10〜100件）の方法

### Takeaway
件数が少ないときに実務家が使うのは、①トレード一覧の並べ替え・復元抽出（Davey・Build Alpha）、②同じ件数・同じ保有日数のランダムなエントリーとの比較（Robot Wealth。複数の案から選んだなら「最良のランダム」と比べる）、③関係の深い別の銘柄・市場で試す（Build Alpha「Vs Others」、Mabe「銘柄1つでテストしない」）、④パラメータの近傍の平らさ。ただし、これらの方法が何件から信頼できるかを示した一次資料は見つからなかった。月ごとのクラスターで頑健にする検定やブロック・ブートストラップを、10〜100件の戦略に当てた実務家の資料も見つからなかった。

### Cited Findings
- **Robot Wealth（Kris Longmore、2015-10-18）/ ランダムな戦略との比較**: Lo・Mamaysky・Wang（2000）の方法にならい、ランダムな戦略は売り買いそれぞれのトレード数を元のバックテストと同じにし、平均保有期間も同じにして、エントリーをランダムな時点に置く。5,000回のシミュレーションでプロフィットファクターのヒストグラムを作り、元の戦略と比べる。**アウトオブサンプルのデータにだけ使う**（イン・サンプルでは楽観的になりすぎる）。読者の指摘に著者も同意: 複数の戦略から最良のものを選んだなら、「各回の最良のランダム戦略」の分布と比べるべき（White's Reality Check） — [Robot Wealth: Benchmarking backtest results against random strategies](https://robotwealth.com/benchmarking-backtest-results-against-random-strategies)
- 同記事: バックテストの指標はどれも有限の標本から計算するので、本当の値とは限らない。この方法はデータマイニングの偏りがないことを前提にしており、実際にはそれは難しい — [Robot Wealth](https://robotwealth.com/benchmarking-backtest-results-against-random-strategies)
- TradingViewの「Random Entry Benchmark」は、多数のランダムなエントリーの分布の中で戦略が何パーセンタイルかを出す。ランダムなバックテスト1本では運の影響が大きく、ほとんど何も分からない — [TradingView: Random Entry Benchmark](https://www.tradingview.com/script/ObbtMmcy-Random-Entry-Benchmark/)
- **トレード一覧のモンテカルロ**（Build Alpha）: 並べ替え1,000回（最終利益は同じで、最大下落率はバックテストより大きくなると考える）、復元抽出（同じ件数を引く。最終利益の分布が広がる）、Variance Test（例: 勝率61%を5%下げた56%以下の回だけを残し、悪い方の条件でも戦略が許容できるかを見る） — [Build Alpha Guide](https://www.buildalpha.com/robustness-testing-guide/)
- **別の市場で試す**: Vs Others（SPYならQQQ・DIA。崩れれば1銘柄のノイズに合わせた疑い） — [Build Alpha Guide](https://www.buildalpha.com/robustness-testing-guide/)。Mabe: トレードの少ないバックテスト、1銘柄だけのテストは過学習のやり方 — [How to Curve Fit](https://davemabe.com/how-to-curve-fit)。Carver: 資産クラスの中でパラメータを共有し、銘柄をまたいでデータをまとめる — [qoppac](https://qoppac.blogspot.com/2015/11/the-three-kinds-of-overfitting.html)
- **件数の目安**: tradermontyは30件未満を評価不能、100件以上を推奨、200件以上を高い確信としている — [Backtest Expert](https://tradermonty.github.io/claude-trading-skills/en/skills/backtest-expert)。年間の機会が10回未満は統計的に信頼できない — [overfitting_checklist.md](https://raw.githubusercontent.com/tradermonty/claude-trading-skills/main/skills/edge-strategy-reviewer/references/overfitting_checklist.md)
- **合成データ**: 過去より大きな下落や長い回復の系列だけを残して戦略を試す（Synthetic Stress Test） — [Build Alpha Guide](https://www.buildalpha.com/robustness-testing-guide/)
- 期間の除外について: Mabeは「成績を良くするために好きな期間を除いてはいけない」と書いている — [Strategy Cruncher Questions](https://davemabe.com/strategy-cruncher-questions)

### Inferences
- **ツール1の具体的な手順（データはすでにキャッシュにある株価とシグナルの記録で足りる）**:
  - **a. 対応のあるブートストラップ（変種と今のルールの差）**: 変種と今のルールのトレードは大部分が同じなので、別々に分布を出すより「差」を出す方が検出力が高い。シグナルの日（または月）を単位に復元抽出し（10,000回）、年率の差と最大下落率の差が両方プラスになる割合を出す。その割合が例えば80%未満なら「両方良くなった」は偶然と区別できない、と判定する。月を単位にするのは、同じ月のシグナルが同じ相場で一緒に動く（クラスター）ため。
  - **b. 並べ替えのモンテカルロ**: 1件ずつのリターンを並べ替えて（1,000回）最大下落率の分布を出し、今のルールの実際の最大下落率がその分布のどこにあるかを見る。実際の値が分布の良い方の端にあれば、「最大下落率の改善」は並び順の運である可能性が高い。
  - **c. ランダムなフィルターとの比較**: 候補のフィルターが全シグナルのうち k 件を除くなら、ランダムに k 件を除くことを1,000回行い、「両方良くなる」確率を出す。候補のフィルターがその上位5%に入らなければ採用しない。これまでに却下したフィルターの数（試行回数）だけ「ランダムの最良」も取る（Robot Wealthのコメント・White's Reality Check）。
  - **d. 広い母集団で件数を増やす**: 同じ「2倍株」の条件を、S&P500の全銘柄の候補シグナル（1銘柄保有の制約を外したもの）、またはRussell 1000などに当てて、1件ごとの成績（保有期間リターン）を数百件にしてからフィルターを評価する。1銘柄保有の結果はポートフォリオの選び方の問題として分けて見る。
  - **e. 前の時代**: 2014年以前のデータは、ユーザーの決まり（検証は2015年以降が基本、2014年以前は求められたときか参考として）に従い、「参考」として向きが同じかだけを確かめる。
- ツール2では、件数が多ければ通常のブロック・ブートストラップ（日次リターンを数週間の塊で抽出）で、Sharpeや最大下落率の信頼区間を出せる。

### Gaps
- 10〜100件のトレードに対して、月ごとのクラスターで頑健にする検定や、トレード単位のブロック・ブートストラップを勧めている実務家の一次資料は見つからなかった（上の a は、一般的な統計の考え方からの提案）。
- ブートストラップやランダムとの比較が何件から信頼できるかを示した資料は見つからなかった。

---

## 6. LLMに特有の落とし穴（LLMの先読み・記憶、AIが入れるコードのバグ、数百の変種を試すことによるデータスヌーピング）と対策

### Takeaway
3種類を分けて考える必要がある。①**モデルの記憶による先読み**: LLMは学習期間の経済・金融の値を覚えており、「過去の境界を守れ」と指示しても、銘柄名や日付を隠しても防げない（学習のカットオフより後は記憶が見られない）。②**パイプラインの先読み**: AIが書いたコードが、後で修正されたデータや未来のバーを使う（例: 取引の15.3%が、決定時点に存在しなかったデータで判断が変わっていた）。③**変種を大量に試すこと**: 試行回数を数えて割り引く（4章）。対策は、事後に分かったデータを使わない（as-of）、未来を切り落としても過去のシグナルが変わらないことのテスト、別モデルによる監査、人間による再計算、試行の記録と事前登録。

### Cited Findings
- **Lopez-Lira・Tang・Zhu「The Memorization Problem: Can We Trust LLMs' Economic Forecasts?」（arXiv 2504.14765、2025-04、改訂2025-12）**: LLMは学習データの期間について経済予測に使えない。カットオフより前の経済・金融の正確な値を思い出せる。過去の境界を守るよう指示しても、思い出せるほどの精度は防げない。銘柄や日付を隠しても、少しの手がかりから復元される。カットオフより後には記憶は見られない。記憶は埋め込み（embedding）にも及ぶ。記憶の証拠は、モデルが覚えている量の下限にすぎない — [arXiv 2504.14765](https://arxiv.org/abs/2504.14765)
- 同論文について、リターンを直接尋ねると方向の正解率が79.36%〜85.26%になり、方向の記憶と解釈されている（検索結果の要約。本文の該当箇所は確認していない） — [ResearchGate](https://www.researchgate.net/publication/390924734_The_Memorization_Problem_Can_We_Trust_LLMs'_Economic_Forecasts)
- 「A Test of Lookahead Bias in LLM Forecasts」（arXiv 2512.23847）: ニュースの見出し・決算説明会の課題で、LLMの予測力の一部は推論ではなく記憶によると結論 — [ar5iv 2512.23847](https://ar5iv.labs.arxiv.org/html/2512.23847)
- FinCAD（arXiv 2605.24564, 2026）: 「パラメータに埋め込まれた先読み」を推論時に抑える方法を提案。記憶のある2010〜2020年では、イン・サンプルのバックテストのリターンが最大67.1%下がり、2025年のアウトオブサンプルはほぼ変わらなかった（著者の主張） — [arXiv 2605.24564](https://arxiv.org/abs/2605.24564)
- 「LLM Trading Agents Earn Beta, Not Alpha: A Look-Ahead-Free Benchmark」（arXiv 2611.19530）、Look-Ahead-Bench（arXiv 2601.13770）など、先読みのないベンチマークが提案されている（要旨のみ確認） — [arXiv 2611.19530](https://arxiv.org/pdf/2611.19530)
- **パイプラインの先読みの実例（Zhuojun Li、DEV Community）**: LLMが動かす決算後のドリフト戦略で、データ業者の `epsActual` は後から修正されていた。2,163件のうち41.4%（896件）が、最初に見えた値と最終の値で違い、**15.3%（332件）は売買の判断が変わるほど違った**。最初に見えた値（as-of）で行うと、リターンは素朴なバックテストの約73%、Sharpeは約82%。検出方法は、データの定時スナップショットを取り、更新時刻ではなく値そのものを比べること。CIで必ず通すテスト `valid_from <= feature_as_of` を置き、違反したらエラーにする。「actual・final・reported」のような項目は、自分のスナップショットで確かめるまで動く値として扱う — [dev.to: The epsActual That Wasn't](https://dev.to/lizhuojunx86/the-epsactual-that-wasnt-15-of-an-llm-backtests-trades-were-decided-on-data-that-didnt-exist-17k3)
- **先読みのテストの形**: 時点 t のエージェントは t までのバーしか見られず、未来のバーを求めるとエラーになるハーネスにして、先読みを「静かに成績を良くする」のではなく「大きな音で失敗する」ようにする — [dev.to: Look-ahead bias is quietly breaking your AI agent backtests](https://dev.to/deepak_deepak_0910c659393/look-ahead-bias-is-quietly-breaking-your-ai-agent-backtests-3ani)。未来のデータを足したときにシグナルの出力が変われば先読みがある、という等しさのテストを必須にする — [dev.to: Point-in-time correctness](https://dev.to/tickdistill/what-is-point-in-time-correctness-why-no-look-ahead-makes-or-breaks-a-backtest-2fd6)。ファンダメンタルのデータを後ろにずらして（例: 期末＋90日）再実行し、Sharpe・年率が大きく下がれば未公開の情報に頼っていた疑い — [dev.to: Your Backtest Saw the Future](https://dev.to/tradevodata/your-backtest-saw-the-future-lookahead-bias-in-fundamental-data-measured-across-313562-rows-4cba)
- **AIのコードの誤り・疑似データ**: NR7のリーク（Sharpe 3超）、日本株の前場・後場の誤解、構成銘柄の代用データを勝手に作る — [Zenn: 塩辛botter](https://zenn.dev/kobao/articles/64a72dc0167ca3)。AIが作ったコードがルールどおりかを確かめることが大切 — [OANDA: MT5自動売買をAIで作る](https://www.oanda.jp/lab-education/blog_mt5/auto_trading/mt5-ai-auto-trading-ea/)
- **無意識のフィッティング（Carver）**: バックテストの時点で知り得なかった知識を入れること（例: モメンタムが効くと知っているので A<B に限る） — [qoppac](https://qoppac.blogspot.com/2015/11/the-three-kinds-of-overfitting.html)
- **変種を大量に試す**: 「最大のバックテストのリターン」を目標にしたエージェントは、そのとおりのものを作る — [dev.to (Austin Starks)](https://dev.to/austin_starks/your-ai-trading-bot-will-fail-because-its-optimizing-the-wrong-thing-heres-how-to-fix-it-p3k)。DSRは「試行回数を前もって計画し、計算能力ではなく理論で何を試すかを決める」ことを求める — [Deflated Sharpe Ratio](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)。試したものをすべて記録する — [A Backtesting Protocol](https://people.duke.edu/~charvey/Research/Published_Papers/P138_A_backtesting_protocol.pdf)、[qoppac](https://qoppac.blogspot.com/2015/11/the-three-kinds-of-overfitting.html)

### Inferences
- **このユーザーに一番関係が深いのは、①のLLMの記憶**。ツール1・2のバックテスト自体は、株価に対するPythonの計算なのでLLMの記憶の影響は受けない。しかし、
  - (i) **NotebookLMの著者ペルソナに過去の日付を判定させる再現**（`tools/replay_moves.py` のような過去の再現）は、モデルがその日付の後に何が起きたかを知っている可能性がある。Lopez-Liraらによれば、日付や銘柄名を隠しても、指示で禁じても防げない。過去の再現での著者の判定の成績は、記憶で水増しされている前提で扱い、**評価に使うのはモデルの学習カットオフより後の日付だけ**にする。
  - (ii) **Claudeが新しいルール案を出すとき**、NVDAの急騰やAI相場など「2015年以降に何が効いたか」をClaudeが知っていることは、Carverのいう無意識のフィッティングに当たる。案を出した理由（事前の仮説）を、データを見る前に記録する（Arnott-Harvey-Markowitzの①）。
- **AIのコードの誤りへの具体的な対策（ツール1・2の両方）**:
  1. **未来を切り落としたテスト**: 全期間で計算したシグナルと、各日 t で t までのデータだけで計算したシグナルが、すべての t で一致することを確かめる（ランダムに選んだ50日程度でよい）。CIか、検証の前に必ず回すテストにする。
  2. **未来をこわしたテスト**: t+1 日より後の株価をランダムな値に入れ替えても、t 日までのシグナル・約定が変わらないことを確かめる。
  3. **時刻の不変条件**: 決算日・業種・S&P500の構成銘柄などは、「その日に分かっていたか」（valid_from ≤ 判断の日）を検査する。特にS&P500の構成銘柄は、今の構成銘柄で過去を検証すると生存者バイアスになる。
  4. **独立した再計算**: 採用候補の年率・最大下落率は、元の検証コードを見せずに別のセッションに書かせた最小のスクリプトでも計算し、一致を確かめる（塩辛botterの人間による再計算をAI 2つで行う形）。
  5. **試行の記録**: 変種を1つ試すたびに、日付・内容・結果・使った期間を1行で追記するファイルを置き、DSR・Harvey-Liuの N に使う（ツール2で数百試した分も、ログが残っていれば数え直す）。

### Gaps
- 「AIエージェントに数百の変種を試させたとき」の試行回数の数え方（似た変種をどう1つにまとめるか）を、実務家が具体的に示した資料は見つからなかった。DSRの付録の平均相関による補正が最も具体的。
- 2026年のarXiv論文（FinCAD、Look-Ahead-Bench、2611.19530）は要旨・検索結果の要約しか確認していない。数値は著者の主張。
- NotebookLM（Gemini系）の学習カットオフの日付は、今回確認していない。
