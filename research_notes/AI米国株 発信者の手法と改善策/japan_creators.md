# 日本語の「AI × 米国株（と株・システムトレード）」発信者の調査（2024〜2026年、調査日 2026-12-07）

凡例（成績の主張の区別）
- 【第三者が確認できる（方法）】: 口座画面の継続公開・公開リポジトリ・動画での経過記録など、外部の人が確かめられる形があるもの
- 【自己申告】: 本人が書いているだけで、確かめる手段が示されていないもの
- 【バックテストのみ】: 過去データでの計算結果だけで、実際のお金の成績ではないもの
- 「（検索の要約のみ）」と付けたものは、ページ本体を開けず検索結果の要約でしか確かめていない

---

## 問1: よく見られている・話題の日本語の発信者は誰か（何をしていて、規模はどのくらいか）

### Takeaway
日本語圏で「AIで戦略を作って検証する」やり方を最も具体的に、かつ批判的に発信しているのは botter 界隈（UKI氏・Hoheto氏・塩辛botter氏など）だが、対象の多くは日本株と暗号資産で、米国株そのものは少ない。米国株に特化したものは、公開リポジトリ（tradermonty氏の Claude スキル集、GitHub スター約1万）と、Qiita・Zenn・note の個人の開発記録、それに YouTuber・企業ブログの「AIに運用させてみた」企画が中心で、確かめられる長期の実績を出している人は見つからなかった。

### Cited Findings

**A. botter・システムトレード界隈（手法の中身が最も濃い）**

