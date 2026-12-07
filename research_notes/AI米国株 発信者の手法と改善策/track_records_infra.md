# AI・LLMによる株式売買の検証可能な実績と、2025〜2026年のAIエージェント売買インフラ

（調査日: 2026-12-07。数値には必ず日付を付けた。「実資金（ライブ）」「ペーパー（仮想資金でのライブ運用）」「バックテスト（過去データでの模擬）」を区別して書く。出典は二次情報（ブログ・まとめ記事）のものはそう明記した。）

## 問1: ライブ競技・ベンチマークの結果（Alpha Arena ほか）— LLMの売買の腕・リスク管理・失敗の型

### Takeaway
実資金のLLM売買大会 Alpha Arena では、シーズン1（2025-10-18〜11-03、暗号資産の先物、各1万ドル）で6モデル中4モデルが損失（Claude Sonnet 4.5 は −30.8%（別集計では −42.0%））、米国株のシーズン1.5（2025年11月下旬〜12-05）で全期間黒字だったのは1モデルだけだった。学術ベンチマーク（StockBench・LiveTradeBench）でも「LLMの一般的な賢さ（LMArena順位など）と売買成績はほぼ無相関」「市場局面が変わると順位が入れ替わる」「ニュースへの過剰反応」が共通の発見で、LLMが安定して市場に勝つという証拠は見つからなかった。

### Cited Findings

