# 英語圏YouTube等の「AI × 米国株・ETF売買」発信者（2024–2026）— 手法・規模・成績の検証可能性

調査日: 2026-12-07。成績の主張にはすべて次のラベルを付けた。
- 「検証済み（方法）」= 第三者が確かめられる形（公開ログ・公開ポートフォリオ・主催者の公開記録など）
- 「自己申告」= 本人の動画・記事・SNSでの申告のみ
- 「バックテストのみ」= 過去データでの試算のみ
- 「紙上取引」= Alpacaなどの paper trading（実弾ではない）

注意: YouTubeの動画ページは今回の取得ツールでは本文が取れず（フッターのみ返った: https://www.youtube.com/watch?v=UGSH0nAV-o4 ）、登録者数・再生数は第三者の集計サイト（outlierkit, SponsorRadar）や要約サイトに頼った。数値の日付が不明確なものはそう書いた。

## Q1. 最も見られている／話題の発信者は誰か（チャンネル・登録者数・代表動画）

### Takeaway
2026年に「AI×米国株」で再生数が最も大きいのは、トレーダーではなくAI自動化系のNate Herk（登録者約110万）の「Claude/GPTを24時間トレーダーにする」動画群（各50〜60万回再生級）で、次いでMoon Dev（約11万、暗号資産中心）、Miles Deutscher（主にX/Skool）、Humbled Trader（ブログ記事で確認）など。体系的トレーダー側ではDave Mabe（ポッドキャスト Line Your Own Pockets）、学術・運用側ではAlejandro Lopez-Lira、実験型ではNathan Smith（ChatGPT Micro-Cap Experiment）とnof1のAlpha Arenaが最も議論された。

### Cited Findings

