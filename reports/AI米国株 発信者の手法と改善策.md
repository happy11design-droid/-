# 話題のAI売買は勝てず、取り込めるのは確かめ方

（調査日 2026-12-07。6つの調査メモ（`research_notes/AI米国株 発信者の手法と改善策/`）と、リポジトリの検証の記録をもとにまとめた。「バックテスト」は過去のデータで試す計算、「仮のお金」はペーパートレード（実際のお金を使わない売買）のこと。AI（ChatGPT・Claude・Geminiのような文章を作るAI）は、研究の世界ではLLM（大規模言語モデル）と呼ばれる。）

YouTubeとXで「AIで米国株」の話題の中心にいるのは、Claude Codeで24時間動く売買の仕組みを作って見せるNate Herk氏（YouTube登録者 約110万）のような**「作り方」を見せる発信者**で、海外にも日本にも、**第三者が確かめられる形で長く市場に勝ち続けた記録を出した人は見つからなかった**。記録が公開されている実験ほど成績は悪く、米国株で行われたAIの売買大会（Alpha Arena）は**32口座のうちプラスが6**、$100で始めたChatGPTの実験は6か月で指数に負け、日本の堀口英剛氏が実際のお金で2か月試した企画は**3つのAIとも元本割れ**、2017年から続くAI運用のETF（AIEQ）はSPYに**年率で約5ポイント負けている**。数少ない良い記録（Lopez-Lira教授の公開口座など）も、AIには調べものだけをさせ、ルールと損失の上限は人が決める形だった。研究の側では、AIは学習した期間の株価を覚えているので過去の日付での判定が良く見えすぎること、20年・多銘柄で調べ直すとAIの売買の優位が消えることが、2025〜2026年に続けて示された。2025年11月以降、米国の証券会社が次々にAIからの注文を受け付け始めたが、各社とも損失の責任は負わず、日本の居住者が使える範囲はまだ狭い。ユーザーの2つのツールに取り込めるのは、新しい売買の合図ではなく**「確かめ方」**で、優先順位は、(1) NotebookLMに過去の日付を判定させる再現は、モデルの学習の締め切り日より後の日付だけで評価する、(2) 16回ほどの売買で判断するための手順（上位の当たりを除く、ランダムに同じ数を選んだ場合と比べる、近い値でも崩れないか、試した数で割り引く）を決める、(3) その手順で、恩株の残りの売り方と、値動きの大きさで金額を変える案を検証する、の順になる。どの案も、年率と最大下落率の両方が良くなるとはまだ確かめられていないので、すべて「次の検証の案」として示す。

## 一番見られている発信者は「作り方」を見せ、長い実績は出していない

