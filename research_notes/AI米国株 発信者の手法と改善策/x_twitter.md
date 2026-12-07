# X（旧Twitter）で話題・影響力のある「AI × 米国株」の発信（2024〜2026）：手法・主張・反論・移植できる手法

調査の前提（2026-12-07 調査）:
- X本体は直接取得できなかった（x.com の記事URLは HTTP 402、xcancel ミラーは HTTP 451）。そのため、検索エンジンの索引に載ったポスト本文、Xの長文記事のミラー（youmind）、ニュース記事・ブログ・note・論文で引用された内容を使った。いいね・表示回数が取れたのは一部だけ。
- 投稿日は、出典に日付がないものは X の投稿ID（Snowflake ID）から算出した（`(id >> 22) + 1288834974657` ミリ秒＝UTC）。算出したものには「ID算出」と書いた。
- 表示: 【検証済み】＝第三者が実口座・公開記録で確認、【自己申告】＝本人の主張のみ、【バックテストのみ】＝過去データの計算だけ、【未検証の誇大】＝根拠の提示がない宣伝型。

---

## 問1. Claude Code・ChatGPT・エージェントで売買戦略・バックテスト・自動売買を作って話題になった投稿（と、その後どうなったか）

### Takeaway
話題になった投稿の大半は「〇分で作れた」「$XがYに」という作り方・金額の宣伝で、検証できる売買記録を出したものはほぼない。米国株で数字が比べられるのは、Nof1「Alpha Arena Season 1.5」（実口座・約2週間・32口座中プラスは6）、ChatGPT小型株実験（自己申告・10週で約+32%・途中で終了）、Rallies Arena（報道のみ）くらいで、どれも期間が短すぎて実力の証明にはならない。

### Cited Findings