**A. Nate Herk（チャンネル: Nate Herk | AI Automation、コミュニティ: AI Automation Society on Skool）**
- 登録者 1.1M、総再生 59.4M、動画 542本（outlierkit、ページ表示「Last updated: 10/11/2026」。2026年10月頃の値と推定） — [outlierkit](https://outlierkit.com/channel/nateherk)
- 「I Turned Claude Into a 24/7 Trader」637.0K回再生（同ページのスナップショット時点で投稿154日前）、「I Turned GPT-6 Astra Into a 24/7 Stock Trader (tutorial)」546.0K回再生（投稿31日前） — [outlierkit](https://outlierkit.com/channel/nateherk)
- Claude版の動画は別題名でも流通している: 「I Built a 24/7 Claude Stock Trading Bot (It Actually Worked)」 — [YouTube](https://www.youtube.com/watch?v=UGSH0nAV-o4)、「How to Build a 24/7 Claude Code Trading Agent with Opus 4.7 and Routines」（約500K回再生と要約サイトが記載） — [glasp](https://glasp.co/youtube/6MC1XqZSltw)、「I Turned Claude Opus 4.7 Into a 24/7 Trading Agent Using Routines」（2026-04-17付の記録） — [openclawdatabase](https://openclawdatabase.com/news/videos/2026-04-17-claude-opus-47-trading-agent-routines/)。同一動画のタイトル変更か別動画かは確認できず。
- Skool告知「New Video: I Turned Claude Opus 4.7 Into a 24/7 Trader」 — [Skool](https://www.skool.com/ai-automation-society/new-video-i-turned-claude-opus-47-into-a-247-trader)
- GPT-6 Astra版のSkool告知は「Sep 7」付（年表示なし、文脈上2026年）で、$10,000の実弾7日間チャレンジとして紹介 — [Skool](https://www.skool.com/ai-automation-society/new-video-i-turned-gpt-6-astra-into-a-247-stock-trader-tutorial)、X記事「How to Make GPT-6 Astra Trade Stocks for You」 — [X](https://x.com/nateherk/article/2097016844984930317)
- それ以前に、OpenClawで作ったボット「Bull」で別の人物（Samin）と$10,000ずつの30日対決をしている（二次情報） — [MindStudio](https://www.mindstudio.ai/blog/ai-trading-bot-openclaw-10000-challenge)

**B. Moon Dev（@moondevonyt）**
- 米国拠点、登録者113,000人（SponsorRadar。計測日は不明、掲載の最新動画は2026年8月まで） — [SponsorRadar](https://sponsorradar.com/channels/moondevonyt)
- 公式コードは github.com/moondevonyt/moon-dev-ai-agents（DeepWikiによる） — [DeepWiki](https://deepwiki.com/moondevonyt/moon-dev-ai-agents)。スター数3,704（SourcePulse、日付不明） — [SourcePulse](https://www.sourcepulse.org/projects/17200401)
- 代表的な題名: 「this trading bot is too good to share on the internet but i do anyway」 — [opentools要約](https://opentools.ai/youtube-summary/this-trading-bot-is-too-good-to-share-on-the-internet-but-i-do-anyway)、「working on my trading bots til 10% per day」 — [chaindesk要約](https://chaindesk.ai/tools/youtube-summarizer/working-on-my-trading-bots-til-10-per-day-VYGIGYMb5rk)、「jim simons rrs strategy replicated with openai heres how step by step」 — [opentools要約](https://opentools.ai/youtube-summary/jim-simons-rrs-strategy-replicated-with-openai-heres-how-step-by-step)、「i cracked the code to TRADING VIEW with CLAUDE CODE」 — [recapio（2026-12-01閉鎖）](https://recapio.com/digest/i-cracked-the-code-to-trading-view-with-claude-code-by-moon-dev)

**C. Miles Deutscher（@milesdeutscher、元は暗号資産の発信者。X記事・Skoolが中心）**
- X記事「I Built A Trading Bot With Claude That Made +$168,236」（2026-07-10掲載） — [YouMindのX記事アーカイブ](https://youmind.com/landing/x-viral-articles/build-trading-bot-claude-ai)
- X記事（IBKR×Claude Codeの3段階ボット構築、2026-09-25） — [YouMindのX記事アーカイブ](https://youmind.com/landing/x-viral-articles/build-ai-stock-trading-bot)
- 無料Skool（skool.com/milesdeutscherfinance）へ誘導 — 同上

**D. Humbled Trader（デイトレード系の大型チャンネル。今回は動画ではなくブログで確認）**
- ブログ「How to Build an AI Trading Bot with Claude Code and Interactive Brokers」 — [humbledtrader.com](https://www.humbledtrader.com/blog/ai-trading-bot-claude-ibkr/)

**E. Dave Mabe（体系的トレーダー。ポッドキャスト Line Your Own Pockets を Michael Nauss, CMT と共同ホスト。バックテストの日刊ニュースレター）**
- 「バックテストと体系的戦略開発の人気日刊ニュースレターを書き、Line Your Own Pocketsをホスト」と紹介（Chat With Traders #318） — [metacast](https://metacast.app/podcast/chat-with-traders/BWeUo6jw/318-dave-mabe-the-shift-to-systematic-trading-building-backtested-confidence/IFxQsjtm)
- IBKR Campusへの寄稿「Stop Treating Claude Like Your Trading CEO」 — [IBKR Campus](https://www.interactivebrokers.com/campus/ibkr-quant-news/stop-treating-claude-like-your-trading-ceo/)、「You Want to Backtest a Strategy. Claude Wants to Start a Software Company」 — [IBKR Campus](https://www.interactivebrokers.com/campus/ibkr-quant-news/you-want-to-backtest-a-strategy-claude-wants-to-start-a-software-company/)（いずれも本文は403で取得不可、検索結果の要旨のみ）
- エピソード「Using AI Agents to Backtest Strategy Ideas」（2026-03-16） — [transistor](https://share.transistor.fm/s/5cff6777)

**F. Nathan Smith（Reddit/Substack/HackerNoon/GitHub: LuckyOne7777、「ChatGPT Micro-Cap Experiment」）**
- 高校生による$100の実弾実験として報道（Decrypt 2025年8月） — [Decrypt](https://decrypt.co/332826/high-school-students-chatgpt-trading-bot)、[Benzinga](https://www.benzinga.com/markets/equities/25/08/46783783/redditors-100-chatgpt-day-trading-experiment-trounces-two-benchmark-indexes-with-24-returns-here)
- Substack — [nathanbsmith729.substack.com](https://nathanbsmith729.substack.com/)、GitHub（後継: LLM Trading Lab） — [README](https://cdn.jsdelivr.net/gh/luckyone7777/llm-trading-lab@main/README.md)
- YouTubeの本人チャンネルは確認できず（報道とテキスト媒体中心）

**G. nof1「Alpha Arena」（主催者。多数のYouTuberが取り上げた題材）**
- Season 1.5（米国株版）は2025-11-19開始、約2週間で2025-12-05頃終了 — [GNcrypto](https://www.gncrypto.news/news/mystery-model-alpha-arena-season-1-5-winner/)、[GNcrypto（開始）](https://www.gncrypto.news/news/alpha-arena-season-1-5-ai-stock-trading-competition/)
- Bloomberg「AI Bots Auditioning for Wall Street Trading Are Mostly Losing」（2026-05-06） — [Bloomberg](https://www.bloomberg.com/news/articles/2026-05-06/ai-bots-auditioning-for-wall-street-trading-are-mostly-losing?srnd=all)（本文未取得、見出しと検索要旨のみ）

**H. Alejandro Lopez-Lira（フロリダ大学の金融学教授、AI Finance Labs創業者）**
- Claudeを調査に使う公開ポートフォリオ（コピートレードのAutopilot上）がFinance Magnatesで報道（2026-09-07） — [Finance Magnates](https://www.financemagnates.com/forex/retail-investors-put-27-million-into-claude-trading-portfolio-after-19-gain/)
- 論文「Can ChatGPT Forecast Stock Price Movements?」（Lopez-Lira & Tang、v6は2025年10月改訂） — [arXiv](https://arxiv.org/abs/2304.07619)

**I. 「I let ChatGPT trade/pick…」型の単発実験動画（個人チャンネル、多数）**
- 「I Let ChatGPT Pick My Stocks - 60 Days Later, Here's What Happened」（2025-10-29） — [YouTube](https://www.youtube.com/watch?v=1sJiWgjJ0zA)
- 「I Gave ChatGPT Complete Control Of My Stock Trades (RESULTS)」（Robinhoodで2か月） — [YouTube](https://www.youtube.com/watch?v=N6fEvJadFgE)
- 「I Let ChatGPT Invest $1,000 for Me… Here's What Happened (1 Year Later)」 — [YouTube](https://www.youtube.com/watch?v=6P7c-q46Sfc)
- 「I Let ChatGPT Invest for 30 Days...Did it beat the S&P500?」 — [YouTube](https://www.youtube.com/watch?v=kcXZvhyHb-8)
- 「I Let Chat GPT Pick My Portfolio...Did It Beat the Market」（6か月比較） — [YouTube](https://www.youtube.com/watch?v=swmdWTwst0s)
- 誇大な題名の例: 「ChatGPT-5 Built a Trading Bot That 1000x My LIVE Portfolio」 — [YouTube](https://www.youtube.com/watch?v=yhSdW2PCcTE)、「ChatGPT Trading Strategy Made 19527% Profit (FULL TUTORIAL)」（ETHの3分足、$100から100回の取引で$19,527） — [LilysAI要約](https://lilys.ai/en/notes/ai-investment-strategy-20251029/chatgpt-trading-strategy-tutorial)

**J. その他（補足）**
- Kevin Davey（先物の体系的トレーダー）: 「18か月前はAIに乗り気でなかったが、2025年初めの今は明らかに期待している」（Stocks & Commodities V.43:05 Algo Q&A） — [traders.com](https://store.traders.com/stcov433alqa.html)。AIトレードの動画は今回見つからず。
- The Rogue Quant（Leo、Substack）: GeminiとClaudeを議論させて戦略を改良する記事（2025-07-23） — [Substack](https://roguequant.substack.com/p/can-llms-really-build-robust-trading)
- virattt/ai-hedge-fund（Virat Singh、GitHub）: 投資家ペルソナ（Buffett, Munger等）の多エージェント。スター約53.5k（Star History、2026-04-14） — [Star History](https://star-history.com/virattt/ai-hedge-fund)、18体のペルソナ等と紹介 — [ossinsight](https://ossinsight.io/analyze/virattt/ai-hedge-fund)。YouTube上の公式チャンネルは確認できず。
- Larry Connors（TradingMarkets）: AIトレードの動画と有料講座（$1,995、31時間）を販売 — [TradingMarkets](https://store.tradingmarkets.com/pages/course-how-to-build-high-performing-trading-strategies-with-ai)、[TradingMarkets記事](https://tradingmarkets.com/?p=1597466)

### Inferences
- 再生数の中心は「AI自動化」系の発信者で、トレード成績の厳密さより「作り方チュートリアル」が受けている。トレーダー系（Mabe, Davey）の方が規模は小さいが検証の作法は堅い。
- 依頼で挙がった Part Time Larry, Kevin Davey, Build Alpha, QuantProgram, Algovibes, Coding Jesus, Tiago Siebler, The Transparent Trader, Matthew Berman は、2024–2026年の「LLM×米国株」の代表作としては検索に出てこなかった（下のGaps参照）。この分野の話題の中心は2025年後半以降、Claude Code / OpenClaw / Routines を使う「自律エージェント」型に移っている。

### Gaps
- Part Time Larry（@parttimelarry / GitHub: hackingthemarkets）は検索で一度もヒットせず、2024–2026年のAI関連動画・登録者数を確認できなかった。
- Matthew Berman がAIトレード実験の動画を出したかは確認できず（Alpha Arena関連の報道しか出なかった）。
- Build Alpha / Dave Bergstrom、QuantProgram、Algovibes、Coding Jesus、Tiago Siebler、The Transparent Trader のLLM関連の動画は見つからなかった。存在しないとは言えない（検索で出なかっただけ）。
- Humbled Trader, Miles Deutscher, Dave Mabe の登録者数、Moon Devの最新の登録者数は取得できず（YouTube本体とSocial Bladeが取得不可）。

## Q2. 各発信者はAIで具体的に何をしているか

### Takeaway
手法は大きく5類型: ①スケジュール実行の自律エージェント（Nate Herk: Claude Code Routines＋Alpaca＋Perplexity）、②動画・PDF・文章のアイデアを自動でバックテストコード化（Moon Dev のRBIエージェント、Michael Nauss の研究アイデア一括バックテスト）、③証券口座とLLMの接続（Miles Deutscher、Humbled Trader: IBKR＋Claude Code）、④LLMによる銘柄選択の実弾実験（Nathan Smith、Alpha Arena）、⑤LLMをリサーチ補助に限定し人間が戦略とリスクを決める（Lopez-Lira、Dave Mabe）。

### Cited Findings
**Nate Herk（①）**
- 目標は「S&P 500に長期で勝つ」。暗号資産・デイトレードはしないと明言。戦略は以前のOpenClawボット「Bull」から移植 — [SozAI transcript](https://sozai.app/transcript/turned-claude-into-24-7-trader/index.md)
- 平日のRoutines（米中部時間）: 6:00 プレマーケット調査、8:30 寄りで発注し10%のトレーリングストップを置く、12:00 −7%で損切り・勝ちのストップを引き上げ、15:00 引け後にClickUpへ要約、金曜16:00 週次レビュー（試運転ではエージェントが自分の週を「C」と採点） — [SozAI transcript](https://sozai.app/transcript/turned-claude-into-24-7-trader/index.md)、[Skool](https://www.skool.com/ai-automation-society/new-video-i-turned-claude-opus-47-into-a-247-trader)
- 道具: Claude Code Routines（GitHubリポジトリからクラウドで実行）、Opus 4.7、Alpaca（$100Kの紙上口座）、Perplexity API（調査）、ClickUp（通知）。1回のRoutineの文脈は約20万トークンで「context rot」が懸念、Alpacaの実キーをテンプレートに漏らしてローテーションした失敗談も — [SozAI transcript](https://sozai.app/transcript/turned-claude-into-24-7-trader/index.md)
- セットアップガイド（GitHub, Alpaca, Perplexity, ClickUp, Routines） — [Skool assets](https://assets.skool.com/f/b51c57150c70495899bf4bc8aaee8166/e471636a6ed74880aff1ce8c13023eaa9b50cb59dddc4af69938ca263c08c856)
- このブループリントを小口IRA向けに改造した第三者リポジトリもある — [GitHub](https://github.com/noopdude1-coder/claude-investment-trader)
- GPT-6 Astra版はCodexのローカルRoutines＋Alpaca＋共有の進捗ログ — [Skool](https://www.skool.com/ai-automation-society/new-video-i-turned-gpt-6-astra-into-a-247-stock-trader-tutorial)

**Moon Dev（②、主に暗号資産）**
- RBIエージェント: YouTube動画・PDF・テキストのアイデアからAIが戦略を読み取り、backtesting.pyでバックテストを自動コード化。リターン1%以上の戦略だけ保存し、50%リターンを目標に最適化を試みる。結果は backtest_stats.csv（戦略・銘柄・時間軸・戦略リターン・買い持ちリターン） — [検索要旨（DeepWiki/フォーク）](https://deepwiki.com/moondevonyt/moon-dev-ai-agents)、[フォーク](https://github.com/Curtismith187/moon-dev)
- 「swarm mode」でClaude 4.5, GPT-5, Gemini 2.5, Grok-4, DeepSeek等に多数決で売買判断させる — [フォーク](https://github.com/MrFadiAi/ai-agents-for-trading)
- 48以上の専門エージェント、複数の取引所に対応と紹介 — [Smithery](https://smithery.ai/skills/Microck/moon-dev-trading-agents)

**Dave Mabe / Michael Nauss（②⑤）**
- Nauss のエージェントは毎晩の定型作業（RealTestへのデータ取り込み、翌日の注文、TradingView/Substackのウォッチリスト更新）から始め、研究アイデア一覧（動画・ポッドキャスト・論文）を1件ずつバックテストし、指標とAFLファイルへのリンクを並べた「マスタースプレッドシート」を作る。200件超をテスト。OpenClawからClaude Codeへ移行（2026-03-16の回） — [transistor](https://share.transistor.fm/s/5cff6777)
- 評価指標は当初エージェントが総利益を優先したが、Naussは却下して資産曲線の回帰（equity curveの直線性）を使う。出力が多すぎて見切れないので合否の基準を作っている — [transistor](https://share.transistor.fm/s/5cff6777)
- 「エージェントが出した戦略をそのまま売買することは決してない」「外部から送られてきたコードとして扱い、自分で読み、再実行する」 — [transistor](https://share.transistor.fm/s/5cff6777)
- Mabe の主張: Claudeを「トレードのCEO」ではなく「夏のインターン」として扱え、バックテストソフトをClaudeに一から作らせず既存のバックテスト基盤を使え（IBKR寄稿の要旨） — [IBKR Campus](https://www.interactivebrokers.com/campus/ibkr-quant-news/stop-treating-claude-like-your-trading-ceo/)、[IBKR Campus](https://www.interactivebrokers.com/campus/ibkr-quant-news/you-want-to-backtest-a-strategy-claude-wants-to-start-a-software-company/)
- 別の回の題目に「委任の指示は具体的なほど良い」「トレード戦略の『ユニットテスト』の作り方」 — [検索要旨（transistor）](https://share.transistor.fm/s/db700da5)
- MabeはChatGPTで「Strategy Cruncher」（バックテスト結果から予測力のあるルールを数分で見つける道具）を作った（2025-06-10の回） — [Stats Edge（Nauss）](https://letters.statsedgetrading.com/p/how-real-traders-use-ai)

**Miles Deutscher（③）**
- 第1段: IBKRの「AI instructions」でClaude（主にClaude Code）に口座を読み取り専用で接続し、ポジション・損益・リスクを分析。FMPやQuiverQuantのMCPを足す。第2段: TWS APIを有効にしてClaudeが発注（まず紙上口座）。第3段: Telegramボット→常時起動PCのリスナー→Claude Code＋TWS（2026-09-25） — [YouMind](https://youmind.com/landing/x-viral-articles/build-ai-stock-trading-bot)
- 別記事: Claudeで12の有名戦略をBTCで検証し買い持ちに勝ったのは1つだけ、それを株にも適用。手順例はTradingView Pine Script v6のRSI逆張り（日足、$100,000、片道0.1%手数料）（2026-07-10） — [YouMind](https://youmind.com/landing/x-viral-articles/build-trading-bot-claude-ai)

**Humbled Trader（③）**
- Claude CodeとIBKRを接続し、戦略ルールをJSONファイルから読むボットと、30分ごとにS&P 500のギャップ銘柄を探すスキャナーを作る。紙上取引の別サブ口座を推奨 — [humbledtrader.com](https://www.humbledtrader.com/blog/ai-trading-bot-claude-ibkr/)

**Nathan Smith（④）**
- 時価総額3億ドル未満の米国マイクロキャップに限定し、ChatGPTが週1回銘柄を選び、本人が発注 — [Decrypt](https://decrypt.co/332826/high-school-students-chatgpt-trading-bot)
- 「厳格な事前ルール」「自動ストップロス」「前向きのみ（forward-only）の記録」 — [LLM Trading Lab README](https://cdn.jsdelivr.net/gh/luckyone7777/llm-trading-lab@main/README.md)
- DeepSeek vs GPT-4oの比較実験も実施 — [Substack](https://nathanbsmith729.substack.com/p/deepseek-vs-gpt4-o-ai-micro-cap-portfolio)

**Alpha Arena（④）**
- 8モデル×4種の競技（New Baseline, Monk Mode, Situational Awareness, Max Leverage=全ポジション20倍）、各$10,000、対象はTesla, Nvidia, Microsoft, Amazon, Nasdaq-100等 — [GNcrypto](https://www.gncrypto.news/news/mystery-model-alpha-arena-season-1-5-winner/)

**Lopez-Lira（⑤）**
- Claudeは調査と投資アイデアに使い、戦略とリスク上限はLopez-Liraのチームが決めて運用を管理。「Claudeが独自にポートフォリオを運用したのではない」と記事が明記 — [Finance Magnates](https://www.financemagnates.com/forex/retail-investors-put-27-million-into-claude-trading-portfolio-after-19-gain/)
- 論文: ChatGPTでニュース見出しを良い/悪い/中立に採点し、翌日リターンと正の相関 — [arXiv](https://arxiv.org/abs/2304.07619v1)

**その他**
- Rogue Quant: Gemini 2.5 Proに論文から戦略を抽出させ、Claude Opus 4に改善案を出させる「議論型」の改良 — [Substack](https://roguequant.substack.com/p/can-llms-really-build-robust-trading)
- PickMyTrade（ベンダーのブログ）: Claude CodeにPine Script v6の戦略を5本書かせ、Webhookで自動執行 — [PickMyTrade blog](https://blog.pickmytrade.io/can-claude-code-trading-beat-the-market.md)

### Inferences
- 再生数の多い①③は「仕組みを動かす」話が中心で、戦略そのものは裁量的（ニュース調査→LLMが判断）。ユーザーのツールのような事前に決めた売買ルールを検証する話ではない。
- ユーザーの手法（ルールが売買を決め、著者ペルソナは拒否権だけ）に最も近いのは⑤（Lopez-Lira: LLMは調査、人がルールとリスク）と②の堅い版（Mabe/Nauss: エージェントは研究の下働き、人がコードを監査）。

### Gaps
- Moon Devの公式README本体は取得できず（404・429）、RBIの1%基準・50%目標は検索要旨とフォークからの情報。
- Nate Herkの戦略の銘柄選定ルール・ポジションサイズは動画内で明示されていない（例示のみ） — [SozAI transcript](https://sozai.app/transcript/turned-claude-into-24-7-trader/index.md)

## Q3. 公表している成績と、第三者が検証できるか（後日の結果を含む）

### Takeaway
第三者が確かめられる形で長期の実績を出している発信者はほぼいない。最も検証しやすいのはNathan Smith（GitHubの前向き取引ログ、$100の実弾）とLopez-Lira（公開コピートレード口座）とAlpha Arena（主催者の公開記録）だが、Smithは最終的に指数に負け、Alpha Arena米国株版は32口座中6口座しかプラスでなかった（第三者集計）。人気動画の「S&Pに8%勝った」等は30日程度の自己申告で、紙上か実弾かも資料間で食い違う。

### Cited Findings
**Nate Herk**
- Opus 4.6での30日チャレンジ（$10,000）で「S&P 500に約8%勝った」— 自己申告。正確なリターンの数値は示されず、要約ページは「紙上取引」と書く一方、文字起こしは「Alpacaで$10,000を取引」、エージェントの計画は「live money」と書き、資料内で食い違う — [SozAI transcript](https://sozai.app/transcript/turned-claude-into-24-7-trader/index.md)
- 試運転時の口座残高$9,859 — 自己申告 — 同上
- OpenClawボット「Bull」vs Samin の30日対決（各$10,000）: Nateは約$9,980（約−0.2%）、Saminは約$9,624（約−3.76%）。負けた方が視聴者に$100を払う賭け — 自己申告を二次要約サイトが記載（元ページは現在404） — [ccm-design-engineer（404）](https://ccm-design-engineer.netlify.app/summaries/claude-bots-beat-s-p-in-10k-trading-duel-summary)。MindStudioは「両方のOpenClawがS&P 500を上回った」と書き、数値と食い違う — [MindStudio](https://www.mindstudio.ai/blog/ai-trading-bot-openclaw-10000-challenge)
- Opus 4.7版・GPT-6 Astra版の後日の成績は見つからなかった（Skool告知に成績の記載なし） — [Skool](https://www.skool.com/ai-automation-society/new-video-i-turned-gpt-6-astra-into-a-247-stock-trader-tutorial)

**Nathan Smith（ChatGPT Micro-Cap Experiment）**
- 開始4週間で+23.8%、同期間のRussell 2000 +3.9%、XBI +3.5% — 検証可能（GitHubに日次CSVと取引ログを公開）だが期間が極短 — [Decrypt](https://decrypt.co/332826/high-school-students-chatgpt-trading-bot)
- 「10週間・+32%で終了した」とする報道 — [Switzer](https://switzer.com.au/?p=74427)。これに対し本人の最終報告（2026-02-01）は「6か月の実弾実験で、全期間では主要ベンチマークを上回れなかった」 — [HackerNoon final report](https://hackernoon.com/can-chatgpt-outperform-the-market-final-report)（食い違い。本人の最終報告を優先すべき）
- 最終報告の教訓: モデルは成績の悪かった銘柄に何度も再エントリーした。極端な1銘柄（ATYR）を除くとプロフィットファクターと期待値が大きく変わる＝短期マイクロキャップの成績は裾の出来事に敏感 — [HackerNoon](https://hackernoon.com/can-chatgpt-outperform-the-market-final-report)
- 検証方法: 開始資金$100の実弾、Daily_Updates.csv・Trade_Log.csv・チャットログを前向きのみで保存（証券口座の明細ではない）。40ページの評価PDFあり — 「検証済み（GitHubの前向きログ）」に最も近いが、ブローカー明細による第三者監査ではない — [README](https://cdn.jsdelivr.net/gh/luckyone7777/llm-trading-lab@main/README.md)

**Alpha Arena Season 1.5（米国株、2025-11-19〜12-05頃）**
- 優勝は「Mystery Model」（後にGrok 4.20と判明）で平均+12.11%、4競技すべてでプラス。2位GPT-5.1、3位Gemini 3。Qwen・DeepSeekには「−70%」の記載 — 主催者の公開記録（主催者は「全取引とモデル出力は100%検証可能」と主張、ただしブローカー名は未記載） — [GNcrypto](https://www.gncrypto.news/news/mystery-model-alpha-arena-season-1-5-winner/)
- 32口座中プラスは6口座、最高+34.59%、最悪−96.15%。nof1はプロンプト・レバレッジ上限・買い持ちベンチマーク・有意性検定を公表していない — 第三者ブログの集計を検索要旨で見ただけで、どのページの記載かは特定できず未確認。関連報道として「大半のシステムが損失」 — [KuCoin flash](https://www.kucoin.com/news/flash/ai-trading-models-struggle-in-live-market-tests-majority-of-systems-report-losses)、[Forklog（見出し「6モデル中4つが損失」、どのシーズンかは未確認）](https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/)
- Bloomberg（2026-05-06）: AIボットの大半が負けており、取引しすぎ — [Bloomberg](https://www.bloomberg.com/news/articles/2026-05-06/ai-bots-auditioning-for-wall-street-trading-are-mostly-losing?srnd=all)（見出しと検索要旨のみ）

**Lopez-Lira の公開Claudeポートフォリオ（Autopilot）**
- 2026年3月に$50,000で開始、8月4日時点で+19.04%（同期間S&P 500 +12.24%）、9月4日時点で開始来+31.1%（後者はS&P比較なし）。運用資産約$49.4M、うちコピー投資約$27M — 「準検証（公開プラットフォームでポジションと取引を開示）」、独立監査ではない — [Finance Magnates](https://www.financemagnates.com/forex/retail-investors-put-27-million-into-claude-trading-portfolio-after-19-gain/)
- 論文: ChatGPT-4の採点で買い/売りする戦略は取引コスト前で日平均38bp（v5）、初期版では取引コスト前で累積500%超。予測力はコストの低い参加者（マーケットメーカー等）しか利用できず、LLMの普及とともにリターンは低下（v6、2025年10月改訂） — バックテストのみ（学術論文） — [arXiv v5](https://arxiv.org/pdf/2304.07619v5.pdf)、[arXiv v6](https://arxiv.org/html/2304.07619v6)、[ar5iv](https://ar5iv.labs.arxiv.org/html/2304.07619)、[Wharton slides](https://jacobslevycenter.wharton.upenn.edu/wp-content/uploads/2024/09/Lopez-Lira.pdf)

**Moon Dev**
- 公開された戦略成績の数値は見つからず。リポジトリ自身が「実験的研究であり利益の出るトレード手段ではない」、チャンネルは「ブートキャンプは戦略の収益性を保証できない」と記載 — [検索要旨（フォーク/チャンネル）](https://github.com/AlgoOps25/Moondev_AI_Agents)、[YouTube](https://www.youtube.com/@moondevonyt)
- 「too good to share」動画は「天文学的なリターン」を見せ、要約者が「出来すぎ」と懐疑 — バックテストのみ／自己申告 — [opentools](https://opentools.ai/youtube-summary/this-trading-bot-is-too-good-to-share-on-the-internet-but-i-do-anyway)
- 有料の「TRADING GURU COURSE」・非公開のクオンツZoomを宣伝 — [SponsorRadar/検索要旨](https://sponsorradar.com/channels/moondevonyt)

**Miles Deutscher**
- 「+$168,236」はタイトルだけで本文に説明なし（バックテストか実弾か、期間・銘柄も不明）。本文の具体値はRSI例の+$5,251のみ（TradingViewのバックテスト）。「99%のトレーダーを上回る」は根拠なし — バックテストのみ／自己申告 — [YouMind](https://youmind.com/landing/x-viral-articles/build-trading-bot-claude-ai)
- IBKRボット記事には成績の数値なし — [YouMind](https://youmind.com/landing/x-viral-articles/build-ai-stock-trading-bot)

**その他の実験**
- PickMyTrade（ベンダー）: ES先物15分足、$100K紙上、2026-01-06〜04-04。5戦略で+14.7%〜−5.3%、等配分で+6.5%（SPY買い持ち+6.4%）。VWAP戦略は2年バックテストで勝率57%→紙上では41%。負けた戦略に50EMAフィルターを後付けして+3.1%（事後調整） — 紙上取引、自社サービス宣伝あり — [PickMyTrade blog](https://blog.pickmytrade.io/can-claude-code-trading-beat-the-market.md)
- 「Claudeに$1,000を3週間デイトレードさせた」: −3.34%（S&P −3.32%） — 自己申告 — [Level Up Coding](https://levelup.gitconnected.com/i-let-claude-day-trade-1-000-for-3-weeks-heres-what-happened-8277e55245fa)
- 「ChatGPTに30日運用させた」: £250→£229 — 自己申告 — [Medium](https://medium.com/@ooikrish13/i-let-chat-gpt-trade-my-money-for-30-days-heres-what-happened-8470691284af)
- Rogue Quant: Geminiの原案は18年で49回の取引・勝率73%・平均損益比0.43（「売買できない資産曲線」）。Claudeの改良でPF 1.85→2.31。ウォークフォワード・サンプル外・モンテカルロは未実施 — バックテストのみ — [Substack](https://roguequant.substack.com/p/can-llms-really-build-robust-trading)
- Elm Wealth（Haghani他、2026-06-17）: 前日にWSJ一面（見出し伏せ）を見て15日間売買するシミュレーション。$1Mからの平均終値: Claude $2.59M（高推論 $3.34M、著者の資金配分の本を読ませた後 $1.37M）、ChatGPT $1.47M、Grok $0.97M、Gemini $0.49M。方向の見立ては専門家並みだが、全AIが株で7〜12倍の過大な賭けをし、GeminiとGrokはシャープレシオが正でも過剰レバレッジで損をした — シミュレーション（実市場ではない） — [Elm Wealth](https://elmwealth.com/ai-trading/)

**批判・学術**
- 「The Alpha Illusion」（arXiv 2605.16895、2026-05-16）: LLMエージェントの報告アルファは配備の証拠ではない。6つの最低限の検証（P1 時間の整合性、P2 動的ユニバース、P3 反実仮想の頑健性、P4 認識の較正、P5 現実的な執行、P6 多エージェントの分解）を提案。モデルの学習打ち切り日の内外で比べるとFinMemの総リターンが約71.85%、QuantAgentのシャープが約51.48%低下。5フレームワーク×8摩擦の40項目中35項目が未モデル化。TradingAgentsのシャープは摩擦込みで0.43→0.22、どちらも買い持ち以下。多エージェントの議論が勝つのは36構成中20%未満 — [alphaXiv](https://www.alphaxiv.org/abs/2605.16895.md)
- 「YouTubeのLLMトレードボットの教材は、数字をプロンプトに流し込んで魔法を期待するだけ」との開発者の批判 — [DEV Community](https://dev.to/whetlan/i-asked-an-llm-to-generate-20-trading-strategies-14-were-the-same-thing-2f36)
- Quantpedia: ChatGPTはしばしば素朴な誤りをしながら「史上最高の戦略」のように結果を示した — [Quantpedia](https://quantpedia.com/can-we-backtest-asset-allocation-trading-strategy-in-chatgpt/)
- 「40のAI生成戦略のうち買い持ちに勝ったのは2つ」との報告（一次資料未確認） — [MQL5 blog](https://www.mql5.com/en/blogs/post/777922)

### Inferences
- 人気動画の主張は「30日・1口座・比較対象は指数」で、統計的には偶然と区別できない長さ。Nateの「8%勝った」も、Bull対決の数値も、後日の長期成績が出ていない。
- 公開ログがある実験（Smith、Alpha Arena）ほど結果が悪く、ログがない主張ほど結果が良いという偏りが見える（選択バイアスの典型）。
- Elm Wealth と Alpha Arena の Max Leverage は、LLMに資金配分・レバレッジを決めさせると過大な賭けで壊れる、という同じ方向の証拠。

### Gaps
- Nate Herkの30日チャレンジの日次の数値、S&P 500の比較値、紙上か実弾かの確定はできなかった。
- Nathan Smithの最終リターンの数値（6か月）は最終報告の要旨に載っておらず、評価PDF本体は未確認。
- Alpha Arena S1.5の「32口座中6口座」は第三者集計で、nof1の一次資料では未確認。
- Lopez-Liraポートフォリオの最大下落率・リスク指標は記事になし。

## Q4. 信頼できる発信者の手法のうち、ユーザーの2つのツールに移せる具体策

### Takeaway
新しい売買の合図やフィルターより、「検証の作法」の方が移しやすい。具体的には、(1) 上位の当たり取引を外しても成績が残るかの外れ値テスト、(2) 学習打ち切り日による先読み（NotebookLMの再現実験の偏り）の点検、(3) 戦略の「ユニットテスト」と時点の銘柄リスト・決算発表日の整合、(4) 前向きのみの記録で実際の約定とバックテストの差を測る、(5) 研究アイデアを毎晩エージェントに一括バックテストさせ、合否は1つの基準で機械的に判定、の5つ。いずれも既に試して不採用にした項目（ブレッドス、50日線との距離、押し目待ち、QQQの損切り、きつい損切り、ローテーション、銘柄数増、VIX等の環境フィルター、ペルソナによる合図の確認）とは重ならない。

### Cited Findings
- 外れ値の感応度: Smithの最終報告で、1銘柄（ATYR）を除くとプロフィットファクターと期待値が大きく変わった — [HackerNoon](https://hackernoon.com/can-chatgpt-outperform-the-market-final-report)
- 先読み（記憶）: 学習打ち切り日の内外でFinMemのリターンが約72%低下、LLMの売上に関する正答率は2017年の大型株で54.17%、1995年で6.32%（＝新しい期間ほど「知っている」） — [alphaXiv](https://www.alphaxiv.org/abs/2605.16895.md)
- 動的ユニバース（P2）・現実的な執行（P5）が配備の最低条件 — [alphaXiv](https://www.alphaxiv.org/abs/2605.16895.md)
- 多エージェントの議論は36構成中20%未満でしか勝たない — [alphaXiv](https://www.alphaxiv.org/abs/2605.16895.md)
- LLMは情報抽出器として上流に置き、較正・リスク・執行は独立した部品にせよ — [alphaXiv](https://www.alphaxiv.org/abs/2605.16895.md)
- Mabe/Nauss: 研究アイデアの一覧→エージェントが既存のバックテスト基盤で一括検証→マスター表→人が監査。総利益ではなく資産曲線の回帰で評価し、合否の基準を作る。コードは自分で読み再実行 — [transistor](https://share.transistor.fm/s/5cff6777)
- 戦略の「ユニットテスト」 — [検索要旨（transistor）](https://share.transistor.fm/s/db700da5)
- 既存のバックテスト基盤を使い、Claudeに一から作らせない — [IBKR Campus](https://www.interactivebrokers.com/campus/ibkr-quant-news/you-want-to-backtest-a-strategy-claude-wants-to-start-a-software-company/)
- バックテストと実運用の差: VWAP戦略の勝率57%→41%、TradingViewの既定設定は成績を30〜50%過大に見せうる（ベンダーの主張） — [PickMyTrade blog](https://blog.pickmytrade.io/can-claude-code-trading-beat-the-market.md)
- 前向きのみの記録（日次CSV・取引ログを後から書き換えない） — [README](https://cdn.jsdelivr.net/gh/luckyone7777/llm-trading-lab@main/README.md)
- LLMは方向の見立ては得意だが資金配分で過大に賭ける — [Elm Wealth](https://elmwealth.com/ai-trading/)
- ニュースの採点による優位は翌日程度の短期で、コストに弱く、普及とともに低下 — [arXiv v6](https://arxiv.org/html/2304.07619v6)
- Moon Dev のRBIは「1%以上なら保存、50%を目標に最適化」 — 過剰最適化を招く設計 — [DeepWiki（検索要旨）](https://deepwiki.com/moondevonyt/moon-dev-ai-agents)

### Inferences（ユーザーのツールへの当てはめ。いずれも未検証の提案）
1. **当たり取引を外すテスト（恩株ツール向け、優先度高）**: 恩株ツールは「2倍で55.7%売り残りは永久保有」なので、成績が少数の大化け銘柄に依存しやすい。Smithの教訓どおり、上位1・3・5件の取引を除いた年率と最大下落率を出し、QQQ単独（待機資金の運用先）を上回り続けるかを確かめる。売買ルールは変えないので「年率と最大下落率の両方が良くなる」条件の対象外の、頑健性の確認として位置付けられる。
2. **NotebookLMの過去再現の先読み点検（新分析ツール向け、優先度高）**: `tools/replay_moves.py` で過去の日付を著者ペルソナに送る場合、裏のモデルはその後の値動きを学習データで知っている可能性がある（Alpha Illusion P1）。学習打ち切り日より前と後で拒否権の効き方を比べ、打ち切り日前の期間で拒否権の成績が良すぎないかを確かめる。差があれば、過去の再現でのペルソナの効果は割り引いて扱う。
3. **戦略のユニットテストと時点の整合（両ツール）**: Mabeの「ユニットテスト」を、(a) 既知の日付・銘柄で合図が出る/出ないの固定テスト、(b) 売上YoYを決算の発表日以降にしか使っていないか、(c) S&P 500の構成銘柄をその時点の名簿で使っているか（P2 動的ユニバース）、(d) 翌日寄りの約定・2%下の指値が当日の安値に触れたかの判定に当日以降のデータを使っていないか、の形でコード化する。成績を上げる案ではなく、バックテストの数字の信頼度を上げる案。
4. **前向きのみの記録で実際との差を測る（スイングツール向け）**: Smithの日次CSV方式とPickMyTradeの「57%→41%」の例から、毎朝の候補・指値・約定（または不約定）を書き換えない台帳に残し、バックテストが想定した約定率・約定価格と比べる。特に急落の底を2%下の指値で拾う部分と、2倍のレバレッジ型単一銘柄ETFのスリッページ・減価は、バックテストと実際の差が出やすい。既存の `tools/candidate_cohorts.py` の延長で実装できる可能性。
5. **研究アイデアの一括バックテスト＋1つの合否基準（両ツール）**: Mabe/Naussのように、試したいアイデアの一覧をエージェントに毎晩（または週末に）既存のバックテスト（`--stage opt2` 等）で回させ、マスター表に「年率と最大下落率の両方が今のルールより良いか」を合否として機械的に記録する。ユーザーの「両方が良くなったものだけ提案する」決まりと相性が良い。ただしopt2は1本約6GBなので同時実行しない運用が必要。Moon Devの「1%以上なら保存・50%を目標に最適化」は過剰最適化を招くので採らず、今回の期間→過去の似た下げ→全期間の順の確認を合否に組み込む。
6. **LLMに資金配分・レバレッジを決めさせない（既にそうなっている点の裏付け）**: Elm WealthとAlpha ArenaのMax Leverageの結果は、ユーザーの「ルールが買いを決め、著者は止める理由だけ判定」（方式B）を支持する。多エージェントの議論が勝つのは2割未満という結果も、ペルソナを増やして議論させる方向が有望でないことを示す。
7. **移せないもの**: Nate Herkの10%トレーリングストップ／−7%の損切りは「きつい損切り」に当たり既に不採用。Lopez-Liraのニュース採点は翌日程度の短期の優位でコストに弱く、ニュースの環境フィルターも既に不採用。いずれも新しい案として出すべきではない。

### Gaps
- 2倍のレバレッジ型単一銘柄ETFを使うスイング戦略について、検証可能な成績を出している英語圏の発信者は見つからなかった。
- モメンタム（6か月+100%・52週高値・売上成長）型のルールをLLMで改良し、サンプル外まで示した発信者は見つからなかった。
- Dave Mabeの「ユニットテスト」の具体的な中身（何をテストするか）は、エピソードの題目しか確認できなかった（本文・文字起こし未取得）。
- 上の当てはめ（1〜5）はすべて推論で、ユーザーのデータでの検証はまだ。