**Alpha Arena シーズン1（nof1.ai、実資金・暗号資産）**
- 期間は2025-10-18〜2025-11-03（17日間）。参加は Qwen3 Max・DeepSeek V3.1・GPT-5・Gemini 2.5 Pro・Claude Sonnet 4.5・Grok 4 の6モデル、各1万ドルの元手で、優勝は Qwen3 Max（約+22%）— [GNcrypto](https://www.gncrypto.news/news/qwen-wins-alpha-arena-season-1-with-22-percent-returns/)
- 各モデルは実資金1万ドルで Hyperliquid の暗号資産パーペチュアル先物を売買。全モデルに同じプロンプト・同じ入力データを与え、売買・サイズ・タイミング・リスク管理はモデルに任せた。目標はリスク調整後リターン — [iWeaver（2026-08-04の二次記事）](https://iweaver.ai/blog/alpha-arena-ai-trading-season-1-results)
- 最終成績（上記 iWeaver の表）: Qwen3 Max +22.3%、DeepSeek V3.1 +4.89%、**Claude Sonnet 4.5 −30.81%**、Grok 4 −45.3%、Gemini 2.5 Pro −56.71%、GPT-5 −62.66% — [iWeaver](https://iweaver.ai/blog/alpha-arena-ai-trading-season-1-results)
  - **数値の食い違い**: ForkLog（2025-11-04）は最終残高を Qwen3 MAX $12,231、DeepSeek $10,489、Claude Sonnet 4.5 $5,799、Gemini 2.5 Pro $5,445、Grok $4,208、GPT-5 $4,126 と報じており、これだと Claude は −42.0%、GPT-5 は −58.7% になる。上位2つは一致するが下位4つは集計時点か集計方法が違うとみられる。公式リーダーボードの最終値は確認できなかった — [ForkLog](https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/)。ほかにも GPT-5 −69.17%／−72.49%、Gemini −61.68%（105回売買・勝率26.7%）、Grok −16.62% など時点の違う数値が出回っている — [howaiworks.ai ほか（検索結果）](https://howaiworks.ai/blog/nof1-ai-arena-leaderboard-qwen3-max-leads)
- 創業者 Jay A. Zhang は「LLMは数値の時系列データをうまく扱えないので、課題をわざと難しくした」「資産と行動の選択肢は狭くした」と説明。DeepSeek は一時1万3,000ドル超まで増えたが下落で利益の大半を失った — [ForkLog](https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/)
- 優勝した Qwen3 Max は売買回数が少なかった（約43回、1日3回未満）。ただし「売買が少ないから勝った」という因果は証明されていない — [iWeaver](https://iweaver.ai/blog/alpha-arena-ai-trading-season-1-results)
- Claude Sonnet 4.5 はほとんど空売りしなかった（行動の記述のみ） — [WebSearch結果の要約（GNcrypto等）](https://www.gncrypto.news/news/qwen-wins-alpha-arena-season-1-with-22-percent-returns/)

**Alpha Arena シーズン1.5（米国株）**
- 2025年11月下旬に開始し、約2週間で2025-12-05に終了。対象は暗号資産から米国株に変更。Kimi 2 と Grok 4.2 が追加され計8モデル — [ForkLog（2025-12-08）](https://forklog.com/en/ai-model-grok-4-2-triumphs-in-trading-tournament/)
- 4つの形式を並行実施: ①New Baseline（ニュース・市場データ・記憶と自己学習あり）②Monk Mode（資本の保全とリスク管理を重視）③Situational Awareness（他モデルの成績・順位が見える）④Max Leverage（全取引で高レバレッジ必須） — [ForkLog](https://forklog.com/en/ai-model-grok-4-2-triumphs-in-trading-tournament/)
- 優勝は匿名の「Mystery Model」＝ Grok 4.20 の実験版で、4形式平均で約+12%、4形式すべてで黒字。2位 GPT-5.1、3位 Gemini 3。2025-12-08時点で黒字は Grok 4.2 のみ — [ForkLog](https://forklog.com/en/ai-model-grok-4-2-triumphs-in-trading-tournament/); [GNcrypto](https://www.gncrypto.news/news/mystery-model-alpha-arena-season-1-5-winner/)
  - 食い違い: +12.11%（$10,000→$12,193）とする報道と、「trade.xyz で +22.38%」とする見出しがある。後者は確認できなかった — [GNcrypto](https://www.gncrypto.news/news/mystery-model-alpha-arena-season-1-5-winner/); [aihola](https://aihola.com/article/grok-wins-alpha-arena-trading)
- シーズン2以降（2026年）の結果は見つからなかった（下のGaps参照）。

**StockBench（arXiv:2510.02209、清華大学ほか。過去データの模擬売買＝バックテストだが、学習データに含まれない期間を使う設計）**
- 期間2025-03-03〜2025-06-30（82取引日）、対象はダウ平均の組入れ比率上位20銘柄、元手10万ドル、毎日「増やす・減らす・持つ」を判断。入力は直近7日の自分の売買、48時間以内のニュース最大5本、時価総額・PER・配当利回り・52週高安値など。3回の平均 — [arXiv v2（2026-03-02版）](https://arxiv.org/html/2510.02209v2)
- 等金額の買い持ち（基準）は +0.4%、最大下落 −15.2%。LLMは Kimi-K2 +1.9%（最大下落 −11.8%）、Qwen3-235B-Instruct +2.4%、GLM-4.5 +2.3%、OpenAI o3 +1.9%、**Claude-4-Sonnet +2.2%（−14.2%）**、GPT-5 +0.3%、GPT-OSS-20B −2.8% など。**全モデルの最大下落が基準より小さかった** — [arXiv](https://arxiv.org/html/2510.02209v2)
- ただし要旨は「ほとんどのLLMは単純な買い持ちを上回るのに苦労する」と書き、ソルティノ比で基準を下回るモデルも複数ある（表の数値と要旨の言い回しが食い違う） — [arXiv](https://arxiv.org/html/2510.02209v2)
- 局面で逆転: 下げ相場（2025年1〜4月）では全LLMが基準を下回り、上げ相場（2025年5〜8月）では上回った。順位も大きく入れ替わった — [arXiv](https://arxiv.org/html/2510.02209v2)
- 銘柄数を5→30に増やすとほぼ全モデルの成績が落ち、ぶれが増えた。思考型モデルは計算ミスは少ないがJSON形式の誤りが多い。ニュース→ファンダメンタルズの順に入力を外すと成績が下がる（Kimi-K2: 1.9%→1.4%→0.6%） — [arXiv](https://arxiv.org/html/2510.02209v2)

**LiveTradeBench（arXiv:2511.03628、UIUC。リアルタイムのデータで動かすライブ評価。実資金かどうかは明記なし）**
- 2025-08-18〜2025-10-24の50取引日、21モデル、米国株15銘柄（AAPL・MSFT・NVDA・META・JPM・V・XOM・CAT・TSLA・PG・KO・AMZN・WMT・JNJ・UNH）＋現金で毎日配分を決める。Polymarketでも別に評価 — [arXiv](https://arxiv.org/html/2511.03628v1)
- 株の累積リターン: GPT-4.1 6.25%（シャープ2.64）、o3 6.04%、GPT-5 5.31%、Grok-4 4.30%、Claude-Opus-4 3.93%、Claude-Opus-4.1 3.73%（最大下落1.84%は全モデル最小）、Claude-Sonnet-4 2.45%、Gemini-2.5-Pro 1.95%、Qwen3-235B-Thinking 1.78%（最下位）。**買い持ちやSPYとの比較は論文にない** — [arXiv](https://arxiv.org/html/2511.03628v1)
- LMArenaの点数と累積リターンの順位相関は株で0.054（ほぼ無相関）、Polymarketでは −0.38。株とPolymarketのシャープ比の相関もほぼゼロ — [arXiv](https://arxiv.org/html/2511.03628v1)
- 失敗の型: 値動きが荒い時の配分の過剰な変更（GPT-4.1はPolymarketで −30%超）、価格への因果が小さいニュースへの反応（2025-10-13に損失）、考えすぎによる一貫性の低下。思考型モデル（DeepSeek-R1・Qwen3-Thinking・o3）は他より優れていない — [arXiv](https://arxiv.org/html/2511.03628v1)

**予測（フォーキャスト）ベンチマーク（株の売買ではないが参考）**
- ForecastBench: 最新の投稿時点で人間のスーパーフォーキャスターが1位、最良のLLMとの差はBrierスコアで0.017。2位に Grok 4.20（Preview）。LLMとの同等化は2026年11月（95%区間 2026年1月〜2027年11月）と予測されていた — [Forecasting Research Institute](https://forecastingresearch.substack.com/p/llms-are-closing-the-gap-on-human)
- Prophet Arena（シカゴ大学、ICLR 2026採択）は正確さ・較正・経済的価値で採点するライブ予測ベンチマーク — [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009102); [arXiv:2510.17638](https://arxiv.org/html/2510.17638v2)

### Inferences
- 実資金で公開された唯一の大規模なLLM売買大会（Alpha Arena）は、期間が2〜3週間と極端に短く、1回きりで、レバレッジ付きの先物が中心。優勝モデルの結果も「腕」と「運」を区別できない。少なくとも「最新の大型LLMに売買を任せれば勝てる」という主張の裏付けにはならず、むしろ大半が大きく負けた記録である。
- 3つの独立した評価（Alpha Arena・StockBench・LiveTradeBench）で、モデルの順位が評価ごと・局面ごとに入れ替わる。どのモデルが売買に強いかは安定していない（＝今月強かったモデルが来月も強いとは言えない）。
- StockBench の「LLMは下落幅が小さい」と、FINSABER（問2）の「LLMは下げ相場で攻めすぎ」は逆の結論。期間（4か月 vs 20年）と対象の違いによるとみられ、短期間の評価からリスク管理の性格を決めつけるのは危険。

### Gaps
- nof1.ai 公式サイトの最終リーダーボード・技術ブログ（/blog/TechPost1 など）は取得時に404で読めず、シーズン1の公式最終値（Claude −30.81% か −42.0% か）を一次情報で確定できなかった。
- シーズン1.5の各モデル・各形式の数値、売買の場（trade.xyz か）、元手、実資金かどうかは二次情報でも確認できなかった。
- 2026年のシーズン2以降が開催されたかは、検索では見つからなかった。
- LiveTradeBench の期間（2025-08-18〜10-24）のSPYの騰落率は出典付きで確認できず、LLMが単純な指数保有に勝ったかは判断できない。
- FinArena・InvestorBench・AI-Trader 等の他ベンチマークは調査の回数の都合で確認できなかった。

## 問2: AI運用のファンド・ETFの公開実績と、LLMの銘柄選択・リターン予測の学術研究（効果の大きさと、期間外・公表後に残ったか）

### Takeaway
最古のAI運用ETF「AIEQ」は2017-10-18の設定から2026-12-04まで累積+111.9%（年率8.57%）で、SPYの+226.8%（年率13.85%）に大きく負けている。LLMのリターン予測研究は、学習データに含まれる期間では「モデルが答え（その後の株価）を覚えている」ことで成績が水増しされることが2025年に定量的に示され、短期間で高いシャープを報告したLLMエージェント論文（FinMem・TradingAgents）も、20年・多銘柄で検証し直すと買い持ちに有意に負けた。唯一、学習期間外でも残ったのは「ニュース見出しへの初期反応・小型株と悪材料のドリフト」だが、LLMの普及とともにその収益は縮小している。

### Cited Findings

**AIEQ（Amplify AI Powered Equity ETF、IBM Watson由来のAI運用、実資金）**
- 2017-10-18〜2026-12-04: AIEQ 累積+111.90%・年率+8.57%、SPY 累積+226.78%・年率+13.85%（配当再投資）。最大下落は AIEQ −38.97%（2021-11-16の高値→2023-05-04）、SPY −33.72%（2020年3月） — [totalrealreturns.com](https://totalrealreturns.com/n/AIEQ,SPY)
- 年別（AIEQ / SPY）: 2018 −7.74% / −4.57%、2019 +31.24% / +31.22%、2020 +25.43% / +18.33%、2021 +20.08% / +28.73%、2022 −31.90% / −18.18%、2023 +26.45% / +26.18%、2024 +12.54% / +24.89%、2025 +13.95% / +17.72%、2026年初来（12-04まで）+2.37% / +7.60% — [totalrealreturns.com](https://totalrealreturns.com/n/AIEQ,SPY)（2025年は ETF Replay も +13.96% — [ETF Replay](https://www.etfreplay.com/etf/aieq)）
- 設定1年後（2018年10月）は「S&P500をわずかに上回る（+11.81%）」と報じられ、2020年10月にも「S&P500を圧倒」と報じられたが、その後は2021年以降負け続けた — [Bloomberg 2018-10-19](https://www.bloomberg.com/news/articles/2018-10-19/inside-the-robot-mind-an-etf-nails-big-calls-to-match-market); [Bloomberg 2020-10-21](https://www.bloomberg.com/news/articles/2020-10-21/market-beating-robot-fund-manager-shys-away-from-cyclical-bets); [Seeking Alpha](https://seekingalpha.com/article/4797167-aieq-the-ai-etf-that-thinks-but-doesnt-outperform-yet)
- 2024年1月以降の日次データでの対S&P500: 年率アルファ −4.99%、ベータ1.16 — [PortfoliosLab](https://portfolioslab.com/symbol/AIEQ)
- NVIDIAを組み入れなかったことが批判された — [Wccftech](https://wccftech.com/the-ai-powered-equity-etf-aieq-simply-refuses-to-include-nvidia-in-its-portfolio/)

**Numerai（群衆の機械学習モデルを束ねるAIヘッジファンド、実資金。LLMではない）**
- Numerai One は2024年に手数料控除後+25.45%、シャープ2.75、下落月は1か月だけ（手数料は管理1%・成功報酬20%の前提） — [Numerai公式ブログ](https://blog.numer.ai/jpmorgan-secures-500m-capacity/)
- 2025年8月、JPMorgan Asset Management が最大5億ドルの運用枠を約束。運用資産は3年で約6,000万ドル→5億5,000万ドル。2025年の成績は8月時点で年初来約+6%（通年値は見つからず） — [The Block 2025-08-26](https://www.theblock.co/news/business/2025-08-26-ai-hedge-fund-numerai-secures-up-to-500-million-from-jpmorgan-368342); [Numerai公式ブログ](https://blog.numer.ai/jpmorgan-secures-500m-capacity/)
- 2026-12-02時点で旗艦ファンド「Numerai Sigil」の運用資産は9億ドル超（1年前は約5億4,000万ドル）、10億ドルで新規受付を停止予定。成績の数値は記事になし — [Hedgeweek 2026-12-02](https://hedgeweek.com/news/numerai-aum-surges-towards-1bn-as-ai-hedge-fund-prepares-soft-close)

**Lopez-Lira & Tang「Can ChatGPT Forecast Stock Price Movements?」（2023-04初版、2025-10-28 v6）**
- 最新版の要旨: モデルの学習カットオフ後のニュース見出しで、GPT-4は市場の初期反応を高い精度で当てる（ポートフォリオ日ベースの的中率約90%。ただしこれは売買できない初期反応）。その後のドリフトも予測するが、主に**小型株と悪材料**に限られる。モデルが大きいほど予測力が高い。**LLMの普及とともに戦略の収益は縮小**し、著者はこれを価格効率の向上と解釈 — [arXiv abs v6](https://arxiv.org/abs/2304.07619v6)
- 著者本人の報道発言: 1つ1つのプロンプトでの正答率は51%にすぎず、多数の銘柄・日を集計して初めて効果が出る — [Fortune 2023-04-21](https://fortune.com/2023/04/21/chat-gpt-market-predicting-stock-price-movements/)
- 初期版（v3、2023年5月）は「GPT-4の暗黙のシャープ比はGPT-3より大きいが、総リターンはGPT-3の方が大きい」としていた — [arXiv v3](https://arxiv.org/abs/2304.07619v3)

**先読み（ルックアヘッド）バイアス・暗記の研究**
- Glasserman & Lin（2023年9月、arXiv:2309.17322）: GPT-3.5の見出しセンチメント戦略で、社名を伏せた見出しの方が期間内リターンが**高かった**。社名から来る一般知識が判断を邪魔する「distraction effect（気を散らす効果）」があり、大型株ほど強い。学習期間外では先読みは問題にならないが distraction は残るので、匿名化は実運用でも有用 — [arXiv](https://arxiv.org/abs/2309.17322); [arXiv html](https://arxiv.org/html/2309.17322v1)
- Lopez-Lira, Tang & Zhu「The Memorization Problem」（2025-04初版、2025-12-15 v2）: GPT-4o（学習データは2023年10月まで）は、カットオフ前のS&P500の日々の終値を誤差0.61%・方向の的中80.6%で「思い出せる」が、カットオフ後は誤差16.87%・的中45.7%。雇用統計はカットオフ前10年で誤差0.00% — [arXiv](https://arxiv.org/html/2504.14765v2)
- 同論文: 「2010年以前のデータだけ使え」と指示しても2010年以降のGDPの的中率は約98%のまま（本当のカットオフ後は約40%）。決算説明会の冒頭を匿名化しても Apple・Meta・Microsoft は100%、マグニフィセント7全社で85%超の確率で社名を特定（Apple は四半期・年まで93.2%）。→「指示」や「匿名化」では先読みを消せない。センチメント判定・リスク抽出のような判断の作業も汚染される。評価はカットオフ後のデータで行うべき — [arXiv](https://arxiv.org/html/2504.14765v2)
- Gao, Jiang & Yan「Detecting Lookahead Bias in LLM Forecasts」（2025-12-29初版、2026-06-12 v2）: 社名と日付だけ与えて結果を「知っている」確率（LAP）を測る検定。見出し→翌日リターンの予測（Lopez-Lira & Tang型）と、決算説明会→設備投資の予測の両方で、LAPが高い銘柄・日ほど予測力が大きく、カットオフ後はその関係が消える＝見かけの予測力の一部は暗記 — [arXiv](https://arxiv.org/abs/2512.23847)

**LLMエージェント論文の再検証**
- TradingAgents（arXiv:2412.20138、2024-12初版）: 2024-01-01〜03-29の約3か月、AAPL・GOOGL・AMZNの3銘柄で、AAPL 累積+26.62%・シャープ8.21・最大下落0.91%（買い持ちは −5.23%）、GOOGL +24.36%（シャープ6.39）、AMZN +23.21%（シャープ5.60）。著者自身が「シャープは想定範囲を超える」と注記し、1回の予測にLLM呼び出し11回・ツール呼び出し20回超かかるため3か月しか検証できなかったと書く。取引コストの記述はない — [arXiv v4](https://arxiv.org/html/2412.20138v4)
- FINSABER（Li, Kim, Cucuringu, Ma。arXiv:2505.07078、2026-02-12 v5、KDD 2026採択）: FinMem の論文上のTSLAのシャープ2.679は、GPT-4o-miniで再現すると0.927。2004〜2024年、S&P500の過去の構成銘柄（上場廃止を含む）で検証すると、買い持ちのシャープ0.32〜0.70に対し FinMem −0.29〜0.03、FinAgent −0.08〜0.24。買い持ちが統計的に有意に上回り、LLMエージェントの有意なアルファはなし（p値はすべて0.34超） — [arXiv](https://arxiv.org/html/2505.07078v5)
- 同: 上げ相場（S&P500が年+20%以上）ではどの手法も買い持ちのシャープに勝てず「保守的すぎ」、下げ相場では FinAgent −0.38・FinMem −0.97 と「攻めすぎ」。提言は「トレンドの検出の改善」「局面に応じたリスク制御」「モデルの大きさより金融の論理とリスク管理」「APIコストも成績に含める」 — [arXiv](https://arxiv.org/html/2505.07078v5)

### Inferences
- 「AIが運用」の実資金の長期記録（AIEQ）は、8年以上で年率約5ポイント指数に負けており、下落もSPYより深い。YouTube等で語られる「AIで市場に勝つ」の裏付けにはならない。LLM以前の機械学習ではあるが、LLMの公開された長期の実資金記録は今回見つからなかった。
- 学術的に「残った」効果は、ニュースを読む速さ・量の優位（初期反応、小型株・悪材料のドリフト）であり、しかも普及とともに縮小している。中長期の銘柄選択でLLMが優位という証拠は弱い。
- LLMを使ったバックテストは、モデルの学習カットオフ以前の日付では原理的に信用できない（「その日の情報だけで判断して」と指示しても、社名を伏せても、結果を覚えている）。

### Gaps
- Lopez-Lira & Tang 最新版のシャープ比・戦略リターンの具体値と、普及による縮小幅の数値は、要旨ページでは確認できなかった（PDF本文が必要）。
- Numerai の2025年通年・2026年の成績は見つからなかった。
- AIEQ以外のAI運用ETF・「AIヘッジファンド」（LLMで運用と称するもの）の監査済みの実績は、今回の検索では見つからなかった。
- FinMem・FinAgent の原論文の数値と、TradingAgents の独立した再現（第三者による）は確認できなかった。FINSABER は TradingAgents を評価対象に含めていない。

## 問3: 2025〜2026年のインフラ（証券会社のMCP、エージェントの枠組み、Anthropic/OpenAIの金融向け、証券会社の方針、規制）

### Takeaway
2025年後半〜2026年に、米国の証券会社が相次いでMCP（AIと外部サービスをつなぐ標準）経由のAI発注を解禁した（Alpaca 2025-11-20、Public 2026-03-31、Webull 2026年4月、moomoo 2026年4月、Robinhood 2026-05-27、IBKRは2026年夏）。一方で各社とも「AIの判断による損失は顧客の責任」と明記し、IBKRのAI連携は日本の居住者は使えず、日本の証券会社はマネックス証券の参照専用MCP（2026-08-19）が初めて。規制はFINRAが2025-12-09の報告書で初めてAIエージェントのリスクを挙げ、米下院民主党議員がSECに監督を求めた（2026-06-23）段階で、AI発注の個人向けの明確な規則はまだない。

### Cited Findings

**米国の証券会社のMCP・AI発注**
- Alpaca: 2025-11-20に公式MCPサーバーを発表。株・オプション・暗号資産の発注（成行・指値・逆指値・トレーリングストップ、複数レッグのオプション）、ポートフォリオ管理、相場データ。Claude Desktop／Claude Code（`claude mcp add`）で使える。無料のペーパー口座あり。遠隔ホストは未提供で自分で動かす必要 — [Alpaca公式ブログ](https://alpaca.markets/blog/introducing-official-mcp-server-enabling-multi-market-trading-with-ai-interfaces/); [Alpaca Docs](https://docs.alpaca.markets/docs/alpaca-mcp-server); [GitHub](https://github.com/alpacahq/alpaca-mcp-server)
- Robinhood: 2026-05-27に「Agentic Trading」（ベータ）。外部のAIエージェントをMCPで**専用の口座**につなぎ、その口座に入金した資金だけ使える。ベータは株のみ（オプション・暗号資産・先物等は「近日」）。取引ごとのプッシュ通知、注文のプレビュー、ワンタップで切断。「Robinhoodはエージェントの出力を保証せず、エージェントの判断による損失に責任を負わない。第三者エージェントを管理・監督・監査しない」と明記 — [Robinhood Newsroom 2026-05-27](https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/)
- 各社比較（Finder、2026-12-01更新）: Webull はMCPが2026年4月から稼働（正式発表2026-06-11）、メイン口座で発注、注文ごとの確認・金額上限・銘柄制限・参照専用モードあり。moomoo はメイン口座で、自動執行か毎回承認かを選べる（開始日は記事内で2026-04-23と05-27が食い違う）。Public は2026-03-31から全米口座でMCP。IBKR は注文票を作るが、執行には人の確認が必須。Schwab はClaude向けMCPが調査・下書きのみで無人執行なし。Fidelity・Vanguard は対応なし。SoFi（Composer、2026-06-23）はAIが判断せず事前に決めたルールを執行 — [Finder](https://www.finder.com/stock-trading/best-agentic-trading-platforms)
- IBKR: AIアプリの「Add MCP Server／Custom Connector」に接続先を入れる方式で、ChatGPT・Claude・Grok・Perplexity等に対応。対象の顧客が条件を決めてAIに執行を許す「IBKR Autonomous Trading」（専用の「AI Partition」）というオプションがある。英国サイトは「AIプロバイダーをつなぐと、制御や上限なしに口座の完全な操作権を渡すことになる」と警告。**AI連携はインドと日本では提供されない** — [IBKR AI Integrations（検索結果の抜粋。ページ本体は403で取得できず）](https://www.interactivebrokers.com/en/trading/ai-integrations.php); [Barchart](https://www.barchart.com/story/news/3502328/interactive-brokers-opens-ai-connectivity-to-any-tool-built-on-the-mcp-standard); [Finance Magnates](https://www.financemagnates.com/forex/brokers/interactive-brokers-opened-the-door-to-almost-every-ai-tool-one-name-is-missing/)
  - 食い違い: Finder は「IBKRは人の確認が必須」とし、IBKRの自社ページは「Autonomous Trading で自動執行も可」とする。時期（2026年7月頃の報道）も含め一次の変更履歴は確認できなかった。

**日本**
- マネックス証券が2026-08-19に「MONEX MCP Server」を開始（主要証券会社で初）。ChatGPTのプラグイン、Claudeのカスタムコネクタとして使える。資産状況・入出金履歴・注文状況・投資信託情報の**参照のみで、売買の機能はない** — [マネックス証券 お知らせ](https://info.monex.co.jp/news/2026/20260819_04.html); [Web担当者Forum](https://webtan.impress.co.jp/n/2026/08/20/53145)
- 日本の証券会社でAIエージェントから発注できるMCPは、今回の検索では見つからなかった（下のGaps）。

**Anthropic / Claude**
- 「Claude for Financial Services」: 2025年7月に S&P Capital IQ・Daloopa・Morningstar・PitchBook のコネクタを追加。Claude for Excel をベータで提供 — [Anthropic](https://www.anthropic.com/news/advancing-claude-for-financial-services)
- 2026-02-06「Agents for financial services」: 金融向けエージェントを Claude Cowork・Claude Code のプラグイン、Claude Managed Agents のクックブックとして提供。Excel・PowerPoint・Word のアドイン。ピッチブック・KYC・月次決算等のテンプレート（いずれも機関投資家・金融機関の業務向けで、個人の自動売買向けではない） — [Anthropic](https://anthropic.com/news/finance-agents)
- Claude Code のクラウド定期実行（旧称 routines、2026-04-14頃に開始）: プロンプト・リポジトリ・コネクタをまとめ、Anthropicのクラウドで定期・API・GitHubのきっかけで自動実行。**実行中は承認の確認が出ない**。クラウドは最短1時間間隔、デスクトップと `/loop` は1分 — [Claude Code Docs](https://code.claude.com/docs/en/routines); [Anthropic blog](https://claude.com/resources/articles/introducing-routines-in-claude-code)

**規制・当局**
- FINRA「2026年規制監督報告書」（2025-12-09公表）: 生成AIの独立した章を設け、初めて**AIエージェント**を取り上げた。リスクとして「人の確認なしの自律的な行動」「利用者の意図した範囲・権限を超える行動」「専門知識の不足」を挙げ、エージェントの種類に応じた監督手続きを求める。レイヤリング・見せ玉・仮装売買・SNS由来の取引などの相場操縦の監視の見直しも促す — [FINRA ニュースリリース](https://www.finra.org/media-center/newsreleases/2025/finra-publishes-2026-regulatory-oversight-report-empower-member-firm); [FINRA GenAI章](https://finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/gen-ai); [Debevoise](https://www.debevoise.com/insights/publications/2025/12/finras-2026-regulatory-oversight-report-continued)
- 2026-06-23、米下院金融サービス委員会の民主党議員8人（Foster・Sherman ら）がSECのAtkins委員長に、個人投資家に代わって自律的に売買するAIエージェントについて、投資家保護と証券会社・AI開発者の責任を問う書簡を送付。SECの回答は見つからなかった — [Foster議員 書簡PDF](https://foster.house.gov/sites/evo-subsites/foster-evo.house.gov/files/evo-media-document/foster_sherman-request-for-information-re-agentic-trading-6.23.2026.pdf); [Orrick InfoBytes 2026-07-10](https://infobytes.orrick.com/2026-07-10/democratic-lawmakers-press-sec-on-broker-dealer-and-ai-developer-responsibilities-in-agentic-trading/)
- SECの執行は「AI」をかたる詐欺が中心: 2026年5月、AIボットで21日で100%超の利益を保証したとする1,230万ドルの暗号資産詐欺で提訴。2026年9月、存在しない「AI売買ボット」や「的中率98%のAIシグナル」をうたった TSAI Pro・Cryptoaiml を提訴。SEC・NASAA・FINRAの共同の投資家向け注意喚起「AI and Investment Fraud」がある — [Bloomberg Law](https://news.bloomberglaw.com/ip-law/texas-man-ran-12-3-million-ai-based-crypto-scheme-sec-says); [InvestmentNews](https://www.investmentnews.com/regulation-legal-compliance/fake-signals-frozen-accounts-sec-sues-crypto-ai-platform-over-125m/268436); [Investor.gov](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/artificial-intelligence-fraud)
- 金融庁「AIディスカッションペーパー」: 第1.0版 2025-03-04、第1.1版 2026-03-03。顧客向けサービスのリスク低減を「設計と事前検証」「顧客への適切な説明・注意喚起」「検証・モニタリング」「ガバナンス」の4局面で整理。個人のAI自動売買に特化した記述は確認できなかった — [金融庁 第1.0版](https://www.fsa.go.jp/news/r6/sonota/20250304/aidp.html); [金融庁 第1.1版](https://www.fsa.go.jp/news/r7/sonota/20260303/aidp.html)

### Inferences
- 技術的には「Claude Code のクラウド定期実行 ＋ 証券会社のMCP」で無人のAI発注が組める段階に来たが、(1) 定期実行は承認の確認なしで動く、(2) 証券会社は損失の責任を負わないと明記、(3) 日本居住者はIBKRのAI連携もRobinhood等の米国口座も使えず、国内はマネックスの参照専用のみ、という制約がある。日本の個人がLLMに発注まで任せる環境は、2026年12月時点では整っていない。
- 規制は「監督の考え方の提示」と「AIをかたる詐欺の摘発」の段階。個人がAIエージェントで売買すること自体を制限する規則は見つからなかったが、問題が起きたときの責任の所在は未整理（下院議員の書簡がまさにそれを問うている）。

### Gaps
- moomoo（Futu OpenAPI）・Webull・Public・Schwab の一次情報（各社の発表文）は直接確認できず、Finder の比較記事に依拠した。IBKRの自社ページは403で本文を読めなかった。
- au カブコム（kabuステーションAPI）・立花証券（e支店API）・SBI・楽天などの日本の証券会社で、公式に発注できるMCPがあるかは確認できなかった（コミュニティ製の非公式のものがある可能性はある）。
- OpenAI の金融向けの提供（ChatGPTの証券会社アプリ連携など）と、金融庁がAIによる個人の自動売買について述べた具体的な文言は、調査の回数の都合で確認できなかった。
- SECが2025年6月に「予測データ分析」規則案を撤回したかなど、SEC本体の個人向けAI売買に関する公式声明は確認できなかった。

## 問4: ルールで売買し、LLMは調査と「拒否（見送り）」だけに使う個人投資家への教訓 — LLMが役に立つ所・害になる所

### Takeaway
証拠が示すのは「LLMは数値の時系列や売買の決定そのものは苦手で、局面で成績が入れ替わり、学習期間の過去については答えを覚えている」ということ。売買の決定をルールに任せ、LLMを見送りの判定だけに使う形は、証拠とおおむね合っている。ただし「LLMは上げ相場で保守的すぎる」という長期検証の結果があるので、見送りが勢いの強い銘柄の大きな値上がりを削っていないかを、学習カットオフ後の実データで数え続けることが必要になる。

### Cited Findings
- LLMは数値の時系列データをうまく扱えない（Alpha Arena 創業者の説明） — [ForkLog](https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/)
- 長期・多銘柄で検証すると、LLMエージェントは上げ相場で保守的すぎ、下げ相場で攻めすぎ。買い持ちに有意に負けた。著者の提言は「トレンド検出」「局面に応じたリスク制御」「モデルの大きさより金融の論理」 — [FINSABER arXiv](https://arxiv.org/html/2505.07078v5)
- ニュース・ファンダメンタルズの入力を外すとLLMの成績は下がる（情報を読む部分には価値がある）。一方で扱う銘柄を5→30に増やすと成績が落ちる — [StockBench arXiv](https://arxiv.org/html/2510.02209v2)
- 価格への因果が小さいニュースに反応して損をする、値動きが荒い時に配分を変えすぎる、考えすぎて一貫性が落ちる — [LiveTradeBench arXiv](https://arxiv.org/html/2511.03628v1)
- 一般的な賢さの順位（LMArena）と売買成績は無相関（0.054）。思考型モデルが優れているわけでもない — [LiveTradeBench arXiv](https://arxiv.org/html/2511.03628v1); [StockBench arXiv](https://arxiv.org/html/2510.02209v2)
- 社名を伏せると判断が良くなる（大型株ほど）＝社名から来る先入観が判断を邪魔する — [Glasserman & Lin](https://arxiv.org/abs/2309.17322)
- 学習カットオフ以前の日付では、指示や匿名化をしてもLLMは結果を覚えており、センチメント判定などの判断も汚染される。評価はカットオフ後のデータで行う — [Memorization Problem](https://arxiv.org/html/2504.14765v2); [Gao, Jiang & Yan](https://arxiv.org/abs/2512.23847)
- Alpha Arena の「Max Leverage」形式（全取引で高レバレッジ）でも勝ったのは一部のモデルだけで、シーズン1のレバレッジ付き先物では大半のモデルが30〜60%を失った — [ForkLog S1.5](https://forklog.com/en/ai-model-grok-4-2-triumphs-in-trading-tournament/); [iWeaver](https://iweaver.ai/blog/alpha-arena-ai-trading-season-1-results)
- LLMに確実に残った優位は「ニュースを速く大量に読むこと」（初期反応の的中、小型株・悪材料のドリフト）で、その収益も普及とともに縮小 — [Lopez-Lira & Tang v6](https://arxiv.org/abs/2304.07619v6)
- 証券会社はAIエージェントの判断による損失の責任を負わない — [Robinhood](https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/)

### Inferences（ユーザーの道具1・道具2への当てはめ。いずれも推論であり、検証は未実施）
- **役に立つ所**: ①決算・ニュース・格付け変更などの文章の事実を集めて要約する（StockBench・Lopez-Lira の結果と整合）。②ルールが出した合図に対して「明らかな悪材料（増資・不正・ガイダンス引き下げ等）がある」ときに止める、という限定した見送り。③売買の決定・数値の計算はプログラム（market_data.py 等）に任せ、LLMには計算済みの数値だけを渡す（「時系列が苦手」への対処）。
- **害になる所**: ①勢い（モメンタム）の強い銘柄で、LLMが「過熱」「割高」として見送りを出しすぎると、道具1（半年で+100%・52週高値）の利益の源泉である大きな値上がりを削る（FINSABER の「上げ相場で保守的すぎ」）。②因果の小さいニュースへの過剰反応で、道具2のスイングの入りを不必要に止める（LiveTradeBench）。③有名銘柄の社名から来る先入観（distraction effect）。④2倍レバETFでは、LLMの見送りの誤りもレバレッジ分だけ効く。
- **検証の仕方への含意**: ①NotebookLM（Geminiベース）の著者ペルソナの見送りを**過去の日付で再現（replay）して評価すると、モデルが結果を覚えているため見送りの質が水増しされる**。評価には使用モデルの学習カットオフ以降の日付だけを使うべき。②見送りの価値は「見送った注文がその後どうなったか」を記録して数える（見送った取引の仮想の損益 ＞ 0 なら見送りは損をさせている）。③評価は複数の局面（上げ・下げ）で別々に見る（StockBench・FINSABER で局面により結論が逆転）。④同じ質問への回答のばらつき（StockBench は3回平均）を確かめる。
- **改善の候補**: ①プロンプトで銘柄名を伏せる（社名なしで数値・事実だけ渡す）形を、カットオフ後のデータで比べる。②見送りの理由を「事実の悪材料があるか」に限定し、「割高」「過熱」のような価格の見方では止めない形を比べる。③LLMに発注を任せる（MCP＋定期実行の無人発注）方向は、証拠・責任・日本での利用可否のいずれから見ても、今の道具の趣旨（ルールで決め、LLMは止めるだけ）を変える理由にならない。

### Gaps
- 「LLMを見送り（拒否権）だけに使う」形そのものを検証した学術研究・公開の実績は見つからなかった。上の当てはめはすべて、売買を丸ごと任せた研究からの推論である。
- NotebookLM が使う Gemini の版と学習カットオフの日付は、出典で確認していない（今回の調査範囲外）。
- 勢い（モメンタム）戦略や2倍レバETFにLLMの見送りを重ねた場合の効果を示した研究は見つからなかった。