**A. 「AIに実際のお金で売買させた」実験（米国株が中心）**
- **Nof1「Alpha Arena」Season 1（暗号資産、2025-10-18〜11-03）**: 各モデルに$10,000を渡してHyperliquidで暗号資産の無期限先物を人の介入なしで売買させた。優勝はQwen3 Max（約+22%）で、プラスはDeepSeek V3.1だけ。Claude Sonnet 4.5・Gemini 2.5 Pro・Grok 4・GPT-5はマイナス（媒体によって数字が違い、GPT-5は−62.66%または残高約$3,733）。主催者 Jay Azhang 氏は「LLMが暗号資産市場をどう扱うかを見る最初の実験」と位置づけた。【実口座・主催者の公表（第三者監査なし）】 — [GNcrypto](https://www.gncrypto.news/news/qwen-wins-alpha-arena-season-1-with-22-percent-returns/); [Forklog](https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/); [SCMP](https://www.scmp.com/tech/tech-trends/article/3329784/deepseek-outperforms-ai-rivals-real-money-real-market-crypto-showdown)
- **Alpha Arena Season 1.5（米国株、2025-11-20開始）**: 8モデルが4つのルール（New Baseline / Monk Mode / Situational Awareness / Max Leverage）で売買し、32口座×$10,000＝$320,000。優勝は「Mystery Model」（のちにxAIのGrok 4.20と判明）で+12.11%（$10,000→$12,193）。2位GPT-5.1、3位Gemini 3。 — [Forklog](https://forklog.com/en/news/ai-model-grok-4-2-triumphs-in-trading-tournament); [GNcrypto](https://www.gncrypto.news/news/mystery-model-alpha-arena-season-1-5-winner/); [GNcrypto（開始）](https://www.gncrypto.news/news/alpha-arena-season-1-5-ai-stock-trading-competition/)
  - 第三者のまとめでは、全32口座のうち**プラスで終わったのは6口座だけ**、最良+34.59%・最悪−96.15%（2025年12月初めまで）。【第三者の集計で、原データは未確認】。同じまとめは「Nof1がプロンプト・レバレッジ上限・買い持ちとの比較・有意性の検定を公開していない」と指摘している。 — [Powerdrill](https://powerdrill.ai/blog/alpha-arena-season)
  - 「実際のお金でClaudeが自分で売買した公開テストは、Sonnet 4.5が暗号資産で3週間足らずで−30.8%のものだけ」とするまとめもある。 — [algotrader.ch（検索結果の要約。本文は取得できなかった）](https://algotrader.ch/ai-trading/claude-ai-trading/)
- **ChatGPT 小型株ポートフォリオ実験（Nathan Smith氏、2025年6月〜）**: $100とGPT-4oで、時価総額3億ドル未満の米国小型株だけを売買。ChatGPTが選び、本人が手で発注した。約4週で+23.8%（Russell 2000は約+3.9%、XBIは約+3.5%）。利益の約5割はCADLの1銘柄から。**10週・約+32%の時点で本人が実験を終了**し、ChatGPT対DeepSeekの比較に移った。本人によると、AIは「確率の低いバイオ株のイベントに賭ける」宝くじ型に偏っていった。Redditから始まり、X・ニュースで広まった。【自己申告・極めて短期】 — [Decrypt](https://decrypt.co/332826/high-school-students-chatgpt-trading-bot); [Benzinga](https://www.benzinga.com/markets/equities/25/08/46783783/redditors-100-chatgpt-day-trading-experiment-trounces-two-benchmark-indexes-with-24-returns-here); [本人Substack（アーカイブ）](https://nathanbsmith729.substack.com/p/giving-chatgpt-full-control-over); [Futurism](https://futurism.com/chatgpt-stocks-100-dollars)
- **Rallies Arena（米国株、各モデル$100,000の実口座と報道）**: 2026年12月の報道では、Claudeのポートフォリオは開始以来約+23.9%（同期間のS&P500は約+9.5%）。1年以上持ったNVDAを約−12.7%（約−$1,563）で全部売り、現金は約20%になった。運営者・開始日・ほかのモデルの成績・第三者の監査は記事に書かれていない。【報道のみ・方法は未確認】 — [TokenPost](https://www.tokenpost.com/news/investing/69360)
- **Condor Capital の3日間テスト**: Claude・ChatGPT・Geminiのエージェントに$500ずつ実口座で売買させ、Claudeはプラス、Geminiはほぼ横ばい、売買の多かったChatGPTはマイナス。3日では何も言えない。 — [codedtrip](https://codedtrip.com/en/blog/ai-agents-invest-500-in-stocks)

**B. 「Claude Codeで売買ボットを作った」系の話題の投稿**
- **@zostaff「34分で完全自動の売買ボットを作った、コードは1行も書いていない」（2026-04-11、ID算出）**: Claude Codeとの会話だけで、相場の状態（上昇・下落・横ばい）を判定して戦略を切り替え、売買のたびに13の安全チェック（損切り・サーキットブレーカー・建玉上限・相関）を行い、「カーブフィッティングではないウォークフォワード検証」をし、Alpacaの紙上売買につないだ、「45/45のテストが通過」「ヘッジファンドは数百万払うものを$0で」と主張。返信では「バックテストの結果が1つも出ていない」と指摘された。【未検証の誇大】 — [X投稿（検索索引）](https://x.com/zostaff/status/2042985089122931176); 返信の内容は [検索結果の要約](https://x.com/zostaff/status/2042985089122931176) による
- **@dravenip「Claudeで自分の売買ボットを14分で作るチュートリアル」（2026-10-15、ID算出）**: 「元Metaのエンジニア」が、Claude CodeをMCPでAlpacaにつなぎ、20日/50日移動平均のクロスという単純な戦略を渡す内容。返信で「売買戦略の hello world だ」と切り捨てられた。【作り方の紹介のみ・成績なし】 — [X投稿（検索索引）](https://x.com/dravenip/status/2110702229921685656)
- **@milesdeutscher「Claudeで作った売買ボットで +$168,236」（Xの長文記事、2026-07-10）**: 表示約37.7万、いいね234、リポスト26、ブックマーク812（ミラーの数字）。Claudeに戦略を「買い・売り・損切り・建玉サイズ」のルールに書き直させ、Pine Script v6に変換してTradingViewで検証、取引一覧のCSVをClaudeに渡して改善させる流れ。12の戦略をBTCで試して1つを株にも使った。おまけで取引所のMCPを使い、エージェントが候補を出し人が最終判断する形を紹介。**題名の$168,236の計算根拠は本文にない**。本文の具体的な数字はRSI逆張り（日足）の+$5,251だけで、同じ戦略は4時間足では大きなドローダウンになっている。記事自身の例でも、大半の戦略は買い持ちに勝てていない。【未検証の誇大（題名）／バックテストのみ（本文）】 — [youmind（X記事のミラー）](https://youmind.com/landing/x-viral-articles/build-trading-bot-claude-ai)
- **「19歳の日本の工学部生が$68を$750,000に」（2026年）**: Claude Codeで48時間で作ったボットとされる。中身は暗号資産（Binanceのビットコイン価格を毎秒取得、50以上の市場を同時監視、Polymarketの短期BTC上下市場と見られる）。名前・ウォレット・取引履歴がなく、同じ文面が多数のアカウントでコピーされ、転載のたびに金額が増え、「フォローとコメントで手法を送る」誘導付き。**米国株ではない**。【未検証の誇大】 — [asadwebs](https://asadwebs.com/blog/claude-code-trading-bot-68-to-750k-viral-reality-check)
- 同じ型の「Gravia が$0.90を48時間で$408,292に」（Polymarket）も、伊Money.itが疑問を出している。 — [asadwebs](https://asadwebs.com/blog/claude-code-trading-bot-68-to-750k-viral-reality-check)
- 2026-12-02（ID算出）には「みんなClaude Codeで売買ボットを作ろうとしているが…」とPolymarketのコピートレードへ誘導する投稿もあり、「Claude Codeでボット」が集客の決まり文句になっている。 — [@mahera777](https://x.com/mahera777/status/2128169944617525673)

**C. オープンソースで広く追われているもの（Xでの拡散元）**
- **virattt/ai-hedge-fund（@virattt）**: バフェット・マンガーなど著名投資家を模した18前後のエージェントと専門エージェントが議論して売買判断する「AIヘッジファンド」の模擬。2025-03-04にGitHubトレンド1位、2026-04-14時点で約5.35万スター（集計によって4.7万〜6万）。教育・模擬用で、実運用の成績は出していない。 — [Trendshift](https://trendshift.io/repositories/13080); [Star History](https://star-history.com/virattt/ai-hedge-fund); [KuCoin News](https://www.kucoin.com/news/flash/ai-hedge-fund-buffett-and-munger-agents-go-open-source-on-github)
- **Moon Dev（AI売買エージェントの発信者）**: 48以上のエージェント（主に暗号資産）を公開。「RBI」エージェントはYouTube・PDF・文章から売買アイデアを取り出し、DeepSeek-R1で戦略の論理を抜き出してBacktesting.pyのコードを自動で書く。Telegramの転載では「Claude Codeで売買」「バックテストを回すAI社員」を宣伝しているが、成績の第三者確認はない。フォロワー数は確認できなかった。 — [jimmysong.io](https://jimmysong.io/ai/moon-dev-ai-agents); [Telegram転載](https://t.me/s/sclojure/90891)

**D. 検証を伴った実践報告（話題性は小さいが中身がある）**
- **Brandon Wilson「Claudeに株の戦略を作らせ、正直なやり方で検証した」（2026-10-12）**: 米国株（S&P500比較、IBKR紙上口座）。Claudeは低ベータ＋質（ROIC・FCF利回り・自社株買い）の6指標で採点する四半期入れ替え（10〜15銘柄）を設計し、データでモメンタムが弱かったので外した。**2024年以降をあらかじめ取り分けて最後にだけ使い**、上場廃止銘柄のデータがそろう2016年から始めて生存者バイアスを避けた。結果: 学習期間（2016–2023）年率10.8%（S&P 12.6%）、最大下落36.6%。取り分け期間（2024/1–2026/10）年率14%（S&P 20%）、最大下落11.6%（S&P 18.8%）。コスト・税は含まない。ウォークフォワードは未実施。教訓は「数字が受け入れられる所で調整をやめる」「すごすぎるバックテストは過剰適合の警告」「AIは案を出す係で、判定役にしない」。【バックテスト＋取り分け期間、自己申告】 — [Quant Ascent（Substack）](https://quantascent.substack.com/p/i-had-claude-design-a-stock-strategy)
- 公開されたClaude製のボットのうち記録の一番そろったものでも、15の戦略を検証して残したのは1つだった、とするまとめがある — [algotrader.ch（検索結果の要約。本文は取得できなかった）](https://algotrader.ch/ai-trading/claude-ai-trading/)。AlpacaにつないだGitHubのボットは「バックテストの成績が実際の売買に移らない」と書き、PF（総利益÷総損失）は大型株1.52、スキャナーで選んだ銘柄1.08 — [chule305/alpaca-bot（検索結果の要約）](https://github.com/chule305/alpaca-bot)。Alpacaの暗号資産のバックテスト基盤では、往復約0.7%のコストを引くと全候補が負けた — [ryan-swann/claude_trade PR #7（検索結果の要約）](https://github.com/ryan-swann/claude_trade/pull/7)
- 「Claude Codeで900時間以上」の実践記事（Roman Blackwood氏、2026-03-13）: コードを書く前にClaudeに確認の質問をさせて、データ源・時間軸・売買ルール・決算日・売買停止・窓開けの扱いを決める。CLAUDE.mdに前提（データの形式・紙上口座・リスクのルール・データの癖）を書いておく。「指示があいまいだと自信満々の推測が返る」。ただし過剰適合・先読み・検証の方法には触れておらず、成績の数字もない。 — [AI in Trading（Substack）](https://aiintrading.substack.com/p/claude-code-trading-900-hours)

### Inferences
- 話題の大きさと中身の信頼度は逆の関係に近い。いいね・表示が大きいのは金額を題名にした宣伝型（多くは暗号資産・Polymarket）で、米国株を取り分け期間やコスト込みで検証した報告は話題にならない。
- 「AIに裁量で売買させる」実験（Alpha Arena・ChatGPT小型株・Rallies）は、数週間〜1年で1本の結果しかなく、銘柄の偏り（CADLの1銘柄、宝くじ型）や、一般のモメンタム・相場全体の上げとの区別ができない。ユーザーのツールのような「ルールを決めて長期間で検証する」形と比べられる材料にはならない。
- 話題の投稿で一番多い使い方（Claudeにルールをコードにさせる→バックテスト→取引一覧を渡して改善させる）は、改善を繰り返すほど過剰適合が進む形で、問2・問4の批判がそのまま当てはまる。

### Gaps
- @zostaff・@dravenip・@sora19ai などX投稿のいいね・表示回数はX本体が取得できず確認できなかった。返信の内容も検索結果の要約によるもので、原文は確認できていない。
- Rallies Arenaの運営者・開始日・他モデルの成績は見つからなかった。
- Alpha Arena 1.5の「32口座中プラスは6」は第三者の集計で、Nof1の原データで確かめていない。
- 「Claude CodeでIBKRのMCPにつないで米国株を自動売買し、長期の実績を公開している」話題の投稿は見つからなかった。

---

## 問2. 有名なクオンツ・システム売買の発信者は、AIを使った戦略研究について何を勧め、何を警告しているか

### Takeaway
一番はっきりした発言は Rob Carver で、「AIは案を出すのには使ってよいが、自分が作った戦略のバックテストを自分で採点させてはいけない（自分の宿題を自分で採点させない）」「学習データが結果を汚す」と言っている。学術側でも「LLMは学習済みの将来の株価を覚えているので、過去のバックテストが良く見える（先読み・記憶のリーク）」「期間と銘柄を広げるとLLM戦略の優位は大きく縮む」という結果が2025〜2026年に続けて出ている。

### Cited Findings
- **Rob Carver（@investingidiocy、元AHL、qoppacブログ）**:
  - 「Introducing True Backtesting」（2026-11-27）。元の副題は「AIの時代のバックテストの手順」。アイデアの出どころとして「今ならごく最近までのデータで学習したLLM」を挙げ、その上で「AIのある世界ではさらに重要」と書いている。手順: (1) 暗黙の当てはめを避けるため、ルールは逆向きも含めて検証する、(2) 結果を見てからアイデアを捨てない（バックテストは「書き込み専用」で、後で重みが0になっても残す）、(3) 全期間での最適化をしない、(4) 重みは毎年、過去の長い期間だけで当て直し、翌年で検証する、(5) レバレッジ・コスト・想定ドローダウンは全期間の結果ではなくこの検証から決める。 — [qoppac.blogspot.com](https://qoppac.blogspot.com/2026/11/introducing-true-backtesting.html); [GitHub issueの要約](https://github.com/JohnGavin/historical/issues/1101)
  - Top Traders Unplugged「SI427: Don't Let AI Mark Its Own Investment Homework ft. Rob Carver」（2026年）。まとめ記事によると、AIは自分が作るのを手伝った戦略のバックテストを判定してはいけない、市販モデルの学習データが結果を汚しうる、役に立つのはアイデア出し・研究の要約・人が確かめられる小さなコード、AIはアルファの元を自分では作れない、AIは混雑（同じ売買に人が集まること）を悪化させうる。番組紹介の文は「モデルが戦略を作り、バックテストを書き、結果を素晴らしいと宣言する」。【まとめ記事経由。番組本文はボット対策で取得できず】 — [Top Traders Unplugged（エピソードページ）](https://www.toptradersunplugged.com/captivate-podcast/si427-dont-let-ai-mark-its-own-investment-homework-ft-rob-carver/); [AlphaMaven（検索結果の要約）](https://alpha-maven.com/news/managed-futures/rob-carver-says-ai-can-draft-your-trading-strategy-but-must-never-grade-its-own-backtest-biggo-finance); [The Daily Scout](https://thedailyscout.com/s/EM-xCYnbaC8)
- **Maple Research（@Maple_Research、2026-11-24 ID算出）**: AIでアイデア→コード→バックテストが安くなった結果、「見かけだけ良い戦略」が増えると警告。リスクは過剰適合とデータのリーク。対策として「仮説を出す・実装する・独立に反証する・経済的な理由を考える」を別々の担当に分け、1本の自動パイプラインを信用しない、と勧めている。 — [The Daily Scout（要約）](https://thedailyscout.com/s/EM-xCYnbaC8); [X投稿](https://x.com/Maple_Research/status/2125260535365288274)
- **Corey Hoffstein（@choffstein）**: AI特有の発言は見つからなかった。よく引用されるのは2023-08-28（ID算出）のスレッド「バックテストは確率過程の1回の実現にすぎない。悪いバックテストを見たことがある人はいない。業界がバックテストを疑うのは当然」。 — [X投稿](https://x.com/choffstein/status/1696200568383979851)
- **López de Prado（とBailey）**: LLMについての本人の発言は見つからなかった。AI時代によく引用されるのは「全パラメータの組み合わせを探して最良を選ぶと、ほぼ確実に過剰適合したバックテストになる」「多数の試行の中から最大シャープだけを報告する」問題（偽の戦略の定理）。 — [JRSS Significance（2021）](https://academic.oup.com/jrssig/article/18/6/22/7038278)
- **Ernie Chan**: LLMについての本人の発言は今回の検索では見つからなかった。LLM売買の論文では、生存者バイアス・先読みバイアス・データスヌーピングの3つの定義として引用されている。 — [arXiv 2505.07078](https://arxiv.org/html/2505.07078v2)
- **Quantpedia**: ChatGPTをクオンツ分析に使う1年後の検証記事で、複雑すぎるモデルは過去データの雑音を拾って過剰適合しやすいと指摘。 — [Quantpedia](https://quantpedia.com/one-year-later-is-chatgpt-finally-worth-using-for-quantitative-analysis/)
- **学術研究（Xの金融クラスタでよく回る）**:
  - **FINSABER（Li・Kim・Cucuringu・Ma、arXiv 2505.07078、2025-05初版、KDD 2026採択）**: 20年・100銘柄以上で検証すると、それまで報告されていた**LLM戦略の優位は大きく縮む**。短い期間・狭い銘柄の検証は生存者バイアスとデータスヌーピングで過大評価になっていた。上げ相場ではLLM戦略は慎重すぎて指数に負け、下げ相場では強気すぎて大きく負ける。結論は「複雑な仕組みより、トレンドの判定と相場の状態に応じたリスク管理が必要」。 — [arXiv](https://arxiv.org/abs/2505.07078)
  - **先読み（記憶）バイアスの検定（Gao・Jiang・Yan、arXiv 2512.23847、2025年末）**: LLMの予測の見かけの予測力は記憶で大きく膨らみ、株価リターンのように広く報道される数字で一番ひどい。 — [arXiv](https://arxiv.org/html/2512.23847v1)
  - **Glasserman・Lin（2023、arXiv 2309.17322）**: 先読みバイアスはリターンを上に偏らせる方向に働く。社名を伏せたニュース見出しの方が成績が良く、社名による「気が散る」効果もある。 — [arXiv](https://arxiv.org/abs/2309.17322)
  - **Look-Ahead-Bench（Benhenda、2026-01）**: 公開されているLLMの金融エージェントの多くは、学習データの終わりより後の期間では基準に勝てない。 — [arXiv 2601.13770](https://arxiv.org/pdf/2601.13770)
  - **「Profit Mirage」（テキサス大の解説）**: LLMの金融エージェントは「覚えている過去を暗唱している」だけのことがある。 — [UT Austin McCombs](https://news.mccombs.utexas.edu/research/keeping-humans-in-the-loop/)
  - エージェント型のAI研究システム62件のレビューでは、厳しい期間外の検証で成功率が崩れる（QuantSeekerのまとめ）。個人の実験で、バックテストの平均シャープ0.65が未見のデータで0.12に落ちたという報告もある（逸話）。 — [QuantSeeker](https://www.quantseeker.com/p/weekly-research-recap-a18)
- **注意（誤情報の訂正）**: QuantConnectの「Concerning Developments in Our Agentic Quant Research」は検索結果では「エージェントが怪しいバックテストを検出した警告」と要約されたが、**本文はエイプリルフールの冗談記事**（エージェントが有給休暇の規定を探し、組合を作る話）だった。根拠に使わないこと。 — [QuantConnect](https://www.quantconnect.com/announcements/20479/concerning-developments-in-our-agentic-quant-research/)

### Inferences
- 専門家の助言は「AIに作らせるのは良いが、検証は別の仕組みで、AIが知らない期間で、結果を見て捨てない形で行う」にまとまる。Carverの「捨てない・逆向きも検証・レバレッジは期間外の結果から」は、ユーザーが「却下した改善案」を台帳として残す形と一致する。
- 先読み（記憶）バイアスは、LLMに銘柄名と日付を見せて判断させる部分（ユーザーのツール2の著者ペルソナの拒否権）の過去の再現で特に問題になる。ルールの計算だけならLLMは関わらないので影響しない。

### Gaps
- Ernie Chan・López de Prado・Kris Longmore（Robot Wealth）・Dave Mabe・Jason Buck・Moontower がLLM・Claude Codeについて具体的に述べたX投稿は、今回の検索では見つからなかった（なかったという意味ではなく、取得できなかった）。
- Carverのポッドキャストでの発言の原文（逐語）はボット対策で取得できず、まとめ記事に頼った。

---

## 問3. 日本側（米国株クラスタ・botter界隈）の話題の投稿、フォロワー、主張、検証できるか

### Takeaway
日本の話題は「Claude Codeで米国株の分析・自動売買を半自動化した」という作り方の紹介が中心で、米国株で成績を公開した有名アカウントは見つからなかった。botter界隈（UKI氏のまとめ）は暗号資産・FX・日本株が中心で、利益の主張は大きいが根拠のないものが多く、UKI氏自身が「商材らしきポストがそれなりの割合で混ざっていた」と注意している。

### Cited Findings
- **UKI（@blog_uki、note: uki_profit）「botterのAIエージェント活用状況まとめ」（2026-11-30）**: Claude CodeにX APIを使わせてbotterのAI活用の投稿を集め、まとめた記事。フォロワー数は記事に記載なし。主な内容: — [note](https://note.com/uki_profit/n/n02299eeb0900)
  - UKI氏の助言: 個別のアルファより**リスクプレミアム**を狙う方が、急に効かなくなりにくい。「商材らしきポストもそれなりの割合で混ざっておりました」。アルファは速く消費されているが、まだ尽きてはいない。過渡期。
  - **@FXWOLF2（WOLF）**: LLMで戦略のアイデアを集め→Python/PineScript/MQLでバックテスト→調整→**統計的な検定**→デプロイ、を半自動化。約1か月の試行錯誤。毎週エージェントに環境を見直させる。成績の数字はなし。【自己申告】
  - **@stkinvest_blog（shinshin、S級）**: Claudeのメモリに残した検証の大半は「失敗・再提案しない」と記録しており、多くの候補を捨てて戦略を作った。【自己申告】
  - **@maspro（ますぷろ）**: 自動売買のログを集めてAIに見直させ、修正の指示書を書かせて直す。「修正指示書くらいは読んでから実行させる」。
  - **@yoshiso44**: AIエージェントで有価証券報告書から定性スコアを抜き出し、TOPIX1000でロングショートを作成（約1時間・API代約$5）。FF3の残差の推移を示しただけで、リターンの数字はなし。【バックテストのみ】
  - **@pyon**: 日本株の最小構成はGPT/Claude＋J-Quants＋EDINETDB light（月約6,000円）。
  - **@InvestDentist（無名Dentist）**: JPXの信用残PDFの自動収集、ADRの朝レポート、J-Quantsでの取っ手付きカップ形の検出をエージェントに任せる。成績はなし。
  - 暗号資産のbotter（@nomi_po4 Claude Max20を6アカウントで裁定・1か月約500万円、@clevloger_sub 合計3,000万円超、@mikumo_hk 月に給料1か月分 など）は**全部自己申告で根拠の記録なし**。
- **richmanbtc**: 「バックテストの成績が上がれば汎化性能も上がる」という前提を検証する構造の議論が、ほかのブログで要約されている（本人の原文は未確認）。 — [検索結果の要約](https://note.com/uki_profit/n/n02299eeb0900)
- **Qiita「そのバックテスト、約定を甘く数えていない？」**: 多くの試行から最良を選ぶと偶然の最大値を見ている可能性があり、試行が増えるほど偶然そろう（UKI氏のサイコロのたとえ）。損益を平均0に寄せて復元抽出し、運だけで出る平均と比べる検定を紹介。 — [Qiita](https://qiita.com/hc_terashima/items/cffc46ceb86584b3c08e)
- **てちお（note: techio_note）「『Claude Codeで投資自動化、60秒で完成』がバズってたので、ガチで作ったら2ヶ月かかった話」（2026-06-11）**: 非エンジニア。Claude Codeで戦略・実装・銘柄評価のエージェントを分け、Codexを独立した検証役にした。米国株・過去5年・手数料込みで**勝率53.6%**（リターンの記載なし）。見つかった問題: (1) データが今上場している銘柄だけで生存者バイアス、(2) 勝率だけでは平均損益が負けうる、(3) Codexの点検で、条件次第で効かないキルスイッチ、3営業日未満の建玉で効かない損切り（コメントでは「正しい動作」と書かれていた）を発見、(4) 発注が寄り付き前で絶対に約定しない設計だった（テストもAIの点検も通過し、本番4日前に発見）。「『AIに繋いだら勝てる時代』ではない」。有料記事の宣伝を含む。【バックテストのみ・実運用は記事時点で未開始】 — [note](https://note.com/techio_note/n/ne71ecc718c5d)
- **@SuguruKun_ai「毎朝米国株を自動売買してSlackに会社名つきで報告するAIエージェント」をClaude Codeで作ったやり方（X記事、2026-07-06 ID算出）**: Alpacaで発注し、いきなり実弾ではなく紙上売買から回す設計。成績の数字は検索結果からは確認できず（X記事は取得不可）。 — [X記事（検索索引）](https://x.com/SuguruKun_ai/article/2073941560245571676); [検索結果の要約](https://search.yahoo.co.jp/realtime/search?ei=UTF-8&p=claude+code+%E6%A0%AA&rkf=1)
- **@sora19ai「投資家なら全員これ読むべき。Claude Codeで株取引半自動化。」（2026-03-18 ID算出）**: AI自動化の発信者による紹介投稿。成績の数字・反応数は確認できず。 — [X投稿（検索索引）](https://x.com/sora19ai/status/2034382209566847341)
- **NoA「Claude Codeで作った自動売買システムをCodexで作り直した話」**: 本番に近づけると、設定の整合性・発注まわり・安全停止・バックテストとのズレなど多くの穴が見つかった。 — [note](https://note.com/clear_cosmos389/n/n596beb69af48)
- **Qiita「Claude Codeで株式投資のバックテストを自動化した（Yahoo Finance MCP × Notion）」**: 作ったのは自動売買ではなく、ルール変更の承認と注文は人が行うと明記。 — [Qiita](https://qiita.com/okikusan-public/items/f468381c5a2c21311bda)
- **dotai「Claudeで株分析」**: Claude Codeに自動でバックテストさせた例（14日モメンタム＋移動平均乖離、学習期間シャープ1.64・検証期間1.36）。「約定タイミングや取引コストを現実的に設定しないと、理論値と実運用で大きくズレる」。【バックテストのみ】 — [dotai](https://dotai.jp/times/articles/1012)
- 2024年の時点では「ChatGPTで株取引スクリプトを作ってバックテスト」（@IT編集後記、2024-02）程度で、話題は2025〜2026年のClaude Code以降に集中している。 — [@IT](https://atmarkit.itmedia.co.jp/ait/articles/2402/05/news024.html)

### Inferences
- 日本で「米国株×AI」で成績を公開して検証できる有名アカウントは見つからなかった。中身のある発信（UKI・WOLF・shinshin・てちお）に共通するのは「失敗した検証を記録して再提案させない」「別のAIで点検する」「検定・コスト・約定を厳しく見る」で、ユーザーの台帳（却下した案の記録）の方針と同じ。
- botterの利益の主張は暗号資産の裁定・高頻度が中心で、米国株の日足スイングやモメンタムには移らない。

### Gaps
- UKI・richmanbtc・塩辛botter などのフォロワー数は取得できなかった（X本体に届かないため）。
- 塩辛botterのAI関連の発信は見つからなかった。
- Togetterで「AIで米国株」が大きく話題になったまとめは見つからなかった。

---

## 問4. 返信・引用で繰り返し出る批判・注意点

### Takeaway
批判は7つに集約できる。(1) 成績の根拠がない宣伝型、(2) バックテストの結果そのものがない、(3) 戦略が単純すぎる、(4) 過剰適合・多重検定（たくさん試して最良だけを見せる）、(5) LLMの記憶による先読み、(6) 生存者バイアス・コスト・約定の甘さ、(7) テストが通っても本番で動かない実装のバグ。

### Cited Findings
- 宣伝型の見分け方: 同じ文面のコピー、名前・口座・取引履歴がない、転載のたびに金額が増える、「フォロー・コメントで手法を送る」誘導。 — [asadwebs](https://asadwebs.com/blog/claude-code-trading-bot-68-to-750k-viral-reality-check); 「商材らしきポストもそれなりの割合で混ざっておりました」 — [UKI note](https://note.com/uki_profit/n/n02299eeb0900)
- 「バックテストの結果が1つも出ていない」（@zostaffへの返信）、「売買戦略の hello world」（@dravenipの移動平均クロスへの返信）。 — [検索結果の要約（zostaff）](https://x.com/zostaff/status/2042985089122931176); [検索結果の要約（dravenip）](https://x.com/dravenip/status/2110702229921685656)
- 題名の金額と本文の中身の不一致（$168,236の根拠がなく、本文の例の多くは買い持ちに負けている）。 — [youmind](https://youmind.com/landing/x-viral-articles/build-trading-bot-claude-ai)
- 過剰適合・多重検定: 「最良だけを報告する」偽の戦略の定理 — [JRSS Significance](https://academic.oup.com/jrssig/article/18/6/22/7038278); 試行が増えるほど偶然そろう — [Qiita](https://qiita.com/hc_terashima/items/cffc46ceb86584b3c08e); AIに自分の宿題を採点させない — [Daily Scout](https://thedailyscout.com/s/EM-xCYnbaC8)
- LLMの記憶による先読み — [arXiv 2512.23847](https://arxiv.org/html/2512.23847v1); [arXiv 2309.17322](https://arxiv.org/abs/2309.17322); [Look-Ahead-Bench](https://arxiv.org/pdf/2601.13770)
- 生存者バイアス・期間の短さ — [FINSABER](https://arxiv.org/abs/2505.07078); [てちお note](https://note.com/techio_note/n/ne71ecc718c5d)
- コスト・約定: 往復約0.7%のコストで全候補が負け — [GitHub PR](https://github.com/ryan-swann/claude_trade/pull/7); 約定タイミングとコストで理論値と実運用がズレる — [dotai](https://dotai.jp/times/articles/1012); 紙上口座でも注文の確認から約定までの値動きで$25,000の目標が約$23,600になった — [Quant Ascent](https://quantascent.substack.com/p/i-had-claude-design-a-stock-strategy)
- 実装のバグ（損切り・キルスイッチ・発注時刻）はテストとAIの点検を通っても残る — [てちお note](https://note.com/techio_note/n/ne71ecc718c5d); [NoA note](https://note.com/clear_cosmos389/n/n596beb69af48)
- 短期の実口座実験は1銘柄・宝くじ型の偏りで決まる（CADLで利益の約5割、バイオのイベント狙いへの偏り） — [Decrypt](https://decrypt.co/332826/high-school-students-chatgpt-trading-bot); 主催者がプロンプト・レバレッジ上限・比較基準・有意性の検定を公開していない — [Powerdrill](https://powerdrill.ai/blog/alpha-arena-season)

### Inferences
- 批判の多くは、ユーザーのツールがすでに対処している（S&P500全体のルール型、長期のバックテスト、台帳）。残るリスクは「台帳で何十もの案を試した結果、採用した今のルール自体が多数の試行の中の最良になっている」こと（多重検定）と、「著者ペルソナの判断の過去の再現にLLMの記憶が混ざる」ことの2つ。

### Gaps
- 引用ポスト・返信の原文と反応数は、X本体が取得できず確認できなかった。

---

## 問5. 信頼でき、ユーザーのツールに移せる手法（調査からの抽出）

### Takeaway
話題の投稿の「AIに売買させる」部分は移す価値がない。移せるのは検証の作法で、(1) 最後にだけ使う取り分け期間、(2) 結果を見て捨てない・逆向きも検証する台帳、(3) 試した回数を考えた有意性の検定（並べ替え・平均0に寄せた復元抽出）、(4) 作る役と検証する役を別のAIか別の仕組みに分ける、(5) LLMを使う判断は学習データの終わりより後の期間だけで評価する、(6) 相場の状態に応じたリスク管理の効果をLLMではなくルールで確かめる、の6つ。

### Cited Findings
- 取り分け期間（2024年以降をあらかじめ取り分け、最後に1回だけ評価）と「数字が受け入れられる所で調整をやめる」 — [Quant Ascent](https://quantascent.substack.com/p/i-had-claude-design-a-stock-strategy)
- 書き込み専用のバックテスト・逆向きも検証・重みは毎年過去だけで当て直す・レバレッジと想定ドローダウンは期間外の結果から — [Rob Carver](https://qoppac.blogspot.com/2026/11/introducing-true-backtesting.html)
- 損益を平均0に寄せた復元抽出で「運だけで出る成績」と比べる — [Qiita](https://qiita.com/hc_terashima/items/cffc46ceb86584b3c08e)
- 仮説・実装・反証・経済的な解釈を別々にする — [Maple Research（要約）](https://thedailyscout.com/s/EM-xCYnbaC8); 別のAI（Codex）で点検する「三角測量」 — [てちお note](https://note.com/techio_note/n/ne71ecc718c5d)
- 失敗した検証をメモリに残して再提案させない — [UKI note（shinshin）](https://note.com/uki_profit/n/n02299eeb0900)
- LLMの判断は学習データの終わりより後で評価し、社名を伏せた場合とも比べる — [arXiv 2512.23847](https://arxiv.org/html/2512.23847v1); [Look-Ahead-Bench](https://arxiv.org/pdf/2601.13770); [arXiv 2309.17322](https://arxiv.org/abs/2309.17322)
- LLM戦略は上げ相場で慎重すぎ、下げ相場で強気すぎる。必要なのはトレンドの判定と相場の状態に応じたリスク管理 — [FINSABER](https://arxiv.org/abs/2505.07078)
- 個別のアルファよりリスクプレミアムを狙う方が急に効かなくなりにくい — [UKI note](https://note.com/uki_profit/n/n02299eeb0900)

### Inferences（ユーザーのツールへの当てはめ。検証前の案で、採用を勧めるものではない）
- **ツール1（2倍株モメンタム）**: 売買の数が少ないので、成績は数少ない大きな当たりに頼っている可能性がある（ChatGPT実験のCADLと同じ構造）。「上位1〜2件の取引を除いた成績」と、「売買日をずらした並べ替え（シャッフル）検定」で運の寄与を確かめる価値がある。55.7%・189日のような細かい数字は、Carverの言う「結果から選んだパラメータ」に当たる可能性があるので、近くの値（50%・60%、150〜250日）で成績が崩れないかの確認が先。
- **ツール2（87銘柄スイング＋著者ペルソナの拒否権）**: ペルソナの拒否権を過去の日付で再現するとき、LLMはその後の株価を覚えている可能性がある（記憶による先読み）。過去の再現でペルソナの効果を測るなら、(a) 使ったモデルの学習データの終わりより後の期間だけで比べる、(b) 銘柄名・日付を伏せたプロンプトと比べる、の2つで先読みの影響を確かめられる。すでに「ペルソナの確認」は却下済みなので、拒否権も同じ手順で測り直す価値があるかどうかの判断材料になる。
- **台帳全体**: 試した案の数（却下した案も含む）を数えて、今のルールの成績が「その数の中の最良」として有意かを確かめる（多重検定の補正、Deflated Sharpe）。却下した案は捨てずに残す今の運用は、Carverの「書き込み専用」と同じ方向。
- 話題の投稿から新しい「売買ルール」として移す価値のあるものは見つからなかった（多くは移動平均クロス・RSI逆張り・暗号資産の裁定で、ユーザーの却下済みの案より単純）。

### Gaps
- Xの話題の投稿の中に、米国株の個別モメンタムや2倍レバETFのスイングをAIで長期検証して公開したものは見つからなかった。
- 上の当てはめは調査からの推論で、ユーザーのデータでは検証していない。