発信者のしていることは5つの型に分かれる。①決まった時刻にAIが調べて注文まで出す仕組み（Nate Herk氏）、②動画や論文の売買アイデアをAIにバックテストのコードにさせる仕組み（Moon Dev氏、Michael Nauss氏）、③証券会社の口座とAIをつなぐ仕組み（Miles Deutscher氏、Humbled Trader）、④AIに銘柄を選ばせる実際のお金の実験（Nathan Smith氏、Alpha Arena、堀口英剛氏）、⑤AIには調べものと下働きだけをさせ、ルールと損失の上限は人が決める形（Lopez-Lira教授、Dave Mabe氏、tradermonty氏）。**再生数が大きいのは①と③の作り方の動画**で、戦略の中身はAIがニュースを調べて裁量で決めるものが多く、ユーザーのツールのように「先に決めたルールを長い期間で検証する」話はほとんどない（[outlierkit](https://outlierkit.com/channel/nateherk)、[SozAI 書き起こし](https://sozai.app/transcript/turned-claude-into-24-7-trader/index.md)）。目立つほど確かめにくく、確かめやすいほど目立たない、という逆の関係がはっきり見える。

### 海外（YouTube・ブログ・X）

| 発信者（媒体・規模） | AIで何をしているか | 出している成績 | 確かめられ方 | 販売・誘導 |
|---|---|---|---|---|
| Nate Herk（YouTube 登録者約110万、2026年10月ごろの集計） | Claude Codeの定期実行（Routines）＋Alpaca（証券会社）＋Perplexity（調べもの）。平日5回、調べる→寄りで買う→損切り→報告を自動で回す。10%の逆指値で利益を守り、−7%で損切り（[SozAI](https://sozai.app/transcript/turned-claude-into-24-7-trader/index.md)） | 30日で「S&P500に約8%勝った」。正確な数字はなく、仮のお金か実際のお金かも資料の間で食い違う。別の30日の対決は約−0.2%（[MindStudio](https://www.mindstudio.ai/blog/ai-trading-bot-openclaw-10000-challenge)） | 自己申告 | 自分のSkoolのコミュニティへ（[Skool](https://www.skool.com/ai-automation-society/new-video-i-turned-claude-opus-47-into-a-247-trader)） |
| Moon Dev（YouTube 約11.3万、計測日不明。主に暗号資産） | 動画・PDFのアイデアをAIが読み、バックテストのコードを自動で書く「RBI」。リターン1%以上を残し、50%を目標に最適化（[DeepWiki](https://deepwiki.com/moondevonyt/moon-dev-ai-agents)） | 数字なし。リポジトリ自身が「利益の出る手段ではない」と書く | バックテストのみ | 有料講座（[SponsorRadar](https://sponsorradar.com/channels/moondevonyt)） |
| Miles Deutscher（X長文記事、表示 約37.7万） | Claudeに戦略をルールに書き直させてTradingViewで検証、IBKRに3段階でつなぐ（[YouMind](https://youmind.com/landing/x-viral-articles/build-ai-stock-trading-bot)） | 題名の「+$168,236」に根拠なし。本文の具体的な数字はRSIの例の+$5,251（バックテスト）だけ（[YouMind](https://youmind.com/landing/x-viral-articles/build-trading-bot-claude-ai)） | 根拠なし／バックテストのみ | 無料Skool |
| Humbled Trader（デイトレードの大きなチャンネル。今回はブログで確認） | Claude Code＋IBKR。ルールをファイルから読み、30分ごとにS&P500の窓開け銘柄を探す（[humbledtrader.com](https://www.humbledtrader.com/blog/ai-trading-bot-claude-ibkr/)） | 成績なし | — | — |
| Dave Mabe・Michael Nauss（ポッドキャスト Line Your Own Pockets） | エージェントに研究アイデア200件超を既存のバックテストで一括検証させ、表に並べる。評価は総利益ではなく資産の曲線のまっすぐさ。「エージェントが出した戦略はそのまま売買しない」（[transistor](https://share.transistor.fm/s/5cff6777)） | 成績の主張なし | — | 検証の道具（MabeKit）を販売（[davemabe.com](https://davemabe.com/)） |
| Nathan Smith（Reddit・Substack・GitHub） | $100の実際のお金で、ChatGPTが週1回、米国の小型株を選ぶ（[Decrypt](https://decrypt.co/332826/high-school-students-chatgpt-trading-bot)） | 最初の4週は+23.8%と報道されたが、本人の最終報告（2026-02-01）は「6か月で主要な指数に勝てなかった」（[HackerNoon](https://hackernoon.com/can-chatgpt-outperform-the-market-final-report)） | 日々の記録を後から書き換えない形でGitHubに公開（口座の明細ではない） | なし |
| Alejandro Lopez-Lira（フロリダ大学教授） | Claudeは調べものだけ。戦略と損失の上限は人が決める公開口座 | 2026年3月に$50,000で開始、8/4に+19.04%（同じ期間のS&P500 +12.24%）、9/4に+31.1%。約$27Mのコピー投資が集まった（[Finance Magnates](https://www.financemagnates.com/forex/retail-investors-put-27-million-into-claude-trading-portfolio-after-19-gain/)） | 公開の売買記録（独立の監査ではない） | コピー投資の場 |
| Brandon Wilson（Substack Quant Ascent） | Claudeに戦略を設計させ、2024年以降をあらかじめ取り分けて最後に1回だけ検証 | 取り分けた期間で年率14%（S&P500 20%）、最大下落率11.6%（同18.8%）。指数に負けたことを正直に公開（[Quant Ascent](https://quantascent.substack.com/p/i-had-claude-design-a-stock-strategy)） | バックテスト＋取り分けた期間 | なし |
| Rob Carver（元AHL、ブログ・ポッドキャスト） | 「AIに自分の宿題を採点させるな」。結果を見て案を捨てない、逆向きも検証する（[qoppac](https://qoppac.blogspot.com/2026/11/introducing-true-backtesting.html)） | 成績の主張ではない | — | — |

X本体は直接取得できなかったので、検索に載った投稿と記事の写しで確かめた。話題になった投稿の多くは宣伝型で、@zostaff氏の「34分で完全自動の売買ボットを作った」（2026年4月）には「バックテストの結果が1つも出ていない」と返信がつき（[X](https://x.com/zostaff/status/2042985089122931176)）、@dravenip氏の移動平均の交差を使うボットは「売買戦略の hello world」と言われた（[X](https://x.com/dravenip/status/2110702229921685656)）。「19歳の日本の工学部生がClaude Codeのボットで$68を$750,000に」という投稿は、中身は暗号資産で、名前も取引履歴もなく、同じ文面がコピーされるたびに金額が増え、フォローとコメントへの誘導がついていた（[asadwebs](https://asadwebs.com/blog/claude-code-trading-bot-68-to-750k-viral-reality-check)）。「Claudeの口座は開始以来+23.9%（S&P500 +9.5%）」と報じられたRallies Arenaも、運営者・開始日・ほかのモデルの成績が書かれていない（[TokenPost](https://www.tokenpost.com/news/investing/69360)）。Xで中身があるのはむしろ批判の側で、Maple Research氏は「仮説を出す・実装する・反証する・経済的な理由を考える」を別々の担当に分け、1本の自動の流れを信じるなと勧めている（[The Daily Scout](https://thedailyscout.com/s/EM-xCYnbaC8)）。

### 日本

| 発信者（媒体・規模） | AIで何をしているか | 出している成績 | 確かめられ方 | 販売・誘導 |
|---|---|---|---|---|
| UKI氏（X @blog_uki・note、YouTube「スマート投資チャンネル by UKI & Hoheto」） | Claude Codeでアイデア集め→統計の確認→バックテスト→しばらく仮の運用（Candidate）→本番（Trader）に上げる。日本株が中心（[note](https://note.com/uki_profit/n/na31ed1225e20)） | 数字なし | — | なし。botterのAI活用のまとめで「商材らしきポストもそれなりの割合で混ざっていた」と注意（[note](https://note.com/uki_profit/n/n02299eeb0900)） |
| 塩辛botter氏（Zenn） | Claude Codeに株と暗号資産の戦略を約300作らせ、別のAI（Codex）に厳しく点検させ、運用は5つ（[Zenn](https://zenn.dev/kobao/articles/64a72dc0167ca3)） | 損益は未報告。プラス判定の大半はデータスヌーピング（たくさん試したことによる見かけの良さ）で、Sharpe 3超の戦略は未来の情報が混ざっていた、と自分で書いている | 過程は公開、損益なし | なし |
| tradermonty氏（GitHub「claude-trading-skills」、スター約1.01万） | 米国株向けのClaudeのスキル集。backtest-expert（30件未満は評価できない）、過去に合わせすぎの審査など（[GitHub](https://github.com/tradermonty/claude-trading-skills)） | 成績なし（「売買判断をAIに任せない」と明記） | コードは公開 | なし |
| 堀口英剛氏（YouTube「monograph」、登録者約30.5万） | Claude・ChatGPT・Grokに実際のお金100万円ずつ、日米の株とETFを2か月（[vidIQ](https://vidiq.com/youtube-stats/channel/@monograph_/)） | 3社ともマイナス、合計約−20万円、同じ期間のS&P500より悪い。差を分けたのは銘柄より現金の多さ（[Qiita のまとめ](https://qiita.com/pitaspot/items/7a6b01c2464c855db1c7)） | 動画で経過を公開（口座の継続公開ではない） | なし |
| 松尾研究所（学会発表、2026-03） | AIにバックテストの結果を渡して改善させるのを繰り返す。TOPIX500、2014〜2022年で8モデルを比較 | 年率の改善幅は Claude系 約8〜14%、Gemini系 約7%、GPT系 約−3〜−4%（[ITmedia](https://www.itmedia.co.jp/aiplus/article/2604/01/1260401042/)） | バックテストのみ | なし |
| ネクスト社（技術ブログ） | AIエージェントで2025年の米国株を仮想100万円でバックテスト | +20.64%・最大下落率6.34%（SPY 16.01%・19.00%）。ただしAIが最後に報告した数字は、作ったファイルの数字と合わなかった（[ネクスト](https://www.next.inc/articles/2026/ai-agent-invests-one-million-yen-in-us-stocks.html)） | バックテストのみ | なし（「ネタ」と明記） |
| てちお氏（note） | Claude Codeで作り、Codexに独立に点検させる。米国株 | 過去5年・手数料後の勝率53.6%（損益の額なし）。点検で、寄り付き前に出して絶対に約定しない注文などの誤りが見つかった（[note](https://note.com/techio_note/n/ne71ecc718c5d)） | バックテストのみ | 有料講座 |
| NoA氏（note） | Claude Code＋moomooのAPIでTQQQなどを売買 | 累計+949%など。題名の「年利300%超」に本文の根拠なし（[note](https://note.com/clear_cosmos389/n/n2b21d427c783)） | バックテストのみ | なし |
| Claudeマスターへの道（note） | 日本株の自動売買 | 勝率82%（バックテスト）。実際に利益が確定したのは1銘柄だけ（[note](https://note.com/claude_sidejob/n/n59f05d1a00c8)） | バックテスト＋自己申告 | 有料記事 2,980円 |

日本でも、米国株をAIで売買して口座の画面を続けて公開している人は見つからなかった。中身のある発信（UKI氏・塩辛botter氏・tradermonty氏・ネクスト社）に共通するのは、捨てた案の数や失敗を書き、AIが出した数字を自分で計算し直し、期間・件数・最大下落率を出していることだった。反対に、高い勝率や年利を見出しにし、有料記事・講座・コミュニティへ誘導する発信は、見出しの数字に本文の根拠がないことが多い。

## 記録を公開した実験ほど負けていて、AIは過去の答えを覚えている

第三者が確かめられる記録を並べると、AIに売買を任せた形はほぼ負けている。

| 記録 | 期間 | 結果 | 比べる相手 |
|---|---|---|---|
| Alpha Arena シーズン1（実際のお金、暗号資産の先物） | 2025-10-18〜11-03 | 6モデル中4つが損失。Claude Sonnet 4.5 −30.81%（別の集計では−42.0%）、GPT-5 −62.66%（[iWeaver](https://iweaver.ai/blog/alpha-arena-ai-trading-season-1-results)、[ForkLog](https://forklog.com/en/four-out-of-six-ai-models-suffer-losses-in-trading-tournament/)） | — |
| Alpha Arena シーズン1.5（米国株） | 2025-11-20ごろ〜12-05 | 優勝のGrok 4.20が+12.11%。32口座のうちプラスは6、最悪は−96.15%（第三者の集計）（[GNcrypto](https://www.gncrypto.news/news/mystery-model-alpha-arena-season-1-5-winner/)、[Powerdrill](https://powerdrill.ai/blog/alpha-arena-season)） | 主催者は買い持ちとの比較・有意性の検定を出していない |
| Nathan Smith氏の小型株の実験 | 2025年6月から6か月 | 主要な指数に負けた（[HackerNoon](https://hackernoon.com/can-chatgpt-outperform-the-market-final-report)） | Russell 2000など |
| 堀口英剛氏の企画 | 2か月 | 3社ともマイナス | S&P500より悪い |
| Lopez-Lira教授の公開口座（AIは調べものだけ） | 2026-03〜09 | +19.04%（8/4時点） | S&P500 +12.24% |
| AIEQ（AI運用のETF、実際のお金） | 2017-10-18〜2026-12-04 | 年率8.57%、最大下落率−38.97%（[totalrealreturns](https://totalrealreturns.com/n/AIEQ,SPY)） | SPY 年率13.85%、−33.72% |
| Numerai（多くの人の機械学習のモデルを束ねるファンド。文章のAIではない） | 2024年 | 手数料を引いて+25.45%（[Numerai](https://blog.numer.ai/jpmorgan-secures-500m-capacity/)） | — |

Alpha Arenaは2〜3週間の1回きりの大会で、腕と運を分けられない。それでも「新しい大きなAIに売買を任せれば勝てる」の裏づけにはならず、むしろ大半が大きく負けた記録になっている。Bloombergも2026-05-06に「ウォール街の売買を目指すAIボットは大半が負けている」と報じた（[Bloomberg](https://www.bloomberg.com/news/articles/2026-05-06/ai-bots-auditioning-for-wall-street-trading-are-mostly-losing?srnd=all)）。Smith氏の実験は、最初の勢いのうち約5割が1銘柄（CADL）から来ており、AIはしだいに確率の低いバイオ株の出来事に賭ける宝くじ型に偏った（[Decrypt](https://decrypt.co/332826/high-school-students-chatgpt-trading-bot)）。最終報告では、1銘柄（ATYR）を除くと損益の比率と1回あたりの期待値が大きく変わった（[HackerNoon](https://hackernoon.com/can-chatgpt-outperform-the-market-final-report)）。少ない売買の成績が、ごく少数の大当たりで決まってしまう例である。AIEQは設定から1年後と2020年には「S&P500に並んだ・上回った」と報じられたが、その後は2021年以降ほぼ負け続けた（[Bloomberg 2020](https://www.bloomberg.com/news/articles/2020-10-21/market-beating-robot-fund-manager-shys-away-from-cyclical-bets)）。良い記録が残っているNumeraiとLopez-Lira教授の口座は、どちらも「人が決めた仕組みの中でAIを部品として使う」形で、AIに売買を丸ごと任せた形ではない。

研究の結果も同じ向きを指す。**FINSABER**という研究は、2004〜2024年のS&P500の当時の構成銘柄（上場廃止を含む）で調べ直し、AIの売買エージェントのシャープ比（値動きの大きさあたりのもうけ）が FinMem −0.29〜0.03、FinAgent −0.08〜0.24 で、買い持ち（0.32〜0.70）に有意に負けたと報告した。論文の上でシャープ比2.679だったFinMemは、再現すると0.927に落ちた。AIは上げ相場では慎重すぎ、下げ相場では強気すぎた（[arXiv 2505.07078](https://arxiv.org/html/2505.07078v5)）。学習していない期間で試すStockBenchでは、2025年の下げ相場で全部のAIが買い持ちを下回り、上げ相場では上回って、順位も入れ替わった（[arXiv 2510.02209](https://arxiv.org/html/2510.02209v2)）。LiveTradeBenchでは、AIの一般的な賢さの順位と株の売買の成績の相関は0.054で、ほぼ関係がなかった（[arXiv 2511.03628](https://arxiv.org/html/2511.03628v1)）。お金の配分を任せると壊れやすいこともはっきりしている。前の日の新聞の一面を見せて15日間売買させた模擬実験では、どのAIも株に7〜12倍の過大な賭けをし、上げ下げの見立てが当たっていても賭けすぎで損をしたAIがあった（[Elm Wealth](https://elmwealth.com/ai-trading/)）。

ユーザーのツールに一番かかわるのは、**AIが過去の答えを覚えている問題**である。GPT-4oは、学習の締め切り日より前のS&P500の終値を誤差0.61%・上げ下げの向き80.6%の正しさで「思い出せる」のに、締め切り日より後は誤差16.87%・向き45.7%に落ちた。「この日より後の情報は使うな」と指示しても、社名を伏せても防げず、伏せた決算説明会の文からAppleは100%見抜かれた（[arXiv 2504.14765](https://arxiv.org/html/2504.14765v2)）。社名と日付から「結果を知っている確率」を測る検定でも、知っている銘柄・日ほど予測がよく当たり、締め切り日より後はその関係が消えた（[arXiv 2512.23847](https://arxiv.org/abs/2512.23847)）。AIの売買の仕組みを締め切り日の内と外で比べると、FinMemの総リターンが約72%下がった（[alphaXiv 2605.16895](https://www.alphaxiv.org/abs/2605.16895.md)）。文章のAIに確かに残った強みは「ニュースを速く大量に読むこと」で、それも効くのは翌日ごろの反応と、小型株・悪い知らせに限られ、AIが広まるにつれて利益は縮んでいる（[arXiv 2304.07619 v6](https://arxiv.org/abs/2304.07619v6)）。

### 2025〜2026年、AIが注文を出せる仕組みは整ったが、損の責任は使う人にある

MCP（AIと証券会社などの外部のサービスをつなぐ共通の決まり）で、米国の証券会社が相次いでAIからの注文を受け付け始めた。Alpacaが2025-11-20に公式の接続口を出し（[Alpaca](https://alpaca.markets/blog/introducing-official-mcp-server-enabling-multi-market-trading-with-ai-interfaces/)）、Publicが2026-03-31、WebullとMoomooが2026年4月ごろ、Robinhoodが2026-05-27に続いた。Robinhoodは専用の口座に入れたお金だけをAIが使える形で、「エージェントの判断による損失に責任を負わない」と明記している（[Robinhood](https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/)）。Schwabは調べものと注文の下書きだけ、Fidelity・Vanguardは対応していない（[Finder](https://www.finder.com/stock-trading/best-agentic-trading-platforms)）。IBKRはAIとの接続を開いたが、インドと日本では提供していない（[IBKR](https://www.interactivebrokers.com/en/trading/ai-integrations.php)）。日本では、マネックス証券が2026-08-19に始めた接続口は残高や注文状況を見るだけで、売買はできない（[マネックス証券](https://info.monex.co.jp/news/2026/20260819_04.html)）。バックテストの手数料の仮定に使っているmoomoo証券は、Claude Codeなどから米国株・香港株を注文できるスキルを出したが、すべての注文に接続ソフトでの手動の承認が要る（[PR TIMES](https://prtimes.jp/main/html/rd/p/000000155.000110773.html)）。Nate Herk氏が使うClaude Codeの定期実行は、実行中に承認の確認が出ない作りである（[Claude Code Docs](https://code.claude.com/docs/en/routines)）。

規制はまだ考え方を示した段階にある。米国のFINRAは2025-12-09の報告書で初めてAIエージェントを取り上げ、「人の確認なしの行動」「利用者の意図を超えた行動」をリスクに挙げた（[FINRA](https://www.finra.org/media-center/newsreleases/2025/finra-publishes-2026-regulatory-oversight-report-empower-member-firm)）。2026-06-23には米下院の議員8人が、AIエージェントによる売買の責任のありかをSECに問う書簡を送った（[Orrick](https://infobytes.orrick.com/2026-07-10/democratic-lawmakers-press-sec-on-broker-dealer-and-ai-developer-responsibilities-in-agentic-trading/)）。SECが実際に動いているのは「AIで必ずもうかる」をかたる詐欺の摘発である（[Investor.gov](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/artificial-intelligence-fraud)）。ユーザーのツールは、ルールが買いを決め、著者は止める理由だけを判定し、注文は人が出す形なので、この流れを理由に変えるところはない。AIに注文まで任せる方向は、成績の証拠からも、責任のありかからも、日本で使える範囲からも、取り込む理由が見つからなかった。

## 取り込めるのは売買の合図ではなく確かめ方

今日（2026-12-07）のセッションの検証では、恩株ツールの合図97件の台帳に50日線からの乖離率とS&P500のブレッドスの列を足して54通りのしきい値で資金を回したが、4つの期間すべてで年率も最大下落率も良くなる形は0だった。ブレッドスが低い日の合図の金額を減らす30通りも0で、一番近い「200日線より上が74.0%未満なら半分」は最大下落率が4期間とも小さかったが、2019年〜NVDAを除くの年率が0.7ポイント下がった。台帳をS&P500の外（2,207件）・2000〜2014年（141件）に広げると、「ブレッドスが高い日の合図の方が良い」という向きは崩れた（`恩株ツール/バックテスト結果/ブレッドスで金額を変える形と台帳を広げた確かめ.md`）。ここから見えるのは、新しい案の数より、**1期間あたり16回ほどの売買で「本当に良くなったか」を判定する手順**の方が足りていないことである。調べた発信者と研究者のうち信頼できる人たちが一番力を入れているのも、まさにこの判定の手順だった。

以下の案は、どれもまだ年率と最大下落率の両方が良くなるとは確かめられていない。比べる相手はすべて今のツールのルールで、検証期間は2015年以降を基本にし、2014年以前は参考にとどめる。時間はこれまでの計算の重さからの目安で、測ったものではない。

### 優先順位

| 優先 | 案 | ツール | 種類 | 使うデータ | かかる時間（目安） |
|---|---|---|---|---|---|
| 1 | NotebookLMの過去の日付の判定を、学習の締め切り日より後だけで評価する | 2（1の過去の著者の確認にも） | 点検（ルールは変えない） | 過去の再現の記録、毎朝の記録、NotebookLMへの質問20回ほど | 準備1時間ほど。質問が10回を超えるので送る前に確認が要る |
| 2 | 16回ほどの売買で判断する手順を決める（上位の当たりを除く・ランダムに同じ数・近い値・引き直し） | 1（2にも使える） | 点検 | キャッシュの株価（2026-12-04まで）、今日のシグナル台帳 | 数時間（NotebookLMは使わない） |
| 3 | 試した数を数えて割り引く（試行の台帳・DSR） | 1・2 | 点検 | これまでの結果のファイル、変種の日々の資産 | 台帳づくり半日、計算は短い |
| 4 | 恩株の残り（44.3%）に出口を付ける | 1 | ルール変更の候補 | キャッシュの株価、台帳（97件・157件） | 数時間 |
| 5 | 値動きの大きさで買う金額を変える | 1 | ルール変更の候補 | キャッシュの株価 | 数時間 |
| 6 | 2倍ETFは、元の株が同じ向きに動き続けやすいときだけ使う | 2 | ルール変更の候補 | キャッシュの株価、2倍ETFの対応表、実測の目減り | `opt2` を1本ずつ、数時間〜1日 |
| 7 | 上がり方（少しずつか、数日の急騰か）で合図を分ける | 1 | ルール変更の候補（まず台帳で向きを見る） | 台帳に列を足す | 数時間 |
| 8 | 含み益が大きくなった後に損切りを引き上げる | 1 | ルール変更の候補 | キャッシュの株価 | 数時間 |
| 9 | 指値と2倍ETFの約定を前向きに記録し、バックテストとの差を測る | 2 | 計測（ルールは変えない） | 毎朝の記録、市場の株価 | 追加は短い。結果は数週間〜数か月でたまる |

### 検証のやり方（両方のツール）

#### 優先1: NotebookLMの過去の判定は、学習の締め切り日より後だけで評価する

**出典**: 上に書いたとおり、AIは学習した期間の株価を覚えていて、指示でも社名を伏せても防げない（[arXiv 2504.14765](https://arxiv.org/html/2504.14765v2)、[arXiv 2512.23847](https://arxiv.org/abs/2512.23847)）。社名から来る先入観が判断を乱すことも知られている（[arXiv 2309.17322](https://arxiv.org/abs/2309.17322)）。公開されている金融のAIエージェントの多くは、学習の締め切り日より後の期間では基準に勝てなかった（[Look-Ahead-Bench](https://arxiv.org/pdf/2601.13770)）。

**何を変えるか**: `tools/replay_moves.py` は、その日の引けまでの株価とその日以前のニュースだけを渡し、1回ずつ独立に送る作りで、データの先読みはよく防いでいる。しかし、NotebookLMの裏で動くモデル（Gemini）がその後の値動きを覚えていることは防げない。そこで、再現の結果に「使ったモデルと学習の締め切り日」を書き、締め切り日より前の日付の結果は「参考」として分けて報告する。著者の見送りの効き目を数えるときは、過去の再現より、毎朝の記録（締め切り日より後の日付）を主に使い、上げ相場と下げ相場に分けて数える（AIは上げ相場で慎重すぎ、下げ相場で強気すぎたという長期の結果があるため（[arXiv 2505.07078](https://arxiv.org/html/2505.07078v5)））。

**どう検証するか（使うデータ）**: まず、NotebookLMのGeminiの版と締め切り日を調べて記録する（今回は確かめられなかった）。次に、締め切り日の前と後から10日ずつ選び、判定ではなく「この銘柄はこの日から1か月で上がったか」を尋ねて、当たる割合を比べる（20回。10回を超えるので送る前に回数・日付・著者をユーザーに示して確認を取る。1日の上限が約80回なので毎朝のRoutineの分を残す）。前の方がはっきり当たれば、過去の再現の数字は割り引く。NotebookLMは登録した本に沿って答える作りなので答えを断ることもありうるが、その場合も、判定の中で記憶が効いていないとは言い切れない。

**すでに試したものとの違い**: 恩株ツールでミネルヴィニに合図を確認させた検証（2015年以降の32回）は、著者を入れるかどうかの検証で、2倍になった8回のうち6回も【止める】だった。記憶が効いていれば著者は良く見えるはずなので、それでも良く見えなかったこの結果は「入れる根拠がない」のまま変わらない。反対に、これから過去の再現で著者が良く見えたときは、まず記憶を疑う必要がある。この案は判定の数字を信じてよいかの点検で、ルールは変えない。

#### 優先2: 16回ほどの売買で判断する手順を決める

**出典**: 1銘柄の大当たりで成績が決まる例は上に書いた（[HackerNoon](https://hackernoon.com/can-chatgpt-outperform-the-market-final-report)）。実績のある勢い型のトレーダーでも勝率は25〜30%で、少ない大勝ちで成り立っている（[CTE Research Sheet](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)）。Robot Wealthは、同じ件数・同じ保有日数のランダムな売買を5,000回作って比べ、複数の案から選んだなら「ランダムの中の最良」と比べるべきだとする（[Robot Wealth](https://robotwealth.com/benchmarking-backtest-results-against-random-strategies)）。Build Alphaは、数字を±10%動かした近い値の成績の真ん中か下から25%が赤字なら却下する（[Build Alpha](https://www.buildalpha.com/robustness-testing-guide/)）。tradermonty氏のスキルは30件未満を「評価できない」とし（[Backtest Expert](https://tradermonty.github.io/claude-trading-skills/en/skills/backtest-expert)）、Mabe氏の道具は、既定の設定でルールの両側に全体の33%以上が残ることを求める（[Crunch Settings](https://app.davemabe.com/docs/crunch-settings)）。

**何を変えるか**: ルールは変えず、候補を判定する手順を4つ決める。(a) **上位の当たりを除く**: 今の4期間のうち2つはNVDAを除いた形で、1銘柄の大当たりの確認はすでに入っている。これを「その期間で一番もうかった売買を1件・2件・3件除いた形」に広げ、今のルールと候補の両方で計算して、候補の優位が残るかを見る。当たりを除けば年率そのものは下がるので、見るのは「今のルールとの差」である。(b) **ランダムに同じ数**: 候補が16回のうちk回を見送る・減らすなら、ランダムにk回を選んで同じことをするのを1,000回行い、候補がその上位5%に入るかを見る。今日一番近かった「200日線より上が74.0%未満なら半分」は16回中12回を半分にした形で、比べた相手は「いつも半分」だけだった。ランダムに12回を半分にした場合の分布と比べるのが次の段階になる。(c) **近い値**: しきい値を前後に動かした形の真ん中と下から25%でも今のルールより良いかを見る（今日の200日線のしきい値は60〜80パーセンタイルで同じ傾向がそろっていて、この考え方に合う）。(d) **引き直し**: 同じ月の合図は同じ相場で一緒に動くので、月を単位に売買を10,000回引き直し、年率の差と最大下落率の差が両方プラスになる割合を出す。

**どう検証するか（使うデータ）**: キャッシュの株価（2026-12-04まで）と今日のシグナル台帳で足りる。NotebookLMは使わない。まず今の採用ルールと今日いちばん近かった形に当てて、手順そのものが働くかを確かめる。

**すでに試したものとの違い**: 1日・2日遅れで買う確かめ（`恩株ツール/バックテスト結果/倍増ツールを1日遅れで買う場合.md`）、2020年までのデータだけで形を選び直す確かめ（`恩株ツールの形を2020年までで選び直す.md`）、乱数を変える確かめ、月ごとの引き直しによる台帳の差の範囲は、すでにある。新しいのは、(a)〜(c)を採用の条件として決まった形にすることである。

#### 優先3: 試した数を数えて割り引く

**出典**: 試した数を数えないと、一番良いバックテストは必ず良く見えすぎる。20年分の月次でシャープ比0.75の戦略も、200通り試した中の最良なら、割り引いたシャープ比は0.32（約6割引き）になる（[Harvey & Liu](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF)）。DSR（試した数で割り引いたシャープ比）の例では、同じ戦略が46回の試行までなら合格、それより多いと不合格になった（[Bailey & López de Prado](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)）。Carver氏は悪かった案も含めて全部を残す「書き込み専用」のバックテストを勧め（[qoppac](https://qoppac.blogspot.com/2015/11/the-three-kinds-of-overfitting.html)）、Arnott・Harvey・Markowitzの手順も、成功も失敗も含めて試したものを全部記録したかを問う（[A Backtesting Protocol](https://people.duke.edu/~charvey/Research/Published_Papers/P138_A_backtesting_protocol.pdf)）。

**何を変えるか**: 試した形を1行ずつ（日付・内容・期間・結果）記録するファイルを作り、数を出す。恩株ツールは、記録に残っている探索だけで1,000通りを超え（売り方・買い方 480＋550通り、合図 720通りなど。`買い方・売り方・現金の探索.md`、`早く2倍になる合図の探索.md`）、今日も84通り（54＋30）を試した。今のルールの成績そのものも、この中から選んだ分だけ良く見えている。2020年までのデータで選び直しても上位10に残ったことは、その一部の守りになっている。

**どう検証するか（使うデータ）**: 新分析ツールは変種の日々の資産（`OPT_EQDUMP` のような出力）があるので、変種どうしの平均の相関から実質の試行数を出し（試した数M、平均の相関ρのとき N ≈ ρ + (1−ρ)×M）、採用候補のDSRが0.95以上かを見る。すでに一部で使っているPBO（過去の成績で一番だった変種が、別の期間では真ん中より下になる確率）やローリングの確かめと並べて出す。恩株ツールは売買が16回ほどでシャープ比の推定が不安定なので、DSRより、試した数と同じだけランダムな形を作り、その最良と比べる形（優先2の(b)）を主にする。

**すでに試したものとの違い**: 試した数そのものを数えて割り引く手順は、記録の中に見当たらなかった。

### ツール1（恩株ツール）

#### 優先4: 恩株の残りに出口を付ける

**出典**: 52週高値に近いことによる上げは長い目で見て反転しないが、過去の上昇率（6か月で+100%のような）による上げは長い目で見て反転する（George & Hwang 2004、[論文](https://www.bauer.uh.edu/tgeorge/papers/gh5-paper.pdf)）。実績のある勢い型のトレーダーのKullamägi氏は、3〜5日目に一部を売って損切りを買値に上げ、残りは10日・20日の移動平均の終値割れで手仕舞う（[CTE Research Sheet](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)）。調べた実績者の中に、残りを持ち続ける形の人はいなかった。オニールは、買って3週間以内に+20%以上上げた株は最低8週間持つ（[TraderLion](https://traderlion.com/trading-strategies/the-8-week-hold-rule/)）。

**何を変えるか**: 2倍で55.7%を売る決まりはそのまま残す（55.7%は税20.315%を払って元本を取り戻す量で、調整する数字ではない）。恩株として持ち続ける残りの44.3%にだけ、「52週高値から−25%・−35%・−50%で売る」または「終値が200日線（40週線）を割ったら売る」を足し、今の「持ち続ける」と比べる。売った代金はQQQに戻し、売却益に20.315%の税をかける。短期の売買で使う10日・20日線は、数か月〜年の保有には短すぎるので長い線に置き換える。

**どう検証するか（使うデータ）**: 1銘柄の形では恩株になる売買が0〜4件と少ないので、まず資金の制約のない台帳（今日の97件、売上の条件なしの157件）から2倍に届いた合図を抜き出し、2倍の後の残りを出口ごとに比べる。向きがそろったら、今の採用ルールの資金の回し方で4期間の年率と最大下落率を出し、優先2の手順（近い値・上位の当たりを除く）で判定する。データはキャッシュの株価で足りる。

**すでに試したものとの違い**: 2026-10-12に、合図で買った株を「上昇の流れが続く限り持つ」形（50日線割れ、最高値から−20%・−25%で全部売る）を、4銘柄・2倍ETFの枠組みで、新分析ツールだけの形と比べている。そこでは2015年〜NVDAを除く期間でどれも届かず、−20%と−25%の違いだけで年率が28.6%と35.5%に分かれるほど、幅の決め方に左右された（`合図で買い流れが続く限り持つ_4銘柄_2倍ETF.md`）。今回の案は、今の採用ルール（1銘柄・株・2倍で55.7%売る）を残し、恩株の残りだけに出口を付ける点が違う。「2倍で全部売る」は `次の改善の議題.md` に記録済みの別の案である。前の結果から、幅を変えても崩れないかの確かめは欠かせない。

#### 優先5: 値動きの大きさで買う金額を変える

**出典**: 勢い（モメンタム）の戦略は、直近6か月の日々の値動きの大きさで持つ量を調整すると、急落がほぼなくなり、シャープ比がほぼ2倍になった（Barroso & Santa-Clara 2015、[RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:116:y:2015:i:1:p:111-120)）。その時点で分かる情報だけで103の戦略を調べ直した研究では、値動きで量を変える形はほとんどの戦略で元に勝てなかったが、勢いの戦略は例外として効果が残った（[Cederburg ら](https://www.lehigh.edu/~xuy219/research/COWY.pdf)）。Clenow氏は1日の値幅（ATR）で株数を決め、値動きの大きい銘柄ほど少なく持つ（[QuantConnect](https://www.quantconnect.com/forum/discussion/10493/andreas-clenow-momentum-strategy-using-framework-from-stocks-on-the-move-book/)）。

**何を変えるか**: 合図の銘柄の直近60日の値動きの大きさが基準より大きいときだけ、買う金額を「基準÷その銘柄の値」に減らし、残りはQQQのまま置く。基準（たとえば2015〜2020年の合図の中央値）は、成績を見る前に決めて記録しておく。

**どう検証するか（使うデータ）**: 4期間の年率と最大下落率を今のルールと比べ、さらに今日計算した「いつも0.5倍・0.75倍」と、優先2の「ランダムに同じ回数だけ減らす」とも比べる。キャッシュの株価で足りる。

**すでに試したものとの違い**: 今日の金額を減らす形は市場全体（ブレッドス）で決めたもので、この案は銘柄自身の値動きで決める。新分析ツールでは押し目の買いだけATRで金額を変える形を試し、「下落は減るが年率も下がる」だった。注意が2つある。恩株ツールの `2倍株の特徴.md` では、値動きの大きさが2倍になるかどうかを一番よく分けた（値動きが一番大きい組は3年以内に2倍が34.2%、一番小さい組は11.7%。ただし先に−30%まで下がる割合も51%）。値動きの大きい合図の金額を減らすと、当たりの取り分も減る。また学術の結果は多くの銘柄を持つ戦略のもので、1銘柄ずつの売買に同じ効き目が出るとは限らない。年率が下がる見込みが小さくないので、優先2の手順を先に整えてから行う。

#### 優先7: 上がり方で合図を分ける

**出典**: 少しずつ毎日上がった株の勢いは続き、数日の大きな上げで上がった株の勢いは続かない。6か月持つ勢いの利益は、少しずつ上がった組で5.94%、急に上がった組で−2.07%だった（Frog in the Pan、要約記事経由で原文は未確認）（[Alpha Architect](https://alphaarchitect.com/frog-in-the-pan-identifying-the-highest-quality-momentum-stocks/)）。Clenow氏は、直近90日に1日15%を超える動きがあった銘柄を除く（[TuringTrader](https://turingtrader-com.web.app/portfolios/clenow-stocks-on-the-move)）。

**何を変えるか**: まずルールは変えず、シグナル台帳に「6か月の上げのうち上位3日の上げが占める割合」「直近90日に1日+15%以上の日があるか」の列を足す。

**どう検証するか（使うデータ）**: 2倍に届いた割合と−30%の損切りの割合を、2つの組で比べる。今日の教訓（台帳を広げると向きが崩れた）を先に当て、S&P500の外（2,207件）と2000〜2014年（141件、参考）でも向きがそろうかを見て、そろった場合だけ資金で回す（見送る形と、金額を半分にする形）。

**すでに試したものとの違い**: 合図の探索では「3か月以内に1日+10%以上」を条件に足す向きは試した（今の合図には届かなかった）が、逆に除く向きと、上がり方の連続性の値は記録に見当たらない。

#### 優先8: 含み益が大きくなった後に損切りを引き上げる

**出典**: Kullamägi氏は、一部を売った後に損切りを買値まで引き上げる（[CTE Research Sheet](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)）。**何を変えるか**: 2倍に届く前でも、終値で+50%以上になった後は、損切りを−30%から買値（または50日線割れ）に引き上げる。**どう検証するか**: 4期間の年率と最大下落率、優先2の手順。上げの幅（+50%など）も近い値で確かめる。**すでに試したものとの違い**: 見送った早い損切り（−8〜−15%）は最初から幅を狭くする形で、この案は含み益が出た後だけ引き上げる点が違う。新分析ツールで試した「建値へ」（ペトラリア氏の売り方）は数日〜数週間の売買の形で、成績が下がった。

### ツール2（新分析ツール）

#### 優先6: 2倍ETFは、元の株が同じ向きに動き続けやすいときだけ使う

**出典**: 個別株の2倍ETFの目減りは、日々の値動きが上げ下げを繰り返すとき（前の日と逆に動きやすいとき）にだけ起き、同じ向きに続くときはむしろ得になる（Bessembinder 2025、要約記事経由）（[Alpha Architect](https://alphaarchitect.com/leveraged-single-stock-etfs/)）。実際には、個別株ETF 518本の中央値は2026年7月までの4年で−38%（[Morningstar](https://morningstar.com/funds/these-etfs-had-one-job-they-didnt-do-it-costing-traders-billions)）、NVIDIAが前の高値を26%上回った時点でNVDL（NVIDIAの2倍）は前の高値の約4%下にいた（[ETF.com](https://www.etf.com/sections/news/nvdl-etf-explained-leveraged-nvidia-decay-risk-and-who-should-actually-own-it)）。

**何を変えるか**: 今の2倍ETFの使い方に、「元の株の直近20日の日々の値動きが同じ向きに続きやすい（自己相関がプラス）ときだけ2倍ETF、逆なら元の株」または「持って一定の日数を超えたら元の株に乗り換える」を足す。

**どう検証するか（使うデータ）**: `--stage opt2` で、`OPT_COMBO`・`OPT_REF` に「買う順番: RSの高い順＋遅らせて買う 急落の底 合図の日の終値の2%下の指値（3日間）」を入れ、87銘柄（`--watch87`）では「＋テーマの外の強い銘柄で空き枠を埋める（OPT_OUTSIDE=1、毎朝のツールと同じ）」と `OPT_OUTSIDE=1` も足し、その後ろに「＋形の名前」でつなぐ（表の「今のルール（傾きの小さい順）」は古いルールなので比べる相手にしない）。1本で約6GBのメモリを使うので2本同時に動かさない。データはキャッシュの株価・`2倍ETFの対応表.json`・実測の目減り。2022年より前の2倍ETFは日々の値動きから作った仮の値なので、上げ下げの繰り返しによる目減りは計算に入るが、経費や実際の約定のずれは入らない。今回の期間→過去の似た下げ→全期間の順に結果を出す。

**すでに試したものとの違い**: これまで試したのは、2倍ETFをいつ使うかを市場の局面で決める形（上昇の局面だけ・SOXの上昇の局面だけ・いつでも）で、銘柄ごとの値動きの性質で決める形は記録に見当たらない。

#### 優先9: 指値と2倍ETFの約定を前向きに記録し、バックテストとの差を測る

**出典**: Smith氏は日々の記録と売買の記録を後から書き換えない形で残した（[README](https://cdn.jsdelivr.net/gh/luckyone7777/llm-trading-lab@main/README.md)）。Claudeに作らせた戦略を仮のお金で動かすと、注文の確認から約定までの値動きで$25,000の目標が約$23,600になった（[Quant Ascent](https://quantascent.substack.com/p/i-had-claude-design-a-stock-strategy)）。宣伝を含むベンダーの例では、バックテストで勝率57%の戦略が仮のお金の運用で41%になった（[PickMyTrade](https://blog.pickmytrade.io/can-claude-code-trading-beat-the-market.md)）。UKI氏は良い戦略をしばらく仮の運用にしてから本番に上げる（[note](https://note.com/uki_profit/n/na31ed1225e20)）。

**何を変えるか**: すでにある並行記録（`tools/paper_track.py`、2026-11-23〜）と日ごとの候補（`tools/candidate_cohorts.py`）に、急落の底の「2%下の指値（3日間）」に市場の安値が実際に届いたか、2倍ETFの実際の終値と「元の株の2倍の値動き」の差を足し、バックテストが置いた前提と比べる。市場の株価だけで測り、ルールは変えない。

**すでに試したものとの違い**: 計測の延長で、ルール変更の提案ではない。

### AIの使い方

AIに注文・金額・レバレッジを決めさせない今の形（方式B）は、集めた証拠と合っている。お金の配分を任せたAIは7〜12倍の過大な賭けをし（[Elm Wealth](https://elmwealth.com/ai-trading/)）、AIの売買の仕組みに複数のAIの議論を入れて勝ったのは36の構成のうち2割未満だった（[alphaXiv 2605.16895](https://www.alphaxiv.org/abs/2605.16895.md)）。著者ノートブックを増やして議論させる方向や、MCPでAIに発注させる方向は、取り込む理由が見当たらない。

取り込めるのは、**案を出す役と判定する役を分けること**である。Carver氏は「AIに自分の宿題を採点させるな」と言い（[Top Traders Unplugged](https://www.toptradersunplugged.com/captivate-podcast/si427-dont-let-ai-mark-its-own-investment-homework-ft-rob-carver/)）、塩辛botter氏は別のAIに厳しく点検させて約半分の戦略が落ちた（[Zenn](https://zenn.dev/kobao/articles/64a72dc0167ca3)）。Nauss氏はエージェントの戦略を「外から送られてきたコード」として自分で読み直し、再実行する（[transistor](https://share.transistor.fm/s/5cff6777)）。このリポジトリでも、2026-10-17の点検で97本の結果のうち22本の結論が変わった。採用の候補が出たときは、案を出したセッションとは別のセッションに、元のコードを見せずに最小の計算を書かせ、年率と最大下落率が一致するかを確かめる形を決まりにできる。Mabe氏・Nauss氏のように、試したい案を一覧にして既存のバックテスト（`onkabu_sim`・`opt2`）に一括で通し、1つの合否（4期間とも年率と最大下落率が今のルールより良い、かつ優先2の手順を通る）を表に機械的に書く形も、ユーザーの決まりとよく合う。逆に、Moon Dev氏のRBIのような「目標のリターンに届くまで最適化する」作りは、試す数を増やして最良を選び続ける形そのものなので取らない（[jimmysong.io](https://jimmysong.io/ai/moon-dev-ai-agents)）。

もう1つ気をつける点がある。Claudeは2015年以降に何が効いたか（NVIDIAやAIの相場）を知っているので、Claudeが出す案は、Carver氏のいう「その時点では知り得なかった知識を入れる、無意識の当てはめ」を含みやすい（[qoppac](https://qoppac.blogspot.com/2015/11/the-three-kinds-of-overfitting.html)）。案を出すときは、データを見る前に理由を1行書いて残す。今回の案のうち、52週高値（2004年）と値動きで量を変える（2015年）の研究は、検証期間の初めより前か同じころに出たもので、この点で後知恵が少ない。松尾研究所の比較では、Claude系は今の形を保った小さな修正で改善し、GPT系は平均で悪くなった（[ITmedia](https://www.itmedia.co.jp/aiplus/article/2604/01/1260401042/)）。AIにルールを直させるなら小さな修正の方がぶれが小さいが、直すたびに試した数に入る。

### 発信者が勧めていても、すでに試したもの

| 出典の案 | 出典 | このリポジトリでの記録 |
|---|---|---|
| 10%の逆指値で利益を守り、−7%で損切り | Nate Herk氏（[SozAI](https://sozai.app/transcript/turned-claude-into-24-7-trader/index.md)） | 早い損切り（−8〜−15%）は恩株ツールで成績を下げた |
| VIXが25を超えたら様子見 | inowa_r氏（[Zenn](https://zenn.dev/r_inowa/articles/hermes-agent-08-walkforward)） | VIX・信用スプレッドなどの状況判定は見送り |
| 複数のAIに議論させて売買を決める | okikusan氏（[Qiita](https://qiita.com/okikusan-public/items/cd39599a32e7e65164ec)）、virattt/ai-hedge-fund（[Star History](https://star-history.com/virattt/ai-hedge-fund)） | ミネルヴィニによる合図の確認は、資金で回すと良くならなかった |
| 指数の移動平均で買いを止める | Kullamägi氏（[CTE](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)）・Clenow氏（[TuringTrader](https://turingtrader-com.web.app/portfolios/clenow-stocks-on-the-move)） | S&P500のブレッドスやSOXの局面など、市場全体の判定で試した範囲に近い |
| 待っている資金を200日線で株と国債に切り替える | Gayed & Bilello（[CXO Advisory](https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/)） | QQQの損切り（50日線で買い直す決まり付き）で良くならなかった。この切り替えが3年の期間で買い持ちに勝つのは49%だけ（[the7circles](https://the7circles.uk/?p=36245)） |
| ニュースの見出しをAIで採点する | Lopez-Lira教授（[arXiv](https://arxiv.org/abs/2304.07619v6)） | ニュースの見出しによる状況判定は見送り |
| 銘柄を10〜30に増やす | Clenow氏（[TuringTrader](https://turingtrader-com.web.app/portfolios/clenow-stocks-on-the-move)） | 銘柄数を増やすほど下がった |
| 1〜2日遅らせて買う確かめ | Build Alpha（[Build Alpha](https://www.buildalpha.com/robustness-testing-guide/)） | 実施済み（`倍増ツールを1日遅れで買う場合.md`） |
| 合図の後、下がるのを待って買う | — | −5〜−40%まで待つ形を試して見送り |
| 2倍で全部売る | — | `次の改善の議題.md` に記録済み |

## 分からなかったこと・注意

X本体とYouTube本体は直接取得できず、登録者数や表示回数は第三者の集計サイトに頼った（Moon Dev氏の数字は計測日が分からない）。Alpha Arena シーズン1.5の「32口座中プラス6」は第三者の集計で、主催者の一次資料では確かめていない。シーズン1のClaudeの成績は −30.81% と −42.0% で資料が食い違う。Nate Herk氏の30日の数字と、仮のお金か実際のお金かは確定できず、その後の版の成績も見つからなかった。Smith氏の6か月の最終的なリターンの数字は確かめられず、報道の「10週で+32%で終了」と本人の最終報告も食い違う。塩辛botter氏の実運用の半年後の報告と、堀口英剛氏の企画の続編の結果は見つからなかった。

改善策の出典のうち、Frog in the Pan と Bessembinder の数字は要約記事経由で、論文の表は確かめていない。NotebookLMが使うGeminiの版と学習の締め切り日も今回は確かめておらず、優先1の最初の作業になる。「AIを見送り（拒否権）だけに使う」形そのものを検証した研究や実績、勢い型の個別株や2倍ETFのスイングをAIで長く検証して公開した発信者、6か月で+100%のような極端な勝ち組に限った継続・反転の学術の数字、短期の売り方を数か月〜年の保有に伸ばした検証は、どれも見つからなかった。10〜100件の売買で、引き直しやランダムとの比較が何件から信頼できるかを示した資料もなく、優先2の手順は一般的な統計の考え方を当てはめたものである。tradermonty氏の基準に従えば、2015〜2020年の14件はそもそも「評価できない」範囲に入る。

恩株ツールのデータには、2026-10-16の点検で分かっている穴が残る。売上は提出日がその日以前の決算だけ、構成銘柄はその日の名簿を使っていて、日付の先読みは防げているが、2015年以降の構成銘柄771のうち約150に株価がなく（破綻・買収で消えた銘柄）、売上が取れない構成銘柄も多い（`点検_2026-10-16_恩株ツールのバックテスト.md`）。AIが書いたコードでは、後から直された決算の数字のせいで売買の15.3%の判断が変わっていた例があり（[dev.to](https://dev.to/lizhuojunx86/the-epsactual-that-wasnt-15-of-an-llm-backtests-trades-were-decided-on-data-that-didnt-exist-17k3)）、「ある日までのデータだけで計算した合図が、全部のデータで計算した合図と同じになるか」をランダムな日で確かめるテストを常に回しておく価値はある。時間の目安は測ったものではない。

## これからの見方

この調査で見方が変わった点は2つある。1つ目は、足りないのは案ではなく「試せる回数」だということ。1期間16回ほどの売買で、すでに1,000通りを超える形を試してきたツールでは、新しい案を1つ試すたびに、偶然「両方良くなる」形を引く確率が上がっていく。だから次に使うべき時間は、新しい合図を探すことより、優先2・3の判定の手順を先に決めることにある。そうすれば、今日いちばん近かった「200日線より上が74.0%未満なら半分」のような形も、ランダムに同じ回数を減らした場合と比べて、公平に白黒をつけられる。

2つ目は、AIを使う場所の線引きである。公開された実験と研究は、ユーザーがすでに選んだ形（ルールが買いを決め、AIは調べものと止める理由の判定だけ）を支えている。その中で、AIが静かに成績をふくらませうる場所は1つだけ、過去の日付をAIに判定させる再現である。証券会社がAIからの注文を受け付けるようになり、「AIに任せる」誘いはこれから強くなるが、信頼できる発信者（Mabe氏・Nauss氏・Carver氏・塩辛botter氏・Lopez-Lira教授）はそろって成績を売らず、確かめ方を見せている。発信者からは成績ではなく確かめ方を学び、ツールのルールはこれまでどおり、年率と最大下落率の両方が良くなると確かめられたものだけを変えるのがよい。