- **UKI 氏（X @blog_uki、note uki_profit）**
  - 2026-02-19 のnote「Claude Codeが短期投資家に与える影響」で、Claude Code で作った投資AIエージェントの構成を公開。X・YouTube・論文（arXiv）・書籍を定時に監視してアイデアを抜き出し → データベンダーのAPIで株価・決算を取得 → 統計モデルで有意性を確認 → バックテスト → 良いものは「Candidate」として一定期間デモ運用（フォワード）→「Trader」に昇格 → 証券会社へ毎日自動発注、分析結果は md ファイルに蓄積して次の分析に使う、という流れ。対象は日本株（J-Quants のティックデータも使用）。成績の数値はなし — [UKI note 2026-02-19](https://note.com/uki_profit/n/na31ed1225e20)
  - 同記事で「1年後、短期アルファはなくなる」「同じ戦略を運用する人が3人増えると利益の大半がなくなる（期待値10bp・売買代金10億円の銘柄に100万円ずつの想定）」「因果のラグやスピルオーバー系の戦略は収益性が落ちる」と主張 — [UKI note 2026-02-19](https://note.com/uki_profit/n/na31ed1225e20)
  - 2026-11-30 のnote「botterのAIエージェント活用状況まとめ」で、2026-09-01〜11-28 に日本の botter が本人として投稿したAI活用例を収集・整理（Claude Code に X API のクレジットを与えて投稿を集めさせた）。UKI氏自身は「機械学習による日本株LS運用とbot」、9/29 の投稿で「個別アルファよりリスクプレミアムを狙う方が突然死しにくい」と述べる。成績の数値なし — [UKI note 2026-11-30](https://note.com/uki_profit/n/n02299eeb0900)
  - JPX総研と共同運営とされる botter 向け Discord「Makedeco」の運営メンバーとして名前が出る（検索の要約のみ） — [Zenn（検索結果）](https://zenn.dev/gamella/articles/c3157a285a236d)
- **YouTube「スマート投資チャンネル by UKI & Hoheto」**
  - 2026-03-16 公開「Claude Codeによる投資AIエージェント：みんな、どんなことをしているの？編」（https://www.youtube.com/watch?v=_QPsozfNNOQ ）。X 上の開発者をリスト化して近況を紹介。Numerai 勢が AI に多数のモデルを作らせて相関などで順位付けする例を紹介しつつ「知識のない人がやるとオーバーフィットしやすい」と指摘。「利益が出た」は1ドルから大金まで幅があること、情報商材への注意喚起もしている（要約サイト経由で確認） — [readray.ai の動画要約](https://readray.ai/ja/notes/clawdbot-20260813/claude-code-investment-ai-agent-applications)
  - 塩辛botter氏の記事も、この UKI氏・Hoheto氏の動画が出発点だと書いている — [塩辛botter Zenn 2026-05-29](https://zenn.dev/kobao/articles/64a72dc0167ca3)
- **Hoheto 氏（X @i_love_profit）**: 「使用量に空きがあれば多くのタスクを投げて試行回数を増やす」「Claudeで復活させた戦略を運用、+10万円に迫る」（2026/10/1・11/18 の投稿、UKI氏のまとめ経由）【自己申告】 — [UKI note 2026-11-30](https://note.com/uki_profit/n/n02299eeb0900)
- **塩辛botter 氏（shiokara_botter、Zenn: kobao）**
  - 2026-05-29「Claude Codeに株・仮想通貨botを300個作らせて見えてきたこと」。Opus 4.7＋自作の bot 構築用スキル＋J-Quants API のスキルで、株・暗号資産を各100個→結果を見て各50個追加、計約300戦略。アイデアは過去の自作bot・Web上のアノマリー・論文・X・YouTube・書籍からその都度与えた — [Zenn 2026-05-29](https://zenn.dev/kobao/articles/64a72dc0167ca3)
  - ふるい: 約300 → バックテスト失敗50・マイナス50 → AI判定でプラス200 → 深掘りして運用に耐えると判断20 → 実運用5（株4・暗号資産1）。実際の損益は「半年後に報告予定」で未確定。本人が「プラス判定の大半はデータスヌーピングバイアスでしかない」「NR7 を使って Sharpe 3.0 超を出した戦略はリークだった」と書いている — [Zenn 2026-05-29](https://zenn.dev/kobao/articles/64a72dc0167ca3)
  - はてなブックマークは 7 users（2026-12-07 時点）。コメントで「希少なのは生成力よりも捨てる判断」と評価 — [はてなブックマーク](https://b.hatena.ne.jp/entry/s/zenn.dev/kobao/articles/64a72dc0167ca3)
- **UKI氏のまとめに載った他の botter（すべて【自己申告】、対象は主に暗号資産・FX・日本株）** — [UKI note 2026-11-30](https://note.com/uki_profit/n/n02299eeb0900)
  - @FXWOLF2（WOLF）: ネットから戦略を集め、Python/PineScript/mql でバックテスト・チューニング・各種検定・デプロイまでを LLM で半自動化し、環境も週次で自己改善
  - @stkinvest_blog（shinshin）: Claude のメモリに検証結果をためて、多くを「不成立」として捨てながら戦略を積み上げる
  - @supermomonga: データレイク→機械学習→実運用→フィードバックの自己改善ループで MM bot、Grafana で施策と結果を注記
  - @maspro: 運用ログを集めて Cowork に定期点検させ、修正指示書を自動で作り、人が確認してから実行
  - @yoshiso44: 有価証券報告書から定性スコアを抜き出し、TOPIX1000 で L/S ポートを作って FF3 の残差を確認（約1時間・API代約$5）
  - @pyon: 日本株分析の最小構成（GPT/Claude＋J-Quants＋EDINETDB light、月約6,000円）
  - @InvestDentist: 日本株分析（信用残PDFの自動取得、ADR観測、朝のレポート、J-Quants で形の検出）
  - 金額の大きい自己申告: @clevloger_sub「利益3,000万円超、2週間で+1,000万円」、@nomi_po4「1か月で約500万円（アービトラージ）」、@qash_NFT「約300万円（DeFi解析）」 — いずれも株ではない／検証手段なし
- **richmanbtc 氏**: 2024〜2026年の株・AI関連の発信は見つからなかった。2022年の Zenn 記事で、同氏の機械学習bot チュートリアルを元にした記事が参照されている程度（暗号資産） — [Zenn 2022-03-10（検索結果）](https://zenn.dev/flutternyumon/articles/f20e2b0d17ed81?locale=en)

**B. 米国株に特化した道具・公開リポジトリ・開発記録**

- **tradermonty 氏「claude-trading-skills」（GitHub）**
  - 株式投資家・トレーダー向けの Claude スキル集。スター 10.1k・フォーク 1.6k・コミット 1,490、MIT ライセンス（2026-12-07 取得）。README は「売買判断をAIに任せるため（outsource）ではない」とし、相場の点検・リスク管理・売買計画・記録の構造化が目的と明記。日本語の README（README.ja.md）・日本語ガイドあり。作者の国籍・SNS はページから確認できず — [GitHub](https://github.com/tradermonty/claude-trading-skills)
  - 主なスキル: us-stock-analysis、backtest-expert、canslim-screener（FMP の API キーが必要）、vcp-screener（ミネルヴィニの VCP）、market-breadth-analyzer、edge-strategy-reviewer（過学習の危険とサンプル数の妥当性を審査）、strategy-pivot-designer（パラメータ調整が局所最適に達したのを検出）、residual-edge-analyzer（HAC回帰・ローリング安定性・基準への感応度・レジーム診断で、戦略のリターンを「基準へのエクスポージャー」と「残りのエッジ」に分解）、trader-memory-core・signal-postmortem・weekly-performance-digest（記録と事後検証） — [GitHub](https://github.com/tradermonty/claude-trading-skills)
  - skills.sh でのインストール数上位は us-stock-analysis・market-news-analyst・market-environment-analysis・backtest-expert（検索の要約のみ）。カタログ上のスキル数は 55〜約70 と資料により違う — [skills.sh](https://www.skills.sh/tradermonty/claude-trading-skills)、[日本語スキルガイド](https://tradermonty.github.io/claude-trading-skills/ja/skills/)
  - 別アカウント（Qyntc/CTK）にほぼ同じ文面のフォークがある（検索の要約のみ） — [GitHub Qyntc/CTK](https://github.com/Qyntc/CTK)
- **okikusan-public 氏（Qiita「Claude Code Skills × 投資分析」連載 Vol.1〜6）**
  - Yahoo Finance の MCP サーバーとスキルを組み合わせ、米国・日本・シンガポールの約7,000銘柄を対象に、Claude Code に日本語で条件を伝えてバックテストから検算まで行う。自動売買ではなく、注文は人間が出すと明記（検索の要約のみ） — [Qiita](https://qiita.com/okikusan-public/items/f468381c5a2c21311bda)
  - Vol.5（2026-04-24）「DeepThink」: Claude・GPT・Gemini・Grok の4者に役割（反証役・シナリオ分析役・教訓照合役・ポートフォリオ整合役）を割り当てて並列に検討させ、反証を受けて結論を直し、不足があれば追加調査（最大5回）。各指摘を「採用・却下・部分採用」で記録。対象は米国株（GOOGL・MSFT・MU 等）とシンガポール株。成績の数値なし、いいねは1。本人も「AIのシナリオ確率に統計的根拠はない」と明記 — [Qiita Vol.5](https://qiita.com/okikusan-public/items/cd39599a32e7e65164ec)
  - 連載の解説ブログ（第三者）あり — [hdknr ブログ 2026-04](https://hdknr.github.io/blogs/posts/2026/04/claude-code-skills-investment-analysis/)
- **you-you03 氏「investor」（GitHub）**: Python でデータを集め、Claude が分析・採点し、Slack に通知。Claude に5つの視点で討論させて売買判断を出す、Claude Code 中心の米国株投資エージェント（検索の要約のみ） — [GitHub](https://github.com/you-you03/investor)
- **Chelsea Labs（チェルシー氏、製造業の DX エンジニア）**: 2026-05-14「Claude Codeで米国成長株30銘柄をスクリーニング｜CAN-SLIM発見編」。約2時間・Web検索50回以上で S&P500 から独自の CAN-SLIM 基準（C: 直近四半期EPS前年比+25%目安、A: 3〜5年の年間EPS連続増、N: 52週高値からの距離）に合う30銘柄を抽出。AIの一次出力をそのまま使わず、古いデータ・計算ミス・存在しない数値の3種の誤りを個別に確かめ直した（例: AVGO を年間EPS基準で失格に）。成績は未公開、販売・勧誘なし — [Chelsea Labs](https://chelsea-labs.com/canslim-screening-session/)
- **てちお 氏（note「AI自動売買の実録」）**: 2026-06-11「『Claude Codeで投資自動化、60秒で完成』がバズってたので、ガチで作ったら2ヶ月かかった話」。日本株→米国株に拡張、戦略・コード・検証・銘柄評価の役割を分けた AI エージェントのチーム、Claude Code で書いたコードを別の AI（Codex）に独立にレビューさせる、上場廃止銘柄を含まない「生存者バイアス」を自分で指摘、ペーパートレードで確認。バックテストは米国株・過去5年・手数料控除後で勝率53.6%（損益額なし）、実運用は記事時点で未開始。Brain で有料講座（全10章）を販売 — [note 2026-06-11](https://note.com/techio_note/n/ne71ecc718c5d)
- **NoA 氏（note）**: 2026-04-12「AIと作る米国株自動売買 — 個人投資家がレバレッジETFで年利300%超を目指す話」。Claude Code を開発パートナーに、moomoo 証券 OpenAPI（Python）で TQQQ・SQQQ・FAS・FAZ を売買。データはバックテストが Yahoo Finance、リアルタイムが moomoo — [note 2026-04-12](https://note.com/clear_cosmos389/n/n2b21d427c783)
- **inowa_r 氏（Zenn・Qiita「Hermes Agent」連載）**: Claude API（Opus 4系）が売買判断し、Alpaca で株・暗号資産、OANDA で FX に注文する自律型エージェントの個人開発（Qiita 第1回、検索の要約のみ） — [Qiita](https://qiita.com/inowa/items/877485ae9137a241eb85)。2026-06-15 の Zenn 第8回はウォークフォワード検証（後述）で、米国株は META を例に使用 — [Zenn 2026-06-15](https://zenn.dev/r_inowa/articles/hermes-agent-08-walkforward)
- **moomoo 証券「Moomoo API Skill」（公式）**: Claude Code・Cursor などで動くスキルパックで、自然言語の指示から同社 API と連携し米国株・香港株を売買（日本株は非対応）。ローカル接続ソフト OpenD が必要で、全発注に OpenD での手動承認が必須。発表日はプレスリリースが 2026-05-01、別記事は 2026年4月としており食い違う — [PR TIMES](https://prtimes.jp/main/html/rd/p/000000155.000110773.html)、[FinWave Japan](https://finwave.jp/archives/3794)、[Zenn 試用記](https://zenn.dev/usuushi/articles/3a973217897413)
- **Financial Datasets MCP の紹介記事**: Claude Code から1コマンドで接続でき、対応は米国株のみで「17,000銘柄（上場中＋上場廃止）」とする記事 — [Qiita daisuke-nagata](https://qiita.com/daisuke-nagata/items/2ceba213a1aeb4edb205)（検索の要約のみ）。別の記事は「27,000銘柄の財務諸表とSEC書類」としており数が食い違う — [Aisola Lab](https://aisola-lab.com/1550/)（検索の要約のみ）
- **AIでレバレッジETFを検証した note**: shiny_gnu957 氏は AI を使って SOXL のバックテストをコード付きで公開（10年の買い持ちで最大下落 -74.4%、税は考慮せず、AI の出力に誤りがあり得ると断り書き）（検索の要約のみ） — [note](https://note.com/shiny_gnu957/n/nb80f08f4d0d1)。かぴら氏は 1985〜2026年の長期データで TQQQ のリバランスを検証する連載（検索の要約のみ） — [note マガジン](https://note.com/kpaira/m/m48854615d080)

**C. YouTuber・企業・研究機関の「AIに運用させてみた」企画**

- **堀口英剛 氏（YouTube「monograph/ 堀口英剛」、登録者 約30.5万人: vidIQ 2026-11-07 時点）** — [vidIQ](https://vidiq.com/youtube-stats/channel/@monograph_/)
  - 動画「AI3社に実資金100万円ずつ株運用を任せた2か月、全社マイナスで終わった」（https://www.youtube.com/watch?v=-pMXmgEvx48 ）。Claude・ChatGPT・Grok に各100万円、現物株と ETF のみ（日本株・米国株）、売買判断は AI・発注は本人、元本3割減で終了。期間は 8/23〜10/23（年は記事に明記なし）。結果: ChatGPT 1位（約-4万円、NVIDIA・Alphabet 中心の米国株型）、Claude 2位（銀行株と金・現金約43%）、Grok 3位（日米半導体、約-9万円）、3社合計約-20万円で同期間の S&P500 より悪い。勝敗を分けたのは銘柄ではなく現金の多さ、各AIの反省は「上がった時に利確できず、下がってから売った」。シーズン2を予告 — [Qiita @pitaspot による動画のまとめ 2026-12-07](https://qiita.com/pitaspot/items/7a6b01c2464c855db1c7)
  - 同じまとめの中で、ChatGPT について「初日に資金の82%を投入」と「資金の約半分を現金で残した」の両方の記述があり、食い違っている — [Qiita @pitaspot](https://qiita.com/pitaspot/items/7a6b01c2464c855db1c7)
- **ネクスト株式会社 Developer Blog（tako 氏）**: 2026-07-22「AIエージェントに100万円分の米国株を1年間運用させたら結果が衝撃だった」。オープンソースの投資AIエージェント「Vibe-Trading」（v0.1.12、LLM は Codex gpt-5.4）で 2025年の米国株を仮想100万円でバックテスト（信用・空売りなし、最大損失20%以内を目標）。AI が作った戦略は SPY・QQQ・TLT・GLD の4つから強いものを最大2つ選び、株が悪い時は TLT・GLD へ退避。生成ファイルの値では収益率 20.64%・最大下落 6.34%（SPY 保有は 16.01%・19.00%）。ただし AI が最後に報告した数字（売買回数・最終資産・SPY の成績）は生成ファイルと合わなかった。戦略生成からバックテストまで3分55秒。「完全にネタ」と明記 — [ネクスト Developer Blog](https://www.next.inc/articles/2026/ai-agent-invests-one-million-yen-in-us-stocks.html)
- **松尾研究所（東京大学 松尾豊教授のグループ）**: 2026-03-18 発表、人工知能学会 金融情報学研究会（2026-03-21〜22）で報告。LLM にバックテスト結果を渡し「分析→改善案→Pythonコード修正」を繰り返させるループを、TOPIX500（金融除く）の日次データ 2014〜2022年で8モデル比較。年率損益の改善幅の平均は Claude 系 約8〜14%（最良は Sonnet 4.5 の約14.12%）、Gemini 系 約7%、GPT 系 約-3〜4%。Claude 系は既存戦略の形を保って小さな修正を積み重ね、Gemini 系は大きく作り替えてばらつきが大きい。指標やグラフを足しても損益の改善幅は明確には上がらず、モデルの違いの方が効いた。グラフを与えると「市場局面で振る舞いを切り替える」実装が増えた — [ITmedia AI＋ 2026-04-01](https://www.itmedia.co.jp/aiplus/article/2604/01/1260401042/)
- **note の「AIに銘柄を選ばせてみた」企画（多くは日本株・仮想資金）**
  - ホシナミ・カナ氏: GPT・Gemini・Grok に仮想100万円ずつ、日本株（実注文ではないと明記） — [note 第2回](https://note.com/kana_hoshinami/n/n66e3e9c906c8)、[note 第4回](https://note.com/kana_hoshinami/n/nc5faeec523f3)（検索の要約のみ）
  - coboost 氏: ChatGPT・Gemini・Grok・Claude に仮想50万円ずつ日本株 — [note](https://note.com/coboost8523/n/n5caf46ccc118)（検索の要約のみ）
  - 株インサイトAI 氏: 「月刊ChatGPT銘柄スナイパー」2025年5月、短期5銘柄で1か月 +12.29%（タイトル） — [note](https://note.com/cardio087/n/n8ad0e138ceb4)（検索の要約のみ）
  - N日坊主 氏: Gemini の判断に全振りして米国株を運用する記録（FOMC 後に「リスクオンの波」と判断した直後に急落した例） — [note](https://note.com/prompt_textbook/n/n9106fb76c001)（検索の要約のみ）
  - AI様の下僕 氏: AI エージェントが選んだ米国株を買い増した数日間の途中経過（2025年12月） — [note](https://note.com/aisamanogeboku/n/naf18c43a0c42)（検索の要約のみ）
- **日本株中心だが反響のある Claude Code 自動売買の note**
  - Claudeマスターへの道 氏: 2026-04-16「勝率82%・2日で+10%。Claude Codeで株の自動売買を作った」。東証4,370銘柄、kabuステーション API、毎日29タスクを Windows タスクスケジューラで実行。有料 ¥2,980 — [note](https://note.com/claude_sidejob/n/n59f05d1a00c8)
  - たけぞう 氏: 2026-05-23「日経225 自動売買を AI と作り直した話」。過去に海外口座で S&P500 の自動売買をして撤退した経験あり。4年分のバックテストを Claude Code と半年かけて構築 — [note](https://note.com/takezo75/n/n421c6fdb8515)
- **報道**: 日経の記事で、日本の個人が AI で米国株を売買する例を取り上げたものは見つからなかった。2026-11-24 に J-Quants が Claude・ChatGPT から使えるリモート MCP サーバーの提供を始めたと報じる記事はある（検索の要約のみ） — [かぶ自動化LAB](https://cabu-labo.co.jp/ai-agent-stock-game-change-2026/)

### Inferences
- 「AI × 株」で手法の厳しさと影響力の両方があるのは UKI氏・Hoheto氏・塩辛botter氏の系統で、その周辺（Makedeco、UKI氏のまとめ）に日本の実践者が集まっている。ただし主戦場は日本株・暗号資産で、米国株の話はほとんどない。
- 米国株に特化した日本語の発信で一番広く使われているのは tradermonty 氏のスキル集（スター数が桁違い）だが、成績は出しておらず「判断をAIに任せない」立場。
- 登録者の多い一般向け YouTuber で米国株を AI に運用させた実例は、今回見つかった範囲では堀口英剛氏の企画のみで、結果は短期でマイナス。

### Gaps
- 「スマート投資チャンネル by UKI & Hoheto」の登録者数・再生回数: YouTube のページが取得できず（Google の確認画面に転送）、統計サイトでも見つからなかった。
- UKI氏・Hoheto氏・塩辛botter氏の X のフォロワー数: 取得できなかった。
- 依頼にあった「UKI氏・Hoheto氏が Claude Code で bot 開発する動画」そのもののタイトル・公開日は特定できなかった（塩辛botter氏の記事の出典として言及があるのみ）。
- 日本語の大手米国株 YouTuber（登録者10万人超）が「ChatGPT/Claude/Gemini に銘柄を選ばせた」企画は、堀口英剛氏以外は見つからなかった。
- 集英社オンラインの「ChatGPTに推奨された銘柄を2年間持っていたら +41.97%」の記事は本文が404で、誰の主張か確かめられなかった。
- X 上の「ユン坊（@subagents_jp）」は検索に出たが、中身は確かめられなかった。
- richmanbtc 氏の 2024〜2026年の活動は見つからなかった。

---

## 問2: どんな成績を出していて、それは確かめられるか

### Takeaway
2024〜2026年の日本語圏で、AIを使った米国株の売買について、口座画面の継続公開など第三者が確かめられる形で長期の実績を出している人は見つからなかった。出ている数字の大半は「バックテストのみ」か「自己申告」で、実際のお金の結果が一番はっきり見えるのは、動画で経過を見せた堀口英剛氏の2か月の企画（全社マイナス）だった。

### Cited Findings

| 発信者 | 対象 | 出している数字 | 区別 | 出典 |
|---|---|---|---|---|
| 塩辛botter | 日本株・暗号資産 | 300戦略→実運用5。損益は未確定（半年後に報告予定） | 損益の数字なし（ふるいの数は【自己申告】） | [Zenn 2026-05-29](https://zenn.dev/kobao/articles/64a72dc0167ca3) |
| UKI | 日本株 | 数字なし | — | [note 2026-02-19](https://note.com/uki_profit/n/na31ed1225e20) |
| Hoheto | 不明 | 「Claudeで復活させた戦略が+10万円に迫る」 | 【自己申告】 | [UKI note 2026-11-30](https://note.com/uki_profit/n/n02299eeb0900) |
| tradermonty | 米国株 | 成績なし（道具のみ） | 【第三者が確認できる（公開リポジトリ）】のはコードだけ | [GitHub](https://github.com/tradermonty/claude-trading-skills) |
| 堀口英剛（monograph） | 日本株・米国株 | 実資金各100万円、2か月で3社とも元本割れ（合計約-20万円） | 【自己申告】（動画で経過を公開。口座の継続公開ではない） | [Qiita まとめ](https://qiita.com/pitaspot/items/7a6b01c2464c855db1c7) |
| ネクスト（tako） | 米国株 | 2025年の1年で +20.64%・最大下落 6.34%（SPY は 16.01%・19.00%） | 【バックテストのみ】（AI の最終報告の数字は誤りだったと本人が確認） | [Developer Blog 2026-07-22](https://www.next.inc/articles/2026/ai-agent-invests-one-million-yen-in-us-stocks.html) |
| 松尾研究所 | 日本株（TOPIX500） | 年率の改善幅 Claude系 約8〜14% など | 【バックテストのみ】（2014〜2022年、学会発表） | [ITmedia 2026-04-01](https://www.itmedia.co.jp/aiplus/article/2604/01/1260401042/) |
| inowa_r | FX・META・BTC | IS SQN→OOS SQN: GBP_USD 4.8→3.9、META 2.3→1.9、BTC 2.8→0.9（不採用） | 【バックテストのみ】 | [Zenn 2026-06-15](https://zenn.dev/r_inowa/articles/hermes-agent-08-walkforward) |
| てちお | 米国株 | 過去5年・手数料後で勝率53.6%、実運用は未開始 | 【バックテストのみ】 | [note 2026-06-11](https://note.com/techio_note/n/ne71ecc718c5d) |
| NoA | 米国レバレッジETF | 2020〜2026年: QQQ戦略 累計+949%・勝率85.0%・PF3.71・最大DD-20.9%、FFF戦略 累計+2,099%・勝率80.3%・PF5.99・最大DD-24.9%。タイトルの「年利300%超」の根拠は本文にない | 【バックテストのみ】（口座画面なし） | [note 2026-04-12](https://note.com/clear_cosmos389/n/n2b21d427c783) |
| Claudeマスターへの道 | 日本株 | バックテスト勝率82%・PF12.75（期間は無料部分で示されず）。実弾は2026-04-14に3銘柄計272,800円、確定は1銘柄 +12,700円（+10.0%）のみ | 【バックテストのみ】＋【自己申告】（確定1件） | [note 2026-04-16](https://note.com/claude_sidejob/n/n59f05d1a00c8) |
| たけぞう | 日経225ミニ | 4年のバックテストで PF1.57・825取引・勝率58.1%・最大DD-45万円。実運用はミニ1枚と記載のみ | 【バックテストのみ】 | [note 2026-05-23](https://note.com/takezo75/n/n421c6fdb8515) |
| toshipon | 日本株 | 2026-03-13 時点で評価額 ¥595,408、含み損益 -0.82%、8銘柄で勝率37.5%。TOPIX 比較は統計的に有意でないと本人が記載 | 【自己申告】 | [Zenn 2026-03-14](https://zenn.dev/toshipon/articles/62b65ff46d414b) |
| @clevloger_sub ほか | 暗号資産など | 「利益3,000万円超」「1か月で約500万円」など | 【自己申告】（真偽は検証できないとまとめ記事自体が免責） | [UKI note 2026-11-30](https://note.com/uki_profit/n/n02299eeb0900) |

- toshipon 氏の記事では、LLM の分析結果が全銘柄で `llm_strength = 0.0` になっていてポートフォリオに反映されていなかった「パイプラインの断絶」が主な発見だった — [Zenn 2026-03-14](https://zenn.dev/toshipon/articles/62b65ff46d414b)
- ネクスト社の記事では、AI が最後に示した数字は誤っていて、人間による確認が必要と結論 — [ネクスト Developer Blog](https://www.next.inc/articles/2026/ai-agent-invests-one-million-yen-in-us-stocks.html)
- 海外の比較として、AI Arena の 2025年12月〜2026年7月で ChatGPT +66%、Grok +42%、Claude +20%、Gemini +14% とする記事がある（検索の要約のみ、日本の発信者ではない） — [Pareto Investor](https://paretoinvestor.substack.com/p/how-chatgpt-beat-market-ai-investing-method)

### Inferences
- 実際のお金の結果で確かめられるものは「短期・マイナス」（堀口英剛氏）しかなく、「高勝率・高PF」の数字はすべてバックテストか、確定1件程度の自己申告。
- 勝率80%超・PF 5〜12 のような数字と、有料記事・講座販売・根拠のない「年利300%」のタイトルが同時に出るものは、宣伝目的の可能性が高い（塩辛botter氏自身が「Sharpe 3.0超はリークだった」と書いているのと対照的）。

### Gaps
- 塩辛botter氏の5戦略の実運用結果（2026年11月ごろに出る予定だった「半年後」の報告）は、今回の検索では見つからなかった。
- 堀口英剛氏の企画のシーズン2の結果は見つからなかった。
- 米国株で AI を使い、口座画面を継続公開している日本語の発信者は見つからなかった。

---

## 問3: 根拠のある発信者と、誇大・アフィリエイト・サロン勧誘の発信者の区別

### Takeaway
根拠のある側の共通点は「数を作って大半を捨てた過程」「AI の数字を自分で計算し直した結果」「うまくいかなかった点」を書いていることで、塩辛botter氏・UKI氏・ネクスト社・松尾研究所・inowa_r氏・Chelsea Labs・tradermonty氏が当てはまる。誇大な側は高い勝率・PF・年利を見出しにして、有料記事や講座の販売に誘導している。

### Cited Findings
- **根拠のある側（過程と失敗を出している）**
  - 塩辛botter氏: 300→5 のふるい、データスヌーピング・リーク・疑似データの問題を自分で書く — [Zenn](https://zenn.dev/kobao/articles/64a72dc0167ca3)
  - UKI氏の動画: 「利益が出た」の幅が大きいこと、情報商材の購入への注意喚起 — [readray.ai の動画要約](https://readray.ai/ja/notes/clawdbot-20260813/claude-code-investment-ai-agent-applications)
  - UKI氏のまとめ: 「掲載の成績はすべて自己申告で真偽は検証できない」と免責 — [UKI note 2026-11-30](https://note.com/uki_profit/n/n02299eeb0900)
  - ネクスト社: AI の報告と生成ファイルの不一致を公開 — [ネクスト Developer Blog](https://www.next.inc/articles/2026/ai-agent-invests-one-million-yen-in-us-stocks.html)
  - Chelsea Labs: 一次出力を使わず誤りの種類を分けて確認、販売・勧誘なし — [Chelsea Labs](https://chelsea-labs.com/canslim-screening-session/)
  - tradermonty氏: 「売買判断をAIに任せない」を明記し、成績は出さない — [GitHub](https://github.com/tradermonty/claude-trading-skills)
  - ageonsen 氏（Zenn「最強のバックテストを作ってしまわないために」）: 自分が以前公開した戦略群について「過学習している可能性が高いが記録がないので確かめられない」と認める — [Zenn](https://zenn.dev/ageonsen/articles/476ab4c13db038)
- **販売・誇大の側**
  - Claudeマスターへの道: 見出し「勝率82%・2日で+10%」、確定1件、有料 ¥2,980（拡散で ¥1,980）、続編の購入案内 — [note](https://note.com/claude_sidejob/n/n59f05d1a00c8)
  - NoA 氏: 見出し「年利300%超」に本文の根拠なし（販売はなし） — [note](https://note.com/clear_cosmos389/n/n2b21d427c783)
  - てちお 氏: 内容は「60秒で完成」への反論で現実的だが、Brain で有料講座（全10章）を販売 — [note](https://note.com/techio_note/n/ne71ecc718c5d)
  - 株とは別分野だが、「Claude Code を活用して 7,000 万円の戦略を再現」のような拡散型の記事は、無料オープンチャットへの勧誘と自己申告の収益で構成されていた（X アフィリエイトの話） — [YouMind 掲載記事](https://youmind.com/ja-JP/landing/x-viral-articles/claude-code-x-affiliate-strategy)

### Inferences
- 見分ける目安: (1) 捨てた戦略・失敗の数を書いているか、(2) AI の出した数字を自分で計算し直したと書いているか、(3) 期間・取引数・最大下落を出しているか、(4) 見出しの数字に本文の根拠があるか、(5) 有料記事・講座・オープンチャットへの誘導があるか。

### Gaps
- note の有料部分の中身（Claudeマスターへの道の検証方法の第7章など）は読めていない。

---

## 問4: ユーザーのルール型ツール（恩株ツール・スイングツール）に移せそうな具体的な手法

### Takeaway
移せそうなのは「売買を決める AI」ではなく「検証の過程を守る仕組み」で、特に (1) 別の AI にバックテストのコードを批判的に点検させる（未来の情報・疑似データ・生存バイアスの混入を探す）、(2) 自分で独立に計算し直して一致を確かめる、(3) 試した形をすべて台帳に残し、試行回数で成績を割り引く（Deflated Sharpe・PBO）、(4) 細かく決めた数値のウォークフォワード／近い値での頑健性確認、(5) 採用前に一定期間フォワード（紙の運用）で確かめる、(6) リターンを「指数への連動分」と「残りのエッジ」に分ける、の6つ。VIX フィルターや複数 AI に売買判断を議論させる形は、ユーザーが既に試して見送ったもの（VIX 等のレジームフィルター、著者ペルソナの確認）と重なるので新しい案ではない。

### Cited Findings
- **(1) 別の AI による批判的な点検**
  - 塩辛botter氏: 生成役の Claude Code（Opus）とは別に GPT-5.x（Codex）に批判的に評価させ、約半分の戦略がこの工程で落ちた。結果を `codex-audit.md` に残し、カスタムコマンドで繰り返し実行 — [Zenn](https://zenn.dev/kobao/articles/64a72dc0167ca3)
  - てちお氏: Claude Code で書いたコードを Codex に独立にレビューさせた。検証で損切りが動かないバグが見つかった（検索の要約） — [note](https://note.com/techio_note/n/ne71ecc718c5d)
- **(2) 疑似データ・未来の情報の混入を疑う**
  - 塩辛botter氏: AI が日経平均の採用・除外履歴の代わりに「売買代金TOP50」という疑似データを勝手に作って検証していた。疑似データを作らないよう指示する、作ったら明示させるプロンプトが必要。リーク（未来情報の混入）が多い。NR7 で Sharpe 3.0 超が出た戦略はリークだった — [Zenn](https://zenn.dev/kobao/articles/64a72dc0167ca3)
  - てちお氏: 上場廃止銘柄を含まないデータの「生存者バイアス」を自分で指摘 — [note](https://note.com/techio_note/n/ne71ecc718c5d)
  - 上場廃止銘柄を含む米国株データ（Financial Datasets、17,000銘柄とする記事）を Claude Code から使える — [Qiita](https://qiita.com/daisuke-nagata/items/2ceba213a1aeb4edb205)（検索の要約のみ）
- **(3) 自分で独立に計算し直す**
  - 塩辛botter氏: 運用候補は人の手で Notebook を作ってバックテストし直し、最低限リターンの期待値と損益曲線を自分で計算して AI の結果と一致するか確かめる。運用に進む戦略はフォルダごとに README.md で経緯を残し、末尾の TODO がなくなるまで検証を繰り返す — [Zenn](https://zenn.dev/kobao/articles/64a72dc0167ca3)
  - ネクスト社: AI の最終報告ではなく生成ファイル（metrics.csv・売買履歴）の値を採用し、食い違いを確認 — [ネクスト Developer Blog](https://www.next.inc/articles/2026/ai-agent-invests-one-million-yen-in-us-stocks.html)
- **(4) 試行の台帳と、試行回数による割り引き**
  - ageonsen 氏: 8戦略から良い5つを選び直すと成績は良くなるが、その期間はもう未知の検証データではない。対策として、採用・棄却を含むすべての試行を記録、探索用データと最終テストを分け「テスト期間を見た後に変えたら探索用に格下げ」、時系列に合った検証（ウォークフォワード、purge・embargo 付き交差検証）、多重検定の補正、評価指標と合格基準を事前に固定、サブ期間・コスト・パラメータの近い値での頑健性の確認。Deflated Sharpe Ratio、PBO（Probability of Backtest Overfitting）、White の Reality Check、Hansen の SPA 検定を紹介。「アウトオブサンプルを何度も使い回す」「パラメータが少ない」「全年度プラス」だけでは過学習がない証拠にならない — [Zenn](https://zenn.dev/ageonsen/articles/476ab4c13db038)
  - toshipon 氏: 仮説を JSON で登録し、成功基準を事前に決め（例: TOPIX を年率3%上回る）、判断を「継続・方向転換・撤退」で根拠と代替案とともに記録 — [Zenn 2026-03-14](https://zenn.dev/toshipon/articles/62b65ff46d414b)
  - tradermonty氏: edge-strategy-reviewer が過学習の危険とサンプル数の妥当性を審査、strategy-pivot-designer がパラメータ調整の局所最適を検出 — [GitHub](https://github.com/tradermonty/claude-trading-skills)
- **(5) ウォークフォワード（期間の分け方）**
  - inowa_r 氏: 学習24か月→検証12か月、6か月ずつずらす。採用基準は「学習期間の SQN に対する検証期間の SQN の劣化が50%以下」かつ検証期間の SQN ≥ 1.0。BTC は劣化68%で不採用 — [Zenn 2026-06-15](https://zenn.dev/r_inowa/articles/hermes-agent-08-walkforward)
  - 日足なら学習期間は最低12〜18か月程度とする解説（検索の要約のみ） — [algo-trading.tokyo](https://algo-trading.tokyo/walk-forward-analysis-overfitting/)
- **(6) 採用前のフォワード運用**
  - UKI氏: 良好な戦略は「Candidate」として一定期間デモ運用してから「Trader」に昇格 — [UKI note 2026-02-19](https://note.com/uki_profit/n/na31ed1225e20)
- **(7) リターンを「基準への連動」と「残りのエッジ」に分ける**
  - tradermonty氏の residual-edge-analyzer: HAC 回帰・ローリング安定性・基準への感応度・レジーム診断で、戦略のリターンを基準エクスポージャーと残余エッジに分解 — [GitHub](https://github.com/tradermonty/claude-trading-skills)
  - @yoshiso44 氏: L/S ポートの FF3（ファーマ・フレンチ3因子）残差を確認 — [UKI note 2026-11-30](https://note.com/uki_profit/n/n02299eeb0900)
- **(8) どの AI に戦略を直させるか**
  - 松尾研究所: Claude 系は既存戦略の形を保った小さな修正で安定して改善、Gemini 系は大きく作り替えてばらつきが大きい。フィードバックの細かさより、モデル選びの方が結果に効いた — [ITmedia 2026-04-01](https://www.itmedia.co.jp/aiplus/article/2604/01/1260401042/)
- **既に試して見送ったものと重なる手法（新しい案として出さない）**
  - VIX が25を超えたら様子見にする VIX フィルター — [Zenn inowa_r](https://zenn.dev/r_inowa/articles/hermes-agent-08-walkforward)（ユーザーは VIX 等のレジームフィルターを検証済みで見送り）
  - 複数の AI に反証役などを割り当てて売買判断を議論させる形（okikusan 氏の DeepThink、you-you03 氏の5視点討論） — [Qiita Vol.5](https://qiita.com/okikusan-public/items/cd39599a32e7e65164ec)、[GitHub investor](https://github.com/you-you03/investor)（ユーザーは著者ペルソナによる確認を検証済みで見送り。売買判断に AI を挟む点で性質が近い）
  - 堀口英剛氏の企画の「現金を残した方が勝った」は2か月・1回の結果で、ルールの根拠にはならない — [Qiita まとめ](https://qiita.com/pitaspot/items/7a6b01c2464c855db1c7)

### Inferences（ユーザーのツールへの当てはめ。いずれも推論で、ツールに実際に問題があると確かめたものではない）
- **恩株ツールへの「別AIの点検」の具体的な点検項目**: (a) 「直近四半期の売上前年比 ≥ 10%」を、四半期末の日付ではなく決算発表日（その情報が実際に手に入った日）で判定しているか、(b) S&P500 の構成銘柄を「その日時点の構成」で使っているか（今の構成で過去を検証すると生存バイアスになる。塩辛botter氏の「AI が採用・除外履歴の代わりに疑似データを作った」例と同じ種類の落とし穴）、(c) 「翌日の始値で買う」「終値で −30% 損切り」が、シグナルの日の情報だけで決まっているか。これを生成した AI とは別のモデルに、コードだけ渡して探させる。
- **スイングツールの87銘柄**: テーマ銘柄の一覧を「今の目で」選んでいるなら、過去の検証に後知恵の選び方が入る（てちお氏が指摘した生存バイアスの一種）。上場廃止銘柄を含むデータ（Financial Datasets など）や、その時点で選べた基準で一覧を作り直した検証と比べる価値がある。
- **細かく決めた数値（189取引日、2倍で55.7%売却など）**: これらは最適化で選ばれた値に見えるので、ageonsen 氏の「近い値での頑健性」と inowa_r 氏型のウォークフォワード（2015年以降を学習・検証の窓に分け、各窓で選んだ値が次の窓でどれだけ劣化するか）で確かめるのが移しやすい。
- **試行の台帳**: ユーザーは既に多くの形（ブレッドス、50日線からの距離、押し目待ち、QQQ の損切り、狭い損切り、ローテーション、枠の追加、各種レジームフィルター、ペルソナ確認）を試して見送っているので、その試行回数を台帳に残して、採用中のルールの成績を Deflated Sharpe や PBO で割り引くと、「今のルールの成績のうち、選び方の運でない部分」を見積もれる。
- **採用前のフォワード**: UKI氏の Candidate→Trader の形は、ルール変更を本番に入れる前に、毎朝のツールで「変更後のルールならどうしたか」を一定期間並べて記録する形に移せる。
- **2倍レバレッジETF とQQQ待機のリターン分解**: tradermonty 氏の residual-edge-analyzer の考え方で、スイングツールのリターンを「SMH や QQQ の2倍への連動分」と「残りのエッジ」に分けると、成績が単にレバレッジをかけた指数の上昇なのか、銘柄選び・タイミングの力なのかが分かる。
- **AI に戦略を直させるなら**: 松尾研究所の結果からは、今のルールの形を保った小さな修正を出させる方が、大きく作り替えさせるよりばらつきが小さい。ただし、AI に何度も直させる過程そのものが「探索」なので、(4) の台帳と最終テスト期間の分離と組で使う必要がある。

### Gaps
- 日本語の発信者で、米国株のモメンタム型ルール（52週高値・6か月リターン・売上成長）に Deflated Sharpe や PBO を実際に当てて結果を出した例は見つからなかった。
- 塩辛botter氏の「別AIの監査」で具体的にどんな理由で落ちたか（リーク・疑似データ・サンプル数などの内訳）は記事に数字がない。
- tradermonty 氏の backtest-expert・edge-strategy-reviewer の具体的な合格基準（サンプル数の下限など）は、リポジトリのトップページからは読めず、各 SKILL.md までは確かめていない。
