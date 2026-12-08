# 英語の個人トレーダーのブログ・記事にある成長株スイングのルール（手じまい・持ち方・建玉・資金管理）と、2つのツールの改善案

調べた日: 2026-12-08。調べた先: qullamaggie.com、stockbee.blogspot.com、traderlion.com、Substack（What Works in Trading・Stonks Capital・OxPhoros・SetupAlpha・Enlightened Stock Trading・The American Compound・Momentum Shortlist）、Alvarez Quant Trading、Bulkowski（thepatternsite.com）、SSRN、GitHub（Qullamaggie系の検証コード）、IBD（Yahoo転載）、TradingView のスクリプト説明。

読み方の注意:
- 「自己申告」＝本人の運用成績で、第三者が確かめていないもの。「個人のバックテスト」＝ブログ筆者が自分で回した検証で、費用・対象・期間の書き方がまちまち。「主張のみ」＝数字の裏付けがないもの。
- 有料部分（paywall）で読めなかった数字は書いていない。読めなかったことは各節の「Gaps」に書いた。
- 「すでに試したもの」は、依頼文の一覧と、リポジトリの `新分析ツール/バックテストによる改善のまとめ.md`・`新分析ツール/バックテスト結果/決算をまたぐかどうか.md`・`新分析ツール/バックテスト結果/やり直し_売りの合図の組み合わせ.md`・`恩株ツール/バックテスト結果/買い方・売り方・現金の探索.md`、前の調査 `reports/AI米国株 発信者の手法と改善策.md` の「優先順位」「すでに試したもの」の表で確かめた。

---

## 1. Qullamaggie（Kristjan Kullamägi）系のルールは日足でどう検証でき、検証記事の数字は何か

### Takeaway
本人のルール（1・3・6か月の上昇率の上位1〜2%、30〜100%の上げの後の2週〜2か月の保ち合い、損切りは当日の安値でADR以内、3〜5日で1/3〜1/2を売って建値へ、残りは10日線・20日線）は自己申告で、第三者の日足に近い再現では「ブレイクアウト: 年率19%・最大下落率21%（2007年末〜、2,382回）」「EP（決算の窓）: 年率30%・最大下落率29%（1,878回）」が出た。ただし同じ再現で「3日で売る形は悪い」、別の検証では分足の入り方を正しく直すと1回平均が+2.42Rから−0.43Rに落ちた。部分売り・建値への移動は、外部の検証ではむしろ成績を下げる向きだった。

### Cited Findings
**本人のルール（自己申告、2021年の記事）**
- 対象: 1・3・6か月の上昇率で上位1〜2%の銘柄。形: 1〜3か月で30〜100%以上上げた後、安値を切り上げながら値幅が縮む保ち合い（約2週間〜2か月）、上向きの10日線・20日線（ときに50日線）に沿う — [Kullamägi「3 TIMELESS setups that have made me TENS OF MILLIONS!」qullamaggie.com, 2021-01-08（2021-04-28更新）](https://qullamaggie.com/my-3-timeless-setups-that-have-made-me-tens-of-millions/)
- 入り方: 寄り付き後1分・5分・60分の高値の上抜け（日足なら上抜けを始めた日）。損切り: その日の安値で、ADR（1日の平均値幅）またはATRより広くしない（ADR 5%なら損切りは5%以内） — 同上
- 手じまい: 3〜5日後に1/3〜1/2を売り、損切りを建値へ。残りは10日線か20日線でトレーリング（初心者は10日線で、終値が初めて割れたら売る） — 同上
- EP: 予想外の材料（主に決算・見通し）で10%以上の窓、寄り付き前か最初の5〜10分の大きな出来高（良い例は15〜30分で平均の1日分）、売上・EPSの高い伸び、直前3〜6か月で大きく上げていないほど良い。損切りはその日の安値、残りは10日線・20日線（50日線も可） — 同上
- 資金管理: 1銘柄は口座の10〜20%が普通、一晩持つのは最大30%。1回のリスクは口座の0.25〜1%（小さい口座の頃は0.5〜1.5%）。弱い相場では「取引を減らすか、しない」（2021-04-17のコメント） — 同上。成績は本人の申告で、監査されていない。

**第三者の再現（個人のバックテスト）**
- ブレイクアウト: 1・3・6・12か月の上昇率で毎日上位100、その期間で+30%以上、保ち合いの締まりは「株価と移動平均の距離」と「10日線と20日線の距離」で測る、SPYが140日EMAより上のときだけ買う。損切りは1ATRより広くした（1ATRは成績が悪かった）。手じまいは移動平均のトレーリングで、「3日後に売る形はバックテストで良くなかった」。結果: 年率19%、最大下落率21%、2007年末から2,382回 — [Niv Goren「Modeling Kullamägi part 2: Momentum Breakouts」Stonks Capital, 2025-02-17](https://stonkscapital.substack.com/p/modeling-kullamagi-part-2-momentum)（どの移動平均か・費用・勝率は書かれていない）
- EP: 決算の日に全部買うと約5万件で「0 edge」。窓の大きさ・直前30日の上昇率が小さいこと・EPSの前期比・EPSサプライズで絞り、20日線のトレーリングで売ると年率30%・最大下落率29%・1,878回（2007年末〜）。4つの条件はどれも成績を上げる向き。ブレイクアウトとパラボリックの空売りと合わせると年率64%・最大下落率30%・5,748回 — [Niv Goren「Modeling Kullamägi part 3: Episodic Pivot」Stonks Capital, 2025-02-23](https://stonkscapital.substack.com/p/modeling-kullamagi-part-3-episodic?r=5igdr)（対象・終わりの日・各条件のしきい値・費用は書かれていない）
- Kullamägiの記録370回（2019〜2020年、分足で再現）と、20日高値に触れた流動性のある米国株（2022-11〜2026-07）の検証。手じまいは「終値が初めて10日線を割る、または20取引日」、費用は往復0.50%。最初の計算（損切りを買った日の安値に置き、すでに上抜けていた銘柄も数えた）は1回平均+2.4186R（費用は半分）だったが、損切りを入った時点に置き、すべての上抜けを数え直すと−0.4308R。筆者は「日足のブレイクアウトの検証で勝率が40%を超えたら、まず先読みを疑う」と書いている — [Ney Torres H「Muninn Found 7 Things Qullamaggie's Biggest Breakout Winners Had in Common. I Ran Them on 6,350 Breakouts」What Works in Trading, 2026-10-17（2026-11訂正）](https://whatworksintrading.substack.com/p/muninn-found-7-things-qullamaggies)
- 同じ記事の、Kullamägiの5R以上の勝ちと損切りになった売買で「その特徴があった割合」（カッコは元の @Muninn の数字）: 直前1か月が静か 70.73%（75%）対 57.59%（62%）、その朝に大きな窓がない 78.05%（85%）対 68.35%（74%）、相場が直前に走っていない 70.73%（74%）対 56.33%（57%）、1週間以上のベース 90.24% 対 89.87%（差がなく「定義であって優位性ではない」） — 同上（各特徴のR・勝率は有料部分で読めず）
- EPの検証設計: 決算の翌朝に前日終値より7.5%以上高く寄り付き、最初の5分の高値の上抜けで買う（その時点で普段の半分以上の出来高）、損切りはその日の安値、3日目に1/3を売り、残りは10日線か20日線の終値割れで売る。2015-01〜2026-06で108回（年約9回）、2015〜2021年で作り2022年〜で確かめる — [Ney Torres H「Before I risk a dollar on one episodic pivot rule, I checked every year since 2015」What Works in Trading, 2026-10-31](https://whatworksintrading.substack.com/p/before-i-risk-a-dollar-on-one-episodic)（年ごとの結果・結論は有料部分で読めず）
- 窓の統計（2019-01〜2024-02の全部の窓）: 窓の中央値7.14%、その日が陰線になる確率65.86%。平均の窓12.8%、92%の窓は20%未満、引けで陰線になる確率65% — [Ney Torres H「Deep dive on Gap trading - How did gaps behaved since 2019?」What Works in Trading, 2024-02-20](https://whatworksintrading.substack.com/p/deep-dive-on-gap-trading-how-did)
- 公開スキャナーの手じまいの検証（2023-06〜2026-03、約13,500件）: 3×ATRより狭い損切りはどれも中央値をマイナスにした。トレーリングは3×ATRでも害。「3×ATRの損切り＋最長10日」は勝率51.4%対持ち続け52.6%、中央値+0.20%対+0.34%。2026-07-29の版で「+3×ATRで半分売り、残りは最高値の終値から3×ATRでトレーリング」に変え、外れ値を丸めた1回平均が上がったとする — [VladPetrariu/Qullamaggie-breakout-scanner（GitHub）](https://github.com/VladPetrariu/Qullamaggie-breakout-scanner)
- 別の検証コードの決まり: 損切りが1×ADR20を超える形は除く、4日目に50%売り、残りは損切りを建値へ、残りは終値が初めて10日線を割ったら売る（日中の逆指値には使わない）、2021-01-01で作る期間と確かめる期間に分ける。日足だけでは上抜けと安値のどちらが先かが分からない、と注意している（結果の数字は公開されていない） — [martkling6/qullamaggie-bo-backtester（GitHub）](https://github.com/martkling6/qullamaggie-bo-backtester)

### Inferences
- 日足での近い形: 分足の「寄り付き後の高値の上抜け」は、(a) 合図の翌日の寄り付き、または (b) 前日の高値に逆指値（窓を開けたら寄り付きで約定）で近似できる。損切りの「その日の安値」は、入った日の安値と約定の順番が日足では分からないので、入った日の安値ではなく「前日の安値」か「ADR×1」で置くのが先読みを避ける形。What Works in Trading の+2.42R→−0.43Rの例は、ツール2がすでに使っている「直した数え方」と同じ種類の注意である。
- 3〜5日で部分売り＋建値は、Stonks Capitalの「3日で売る形は悪い」、後の節の American Compound・Enlightened Stock Trading の結果と合わせると、外部の証拠は「やらない方が年率が高い」向きにそろっている。ツール2でも「リスクリワード（1.5〜5倍で利益確定、建値へ）」「10日線割れ」「20日線割れ」の売りはすでに成績を下げている（`新分析ツール/バックテストによる改善のまとめ.md`、`新分析ツール/バックテスト結果/やり直し_売りの合図の組み合わせ.md`）。
- Qullamaggie系で日足で検証でき、まだ試していないのは、(1) EPを「窓10%以上・直前30日の上げが小さい・売上の伸び」に絞った形（ツール2で試した決算後のドリフトは窓+5%・出来高2倍だけ）、(2) 複数の期間の上昇率の順位と保ち合いの締まりで候補を選ぶ形、(3) 「その朝に大きな窓がない」を買いの条件にする形、の3つ。

### Gaps
- EPの2015年〜の年ごとの結果（What Works in Trading）、Muninnの7つの特徴ごとのR・勝率、6,350件の検証の最終結果は有料部分で読めなかった。
- Stonks Capitalは対象（全米国株かS&P500か）・費用・勝率・手じまいの移動平均の種類・しきい値を書いていないので、年率19%・30%は再現できない数字として扱う。
- 「ADRが何%以上の銘柄だけ」という数値のしきい値は、本人の記事にも第三者の検証にも見つからなかった。

---

## 2. 利益確定の分け方・建玉の増やし方・口座全体の資金管理の具体的なルールと検証の数字

### Takeaway
外部の検証では、早めの部分売り・建値への損切りの移動・短い線のトレーリング・時間で売る形・ピラミッディング・資産曲線のフィルターは、どれも年率を下げるか、下落を少し減らすだけだった。数字の裏付けがあるのは「部分売りは25〜150%のどの組み合わせでも年率を下げた（基準21.6%・最大下落41.7%）」「半分を+1Rで売って建値にすると、持ち続けるより利益が3割少ない」「N週で含み損なら売る形は年率も最大下落率も良くしない」。一方、まだ検証の少ない方向として「強さで売る（クライマックス・移動平均からの乖離）」「市場の局面でトレーリングの幅を変える」「早く上がった銘柄は8週持つ」がある。

### Cited Findings
**部分売り（利益確定の分け方）**
- 豪州株、200日の最高値（終値）で買い、最高値から25%のトレーリングで売る形（1,432回）。利益確定の目標を+25%〜+150%（25%刻み）、売る割合を0〜100%（25%刻み）で全部比べた。基準は年率21.6%・最大下落率41.7%・MAR 0.52。部分売りは「Every single one」の組み合わせで年率を下げ、最大下落率は下がったが、MARは1つの外れ値（+75%で100%売る）を除いて同じか悪化 — [Adrian Reid「Is Taking Partial Profits in Trend Following a Rational Idea?」Enlightened Stock Trading, 2026-03-02](https://enlightenedstocktrading.substack.com/p/is-taking-partial-profits-in-trend)（個人のバックテスト、期間の記載なし）
- VCPの上抜け588回（2026-01-02〜11-30、全米国株約4,980銘柄、1回のリスク500ドル）。上抜けから5%以内の470回で比べると、「+1Rで半分売り、建値へ」は勝ちの割合54%・合計+23,019ドル、「最初の損切りのまま」は45%・+30,149ドル、「半分売りなし、最初の損切り、50日線の終値割れで売る」は31%・+33,392ドル。3R以上の売買は持ち続ける形で41回、建値の形で10回。トレンドテンプレートを満たした上抜けは1回+56ドル、満たさないものは+26ドル — [Anish「334.8% in One Year. The Filter Came First.」The American Compound, 2026-12-03](https://americancompound.substack.com/p/he-made-3348-in-one-year-this-8-rule)（費用なし・枠の上限なし・上場廃止を除く・11か月だけ）
- Kullamägi: 3〜5日で1/3〜1/2売り、建値へ — [qullamaggie.com, 2021-01-08](https://qullamaggie.com/my-3-timeless-setups-that-have-made-me-tens-of-millions/)（主張、本人の成績は自己申告）。Minerviniは2〜3Rで一部を売り建値へ、とする解説が多いが、本人は「リスクの数倍か過去の平均の利益に達するまで建値にしない」とも述べており、決まった数字はない — [検索結果の要約（financialtechwiz ほか）](https://www.financialtechwiz.com/post/mark-minervini-trading-strategy/)（二次情報）

**トレーリング・時間で売る**
- Russell 1000、26年、200日線を上に抜けた翌日の寄り付きで買う105,708回に56の手じまいを当てた比較。利益の一部を返したら売る形が最悪（狭い設定で1回−0.14%、t=−3.6）、終値の5日チャネルは1回−0.17%（t=−2.5）で全体で最悪のセル、安値のドンチャンは中くらいの設定で+0.24%、値段を見ない時間の手じまい（対照）は中くらいの設定で+0.52%。結論は「Shorter lookback, more exits, less money」 — [SetupAlpha「trailing stop vs fixed stop tested」2026-08-09](https://setup4alpha.substack.com/p/trailing-stop-vs-fixed-stop-tested)（上位4つは有料で読めず。1株ずつの1回平均で、資金での年率ではない）
- Russell 3000、2004-01〜2014-06。週末に20週の終値の高値を更新し、20週の上昇率が30%超、21日平均の売買代金1,500万ドル超、SPYが100日線より上で買い（最大20銘柄、上昇率の大きい順）、8%の損切りとATR(100)×3のトレーリング。これに「2・4・6・8週後に買値より下なら売る」を足すと、年率（CAR）と最大下落率はほとんど変わらず、勝率と1回平均が大きく下がって回数が増えた。筆者の結論は「年率も最大下落率も良くしない」。コメントで Nick Radge が「以前の検証でも stale exit は成績を薄めた。主導株は下げずに保ち合いを作ってから再び上げる」と書いている — [Cesar Alvarez「DTAYS Weekly Breakout Strategy With Time Stops」Alvarez Quant Trading, 2014-09-22](https://alvarezquanttrading.com/blog/dtays-weekly-breakout-strategy-with-time-stops/)
- O'Neilの「8週ルール」: 上抜けから2〜3週で+20%上げた銘柄は8週持ってから見直す（株価が買値より上にある間だけ） — [IBD「Hold Rule For A Fast Riser Keeps You In A Great Stock」(Yahoo転載)](https://finance.yahoo.com/news/hold-rule-fast-riser-keeps-220400512.html)。検証は、ある売買エージェントで「単純な8週ルールは韓国株−43%p・米国株−40%pで却下、直した形は+57%p（最大の1回を除くと+14%p、11回）」という小さい例だけ — [dragon1086/prism-insight PR #909（GitHub）](https://github.com/dragon1086/prism-insight/pull/909)（%pの比べる相手が不明確）

**強さで売る（クライマックス・乖離）**
- O'Neilの売りの決まり: 200日線（40週線）から70〜100%以上上に離れたら売りに備える。IBDの分析では、大きな勝ち銘柄は天井で平均200日線の+111%、上位10%は平均+189%、また上げの中で最大の週の値幅が出たときに天井に近いことが多い — [IBD「Climax Run Is High Time To Sell A Winner At Peak」(Yahoo転載)](https://www.yahoo.com/news/climax-run-high-time-sell-214200063.html)（記述統計、売買の検証ではない）
- 機械的な定義の例: 1〜3週で+25%以上、上げの中で最大の週の上げ（8%以上）、最大の週の値幅、出来高が10週平均の1.5倍以上（直近2週以内）、確認として窓・週の下半分で引ける・40週線から+70%以上 — [agnar92/Momentum PR #213（GitHub）](https://github.com/agnar92/Momentum/pull/213)（実装で、検証ではない）
- Oliver Kell（2020年 US Investing Championship 優勝 — [Trading Engineered](https://tradingengineered.substack.com/p/5-key-concepts-from-my-interview)）の「exhaustion extension」: 株価と10日EMAの間に大きな隙間が空いたら強さの中で売り始める。10週線からも離れていれば確認 — [TraderLion「Understanding the Exhaustion Extension: How to Sell Into Strength」](https://traderlion.com/technical-analysis/chart-patterns/exhaustion-extension-sell-into-strength/)（主張のみ。10日EMAか20日EMAかは資料によって違う — [TradingView「Oliver Kell - Master System」](https://www.tradingview.com/script/SmNMRIra-Oliver-Kell-Master-System/)）

**市場の局面でトレーリングの幅を変える**
- Nick Radge「Weekend Trend Trader」: 指数の10週線が上向き、20週の上昇率>30、終値が20週の高値を更新で買い。トレーリングは指数が上向きの間は40%、下向きになったら10%に締める（資料によって20%、または40%→20%） — [Quantified Strategies「The Weekend Trend Trader Strategy」](https://www.quantifiedstrategies.com/weekend-trend-trader-trading-strategy/)（ページは読めず、検索の要約）、[NeuroQuant](https://en.neuroquant.ai/en/trendfoljande-strategi-weekend-trend-trader/)、[AmiBroker フォーラム](https://forum.amibroker.com/t/recreating-code-from-weekend-trend-trader-book/20262)。Radge本人はインタビューで「大きな流れが下を向いたら新しい買いをやめ、トレーリングをずっと狭くする」と述べている — [The Chartist](https://www.thechartist.com.au/algo-trading-strategies-2/)（数字の検証結果は確認できず）
- Radgeの局面フィルターの検証（豪州株のモメンタム）: フィルターなしは年率が約3ポイント高いが、最大下落率がたびたび30%を超えた — [Nick Radge「The Importance of Regime Filters - Part 1」The Chartist, 2021-03](https://www.thechartist.com.au/the-importance-of-regime-filters/)

**建玉の増やし方（ピラミッディング）**
- S&P500の52週高値の上抜け（5%ずつ20銘柄）の例では、全額を使っている状態で買い増すとリスクが分散ではなく集中するので、1銘柄1回の買い（Max Pyramiding 1）にしている — [Optuma「Breakout Trend Following Example Quant Model」](https://www.optuma.com/help/models/examples/breakout-trend-following/)
- ピラミッディングは一般に最大下落率を増やし、S&P500の逆張りの検証では年率も下げた。効くのは暗号資産・商品のような値動きの大きい流れ — [QuantStrategy.io](https://quantstrategy.io/blog/backtesting-pyramiding-strategies-does-scaling-in-actually/)（二次的な解説、検証の詳細は不明）

**口座全体の資金管理（連勝・連敗、資産曲線）**
- TraderLionの「progressive exposure」: 5連勝以上で金額を25%増やせる、3連敗で50%減らす、負けが続いたら25〜50%減らし3〜5連敗で止める。相場が強く連勝中なら合計のリスク3〜4%、中立なら2〜2.5% — [TraderLion「Mastering Risk: The Progressive Exposure Strategy」](https://traderlion.com/risk-management/progressive-exposure/)（主張のみ。Minervini本人は決まった数字を出していない — [Tintin Trading](https://tintintrading.substack.com/p/maximizing-profits-with-progressive?open=false)）
- 資産曲線の移動平均のフィルターは大きな下げを抑えることはあるが、利益と下落の比を安定して良くはしない。2024年のメタ戦略の研究では、資産曲線で絞ると合計のRが約3%減り、最大下落率はわずかに下がっただけ — [FundingOptimal「Equity Curve Smoothing」](https://blog.fundingoptimal.com/blog/equity-curve-smoothing)（二次情報、元の研究は未確認）
- 下落のはしご（10%の下げで半分、15%で1/4、20%で20取引日休む）の例 — [tradernewbie, 2026-07-01](https://tradernewbie.com/blog/2026-07-01-equity-curve-management-drawdown-repair)（目安で、検証ではない）

**入れ替えの頻度**
- 1,215通りのモメンタムの検証（過去10年）で、週ごとの入れ替えは指数（S&P500の均等）に勝った形が0%、四半期ごとは100%。上位10銘柄は64.94%、上位30は57.78%が勝った — [Dylan Wills「An analysis of my backtesting results」Momentum Shortlist, 2026-06-22](https://momentumshortlist.substack.com/p/an-analysis-of-my-backtesting-results)（宣伝を含む個人の検証）

### Inferences
- ツール1は「2倍で55.7%を売る」以外に部分売りがない。Reidの検証（+25〜+150%のどこで何割売っても年率が下がる）を見ると、2倍より前の部分売りを足す案は試す価値が低い。逆に、2倍の後の恩株（44.3%）は「売らずに持つ」ので、手じまいを足す場合は弱さ（すでに試した: 52週高値から−25〜−50%・200日線割れ）ではなく、強さ（200日線から+100%以上・クライマックス）か局面（指数が下向きなら幅を締める）で売る形が、まだ試していない残りの方向になる。
- ツール1の「189取引日で2倍にならなければ売る」は時間の手じまいである。Alvarez・Radgeの結果は「時間で売っても良くならない、主導株は保ち合いの後に再び上げる」。ツール1の探索（`恩株ツール/バックテスト結果/買い方・売り方・現金の探索.md`）では126〜252取引日がほぼ同じで63日がやや悪いので、長さではなく「期限の日に何を条件に売るか（2倍未満か、買値より下か）」を変える形は残っている。
- ツール2では、時間の手じまい・短い線のトレーリング・建値・買い増し・資金の下げで止める・損が続いたら減らす、はすでに試して年率が下がっている。外部の証拠も同じ向きなので、これらを形を変えて再び試す価値は低い。
- 連勝で金額を増やす形は、ツール2が4銘柄×25%で全額を使っているため、増やすには信用取引（保留中の6銘柄・1.5倍）が要る。外部の証拠も主張だけなので、優先は低い。

### Gaps
- SetupAlphaの上位4つの手じまい（有料）、Weekend Trend Traderのトレーリングの幅ごとの年率・最大下落率は確認できなかった（Quantified Strategies と Medium の記事はボット確認・403で読めず）。
- Minerviniの「2Rで建値」と「強さで売る」を分けて比べた公開の検証は見つからなかった（Linköping大学の論文は503で読めず: https://www.diva-portal.org/smash/get/diva2:1774273/FULLTEXT01.pdf）。
- 「強さで売る」（クライマックス・乖離）を機械的に検証した記事は見つからなかった。数字は天井の記述統計だけ。
- US Investing Championship の優勝者とされる Martin Luk 氏（年は確認できず。9日EMAでトレーリングとの記述あり）の記事は本文が読めず、数字を確かめられなかった。Leif Soreide 氏（2019年優勝、CANSLIMの上抜け、カップ・ハイタイトフラッグ）の売りの決まりも見つからなかった — [TraderLion](https://traderlion.com/profile/leif-soreide/leif-soreide-qa/)、[Benzinga, 2022-05](https://www.benzinga.com/news/earnings/22/05/27209037/exclusive-if-trading-conditions-are-unfavourable-dont-waste-time-capital-trying-to-make-something-f)。

---

## 3. Stockbee（Pradeep Bonde）のモメンタム・バースト、Darvasボックス、Weinsteinのステージ分析の具体的な条件と検証の数字

### Takeaway
Stockbeeの4%ブレイクアウトは条件が明確（終値+4%以上・出来高が前日より多い・10万株以上、前日は値幅が狭いか陰線、3日続けて上げていない、高値の近くで引ける、若いトレンド）だが、公開された検証はない。Darvasボックスは日足の株では成績が悪いという検証が2つあり、Weinsteinのステージ分析は「上向きの移動平均のフィルターと同じ」という論文がある。どれもツールに足す強い根拠にはならない。

### Cited Findings
- 4%ブレイクアウトの検索式「c/c1>=1.04 and v>v1 and v>=100000」。3〜5日で8〜40%動く「モメンタム・バースト」を狙う。候補の条件: 3日続けて上げていない、上抜けの前日は値幅の狭い日か陰線、なめらかな値動き、1回目・2回目の上抜け（若いトレンド）。これらで4%の上げの95%以上を除く。4%の上げだけでは買いの合図ではない — [Stockbee「How do stock move on 3 to 5 day time frame」2015-05-21](https://stockbee.blogspot.com/2015/05/how-do-stock-move-on-3-to-5-day-time.html)（主張のみ、手じまい・損切りの数字は記事にない）
- 4%ブレイクアウトのTradingViewのスクリプトは候補を探す道具で、作者は「印の付いたローソク足がすべて良い売買ではない」と書いている — [lukebrod「StockBee 4% Breakout」TradingView](https://www.tradingview.com/script/YNH3Dy2j-StockBee-4-Breakout/)。勝率・期待値・下落率を出した公開の検証は見つからなかった（検索の結果）。
- BondeのEP: 放っておかれていた銘柄が材料で数%以上の窓と大きな出来高で一気に値段を変える。損切りはその日の安値の下。公開された信頼できる勝率はない — [The Right Trader「Episodic Pivot」](https://therighttrader.com/learn/trading-strategies/episodic-pivot)。2024年のTraderLionの講演の要約では、小さい会社の大きな動きでは時価総額10億ドル未満が最も大事な条件 — [Retail Trader's Repository「Pradeep Bonde: Momentum Burst Setups」](https://retailtradersrepository.substack.com/p/pradeep-bonde-momentum-bursts)（二次情報）
- Darvasボックス（Bulkowski、2001〜2010年、557銘柄と104のETF）: 1回平均約+10.5%、勝ちは約49%、1回の中の最大下落の平均13.7%、週足にすると下落が約2倍。日足の株では成績が悪く、週足のETFの方が良い — [Bulkowski「Darvas Box」thepatternsite.com](https://thepatternsite.com/Darvas.html)（検索の要約経由）
- Finlabの検証（QQQと米国株）: 確定したボックスは3つの持ち方すべてで頑健性の確かめに落ち、「失敗した仮説」 — [Finlab「Darvas Box strategy backtest: confirmed boxes fail the tests」](https://finlab.finance/en/blog/darvas-box-strategy)
- 5年の検証で年率約44%（品質の条件を厳しくすると約28%）、最大下落16% — [Financial Wisdom TV](https://www.financialwisdomtv.com/post/darvas-box-strategy-backtest-five-years-of-results)（販売サイトの記事、条件の確認ができない）
- Weinsteinのステージを機械的に作ると、市場を上回るのはステージ2だけ（年+2.3%、t=2.7）。全部入りのWeinsteinの資産配分はシャープ0.85対0.85、MAR 0.32対0.32で、1本の移動平均のフィルターと同じ。ベースや天井の記憶・RSの上乗せは「empirically inert」 — [Damian Roskill「Does Weinstein Stage Analysis Beat a Moving Average?」SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7429238)（日付は確認できず）
- ハイタイトフラッグ: 旗の前の上げが緩やかなほど上抜けの後が良く、急な下降トレンドからのものは平均+22%と悪い。新しい版の順位は56中43位 — [Bulkowski「High and Tight Flag」thepatternsite.com（2024-10-07時点）](https://www.thepatternsite.com/HTFStudy.html)（検索の要約経由。古い本の「平均+69%・失敗0%」は新しい版では使えない）

### Inferences
- Stockbeeの条件のうち、日足で検証でき、まだ試していないのは「3日続けて上げた後の上抜けは見送る」「前日が値幅の狭い日か陰線のときだけ」をミネルヴィニ・新高値V2のフィルターにする形。ただし外部の検証がなく、ツール2の「過熱（+2σ・RSI>70）を見送る」・NR7（買いのルールとして）と近いので、優先は低い。
- Darvas・Weinsteinは、外部の証拠が弱いか否定的で、ツール2でもワインスタインの10週ルールは加えると年率が27.1%→22.9〜26.3%に下がり参考の表示だけになっている（`新分析ツール/現状まとめ.md`）。足す案としては出さない。
- Bulkowskiの「急な上げの後のハイタイトフラッグは悪い」は、前の報告の優先7（ツール1の合図を上がり方で分ける）と、Muninnの「直前1か月が静か」と同じ向きの裏付けになる。

### Gaps
- Stockbeeのモメンタム・バースト・EPの公開されたバックテスト（勝率・期待値・下落率）は見つからなかった。Redditのr/algotradingにも数字のあるスレッドは見つからなかった。
- Roskillの論文の公開日・期間・対象は確かめていない（検索の要約だけ）。

---

## 4. 決算の前後・窓（ギャップ）・曜日・月末など、日足で検証できる細かい工夫

### Takeaway
上昇トレンドの銘柄の決算約27,000件（2003年〜）の個人の検証では、決算の前に売る形は持ち続けるより良くならず、勧めは「持ったまま決算をまたぎ、通常の損切りを使い、決算の前日の引けで買値より下のときだけ売る」「決算まで6取引日以内の新しい上抜けは見送る」だった。ただし2023年以降は差がなくなり、決算で損切りの下に寄り付く割合が1/6から約3割に増えた。窓については、Kullamägiの大きな勝ちほど「その朝に大きな窓がない」。曜日・月末の効果について、このテーマの個人ブログで数字のある記事は見つからなかった。

### Cited Findings
- 決算の扱いの検証: (1) 本人の実運用で決算の前日の引けに持っていた29回、(2) 2003年〜のシステムの186件、(3) 2003年〜の上昇トレンドの銘柄の決算約27,000件。29回のプロフィットファクターは、持ち続ける 4.21、X（旧Twitter）で見た「普段の決算の動きで損切りに届くなら売る」3.51、「悪い決算の下げ」版 3.55、含み益の大きさで売る割合を決めるはしご 3.16・3.22。どの決まりも最大下落率を下げなかった（下落は決算よりずっと前の損切りから来ていた）。186件でも持ち続けるより良い決まりはなく、27,000件でも決算の前に売る形は「never came out clearly ahead」。持ち続ける方が2022年までははっきり良く、2023年からはほぼ同じ。決算で損切りの下に寄り付いた割合は2023〜26年でほぼ10回に3回、それより前は約6回に1回。上昇トレンドの銘柄の決算の動きの中央値は2023年より前の3%未満から約4%に増えた。持ったまま決算をまたいだ29回が利益の約93%を生み、1回も約0.8Rより大きく負けなかった。結論は「持ったまま、通常の損切りを使い、決算の前日の引けで買値より下のときだけ売る」「決算まで6取引日以内の新しい上抜けは見送る」 — [OxPhoros Research & Trading「Holding Through Earnings Beat Every Exit Rule I Tested」Substack, 2026-10-29](https://phorosoxbeta.substack.com/p/managing-trades-around-earnings)（本人の運用は自己申告。2023〜26年で決算をまたいだのは13回だけ、と本人も注意。「強い上昇トレンド」の定義は書かれていない）
- EPの窓の大きさの定義は資料によって違う: 7.5%以上（What Works in Trading の検証）、10%以上（Kullamägi） — [What Works in Trading, 2026-10-31](https://whatworksintrading.substack.com/p/before-i-risk-a-dollar-on-one-episodic)、[qullamaggie.com](https://qullamaggie.com/my-3-timeless-setups-that-have-made-me-tens-of-millions/)
- 決算の日に全部買う形は約5万件で「0 edge」。窓が大きいほど、直前30日の上げが小さいほど、EPSの前期比とサプライズが大きいほど良い — [Stonks Capital, 2025-02-23](https://stonkscapital.substack.com/p/modeling-kullamagi-part-3-episodic?r=5igdr)
- Kullamägiの5R以上の勝ちの78.05%は「その朝に大きな窓がない」買い、損切りになった売買では68.35% — [What Works in Trading, 2026-10-17](https://whatworksintrading.substack.com/p/muninn-found-7-things-qullamaggies)
- 窓を開けた日の65.86%は陰線になる（2019〜2024年の窓） — [What Works in Trading, 2024-02-20](https://whatworksintrading.substack.com/p/deep-dive-on-gap-trading-how-did)
- リポジトリの既存の結果（ツール2、以前の数え方）: 決算をまたいだ売買は1回平均+2.58%（875件）、またがない売買は+1.28%（2,374件）、15%以上の損の割合はどちらも12%。決算の前日の寄り付きで全部売る形は年率26.5%→16.5〜24.5%。決算の5営業日前までに入る合図を買わない形は年率28.5%・最大下落率32.8%だが、乱数の3組目で設計期間が下回った — `新分析ツール/バックテスト結果/決算をまたぐかどうか.md`（2026-10-03。直した数え方の版は `直した数え方_2026-10-17/決算をまたぐかどうか.md`）

### Inferences
- ツール2の「決算の前に全部売る」は悪化を確認済みだが、OxPhorosの「含み損のときだけ売る」は条件の違う形で、まだ試していない。ツール1は決算の扱いを一度も試していない。どちらも決算日のデータ（Nasdaqの決算カレンダー、2015年〜）があるので日足で検証できる。
- ツール1は合図の翌日の寄り付きで買うので、「寄り付きが前日終値から大きく窓を開けたら見送る」は日足でそのまま検証できる。試した「1日遅れで買う」「−5〜−40%下がるのを待つ」とは別の形（買わない日を選ぶ）。
- 決算で損切りを飛び越える割合が増えている（1/6→約3割）という指摘は、ツール2の−15%の損切りと、ツール1の終値で−30%の損切りの実際の滑りが、バックテストより大きくなるおそれを示す。毎週の約定のずれの記録（`新分析ツール/現状まとめ.md`）で決算の日を分けて測れば確かめられる。

### Gaps
- 曜日・月末（turn of the month）の効果を成長株のスイングで検証した個人ブログ・Substackは見つからなかった。ツール2では「月初は買わない」「季節」はすでに年率が下がると確かめている（`新分析ツール/バックテストによる改善のまとめ.md`）。
- OxPhorosの27,000件の表（Table 4）の数字は本文から読み取れなかった。

---

## 5. 全体: ツールを改善できそうな案の一覧（30件）と、強い案はどれか

### Takeaway
30件のうち、外部の証拠があり、日足で検証でき、まだ試していない「強い案」は7件（下の Inferences）。中心は、ツール1の「期限の日の売り方」「決算の前日に含み損なら売る」「寄り付きの窓で見送る」「恩株の残りを強さか局面で売る」と、ツール2の「厳しいEP」「決算の前日に含み損なら売る」「テーマの外を複数の期間の上昇率で選ぶ」。部分売り・建値・短いトレーリング・時間で売る・ピラミッディング・資産曲線・Darvas・Weinsteinは、外部の検証もツールの検証も否定的で、試す価値は低い。

### Cited Findings
各案の書き方: 【ツール】案（数値のルール）／出典／証拠の種類／示された数字／日足で検証できるか／すでに試したものとの違い。

**A. まだ試していない案（証拠あり）**

1. 【ツール1】期限の日の条件を変える: 「189取引日で2倍にならなければ売る」を「189取引日の時点で買値より下なら売る。上なら2倍か−30%まで持つ（またはその後は50日線の終値割れで売る）」にする。
   - 出典: [Alvarez, 2014-09-22](https://alvarezquanttrading.com/blog/dtays-weekly-breakout-strategy-with-time-stops/)（Radgeのコメント付き）／証拠: バックテスト（Russell 3000、2004〜2014-06）／数字: 2〜8週後に買値より下なら売る形は年率・最大下落率をほぼ変えず、勝率と1回平均を大きく下げた。Radge「stale exit は成績を薄めた」。ツール1の探索では期限126〜252取引日がほぼ同じ、63日はやや悪い（`恩株ツール/バックテスト結果/買い方・売り方・現金の探索.md`）／日足: 可／違い: 試したのは期限の長さ（63〜252日）だけで、期限の日に売る条件（2倍未満）は同じだった。含み益（例 +50%）の銘柄を期限で売らない形は未試行。1銘柄だけなので、持ち続けると次の合図を逃す影響も一緒に測る必要がある。
2. 【ツール1・ツール2】決算の前日の引けで買値より下なら売り、上なら持ったまま決算をまたぐ。
   - 出典: [OxPhoros, 2026-10-29](https://phorosoxbeta.substack.com/p/managing-trades-around-earnings)／証拠: バックテスト（約27,000件・186件、2003年〜）＋本人の実運用29回（自己申告）／数字: PF 持ち続け4.21 対 ほかの決まり3.16〜3.55、決算で損切りの下に寄り付く割合 2023〜26年 約3割（以前は約1/6）／日足: 可（決算日は2015年〜）／違い: ツール2で試したのは「決算の前日の寄り付きで全部売る」（年率26.5%→16.5〜24.5%）で、含み損の保有だけを売る形は未試行。ツール1は決算の扱いを試していない。
3. 【ツール1】決算まで6取引日以内に入る合図は買わない（決算の翌日まで待つか見送る）。
   - 出典: 同上（OxPhoros）／証拠: 同上（新しい上抜けの見送りは本人の決まりで、個別の数字は読めず）／日足: 可／違い: ツール2では「5営業日前までは買わない」が惜しい候補（3組中2組）で、日数を変えるだけなら重複。ツール1では未試行。
4. 【ツール1（とツール2の新高値V2）】合図の翌日の寄り付きが前日の終値より大きく（例 +3%・+5%・+8%）窓を開けたら、その日は買わない。
   - 出典: [What Works in Trading, 2026-10-17](https://whatworksintrading.substack.com/p/muninn-found-7-things-qullamaggies)／証拠: Kullamägiの記録370回の特徴の比較（資金での検証ではない）／数字: 5R以上の勝ちの78.05%（元の数字85%）は大きな窓のない朝の買い、損切りでは68.35%（74%）。窓の日の65.86%は陰線（[2024-02-20](https://whatworksintrading.substack.com/p/deep-dive-on-gap-trading-how-did)）／日足: 可（始値と前日終値）／違い: ツール1で試したのは「1日遅れで買う」「−5〜−40%下がるのを待つ」で、窓の大きさで買わない日を選ぶ形は未試行。ツール2のミネルヴィニは「寄り付きがピボット+3%超なら見送り」がすでにある。
5. 【ツール1】恩株の残り（44.3%）に、市場の局面で幅を変えるトレーリングを付ける: 指数（S&P500かQQQ）の10週線が上向きの間は最高値の終値から−40%、下向きになったら−10〜−20%に締める。
   - 出典: Radge「Weekend Trend Trader」（[Quantified Strategies](https://www.quantifiedstrategies.com/weekend-trend-trader-trading-strategy/)・[NeuroQuant](https://en.neuroquant.ai/en/trendfoljande-strategi-weekend-trend-trader/)・[AmiBroker フォーラム](https://forum.amibroker.com/t/recreating-code-from-weekend-trend-trader-book/20262)の要約）／証拠: 本で公開された売買システム（年率・下落率の数字は確認できず）。局面フィルターは年率を約3ポイント下げ下落を抑える（[Radge, 2021-03](https://www.thechartist.com.au/the-importance-of-regime-filters/)）／日足: 可／違い: 試した恩株の出口は固定の幅（52週高値から−25〜−50%）と200日線割れで、局面で幅を切り替える形ではない。前の報告の優先4（恩株の残りに出口を付ける）の別の形。
6. 【ツール1】恩株の残りの半分を「強さ」で売る: 終値が200日線から+100%以上（または+70%以上）上、または「1〜3週で+25%以上・上げの中で最大の週の上げ（8%以上）・出来高が10週平均の1.5倍以上」のクライマックスの週の次の寄り付きで売る。
   - 出典: [IBD（Yahoo転載）](https://www.yahoo.com/news/climax-run-high-time-sell-214200063.html)、[agnar92/Momentum PR #213](https://github.com/agnar92/Momentum/pull/213)、[TraderLion（Kell）](https://traderlion.com/technical-analysis/chart-patterns/exhaustion-extension-sell-into-strength/)／証拠: 主張と天井の記述統計のみ／数字: 大きな勝ち銘柄の天井は平均200日線の+111%、上位10%は+189%／日足: 可（週足は日足から作れる）／違い: 試した恩株の出口はすべて弱さ（下げ・線割れ）で売る形。強さで売る形は未試行。
7. 【ツール2】5つ目の買いのルールとして厳しいEP: 決算の翌営業日の寄り付きが前日終値から+10%以上、出来高が50日平均の2倍以上、直前30取引日の上昇率が小さい（例 +10%以下）、SECの四半期売上が前年比+25%以上。翌日の寄り付き（または窓の日の終値）で買い、損切りは窓の日の安値か−15%、手じまいは終値の20日線割れ。
   - 出典: [Stonks Capital part 3, 2025-02-23](https://stonkscapital.substack.com/p/modeling-kullamagi-part-3-episodic?r=5igdr)、[Kullamägi](https://qullamaggie.com/my-3-timeless-setups-that-have-made-me-tens-of-millions/)／証拠: 個人のバックテスト（対象・費用不明）＋本人の主張／数字: 決算の日を全部買うと約5万件で「0 edge」、条件で絞ると年率30%・最大下落率29%・1,878回（2007年末〜）／日足: ほぼ可（EPSサプライズはアナリスト予想がないので使えない。売上の伸び・一部のEPSで代える）／違い: 試した決算後のドリフトは「窓+5%・出来高2倍」だけで、全体の年率は変わらなかった（`効率を上げる案_QQQ・指数の逆張り・決算後のドリフト.md`）。窓10%・直前の上げが小さい・売上の条件・20日線の手じまいは入っていない。
8. 【ツール2】テーマの外の候補を、1・3・6・12か月の上昇率の上位（例 各上位100か上位2%）＋その期間で+30%以上＋保ち合いの締まり（10日線と20日線の差が小さい、株価が10日線の近く）で選ぶ。
   - 出典: [Stonks Capital part 2, 2025-02-17](https://stonkscapital.substack.com/p/modeling-kullamagi-part-2-momentum)／証拠: 個人のバックテスト／数字: 年率19%・最大下落率21%・2,382回（2007年末〜、SPY>140日EMA）／日足: 可／違い: 今のテーマの外は「RS≧90・30週線が上向き・業種の強さ上位20%」で、入れても年率が上がらなかった（2026-10-18）。複数の期間の上昇率の順位と締まりで選ぶ形は未試行。
9. 【ツール2】ミネルヴィニ・新高値V2に O'Neil の8週ルール: 買ってから15取引日以内に終値で+20%以上になった銘柄は、買ってから40取引日（8週）までは50日線割れ・かぶせ線・反転の半分売りを使わず、−15%の損切りだけにする。
   - 出典: [IBD（Yahoo転載）](https://finance.yahoo.com/news/hold-rule-fast-riser-keeps-220400512.html)、[prism-insight PR #909](https://github.com/dragon1086/prism-insight/pull/909)／証拠: 主張＋ごく小さい検証（11回）／数字: 単純な形は韓国株−43%p・米国株−40%pで却下、直した形は+57%p／日足: 可／違い: 試した売り55種類は「売りを足す」形で、早く上がった銘柄の売りを一時的に止める形は未試行。証拠は弱い。
10. 【ツール2】ミネルヴィニ・新高値V2の上抜けの前の条件にStockbeeの3つを足す: 合図の前に3日続けて上げていない、前日が値幅の狭い日（直前5日で最小）か陰線、合図の日の終値が値幅の上25%以内。
    - 出典: [Stockbee, 2015-05-21](https://stockbee.blogspot.com/2015/05/how-do-stock-move-on-3-to-5-day-time.html)／証拠: 主張のみ（「4%の上げの95%以上を除く」）／日足: 可／違い: 試した「過熱（+2σ・RSI>70）を見送る」・NR7（買いのルールとして）に近いが、この組み合わせをフィルターにした形は未試行。
11. 【ツール2】Stockbeeのモメンタム・バーストを空き枠のルールに: 終値が前日比+4%以上、出来高が前日より多い、上の3条件、3〜5取引日で売る（または+8%で利益確定）。
    - 出典: 同上、[TradingView（lukebrod）](https://www.tradingview.com/script/YNH3Dy2j-StockBee-4-Breakout/)／証拠: 主張のみ（公開の検証なし）／日足: 可／違い: この形の買いのルールは未試行。ただしツール2の空き枠はQQQで年率が上がっており、短い売買で埋める案は年率を下げやすい。
12. 【ツール2】ベースの数: ミネルヴィニの上抜けを、上昇の始まり（200日線の上抜けか52週安値）から数えて1つ目・2つ目のベースに限る。
    - 出典: [Stockbee（young trend を好む）](https://stockbee.blogspot.com/2015/05/how-do-stock-move-on-3-to-5-day-time.html)、O'Neil系の考え／証拠: 主張のみ／日足: 可（ベースの数え方を決める必要がある）／違い: 未試行と思われる。
13. 【ツール2】ミネルヴィニの出来高の条件を緩める（50日平均の2倍→1.0〜1.5倍）。
    - 出典: [The American Compound, 2026-12-03](https://americancompound.substack.com/p/he-made-3348-in-one-year-this-8-rule)／証拠: 11か月・588回の個人の検証（費用なし）／数字: 出来高の少ない上抜けの勝ち54.6%、平均より多い上抜け52.6%／日足: 可／違い: `backtest_minervini2.E_base(2.0)` を選んだときにほかの倍率を比べた可能性がある（要確認）。
14. 【ツール2・急落の底】手じまいを「終値が5日線を上回る」から「RSI(2)が70を超える」に変えた形と比べる（長く持つ）。
    - 出典: [TradingMarkets（Connors・Alvarez）「Moving Averages and the RSI: Two Exit Strategies」](https://tradingmarkets.com/?p=742785)、[The Right Trader](https://therighttrader.com/learn/trading-strategies/rsi-2-strategy)／証拠: 主張（数字は読めず）／日足: 可／違い: 試したのは「20日線で売る」（ちょる子氏の方法）。RSI(2)の手じまいは未試行。
15. 【ツール1】合図の前1か月の値動きが静かな（例 直前20日のATR%が小さい・最大の1日の上げが小さい）合図を優先する、または静かでない合図を見送る。
    - 出典: [What Works in Trading, 2026-10-17](https://whatworksintrading.substack.com/p/muninn-found-7-things-qullamaggies)、[Bulkowski HTF](https://www.thepatternsite.com/HTFStudy.html)／証拠: 特徴の比較＋パターンの統計／数字: 静かな月 70.73% 対 57.59%、急な下降からのハイタイトフラッグは平均+22%／日足: 可／違い: 前の報告の優先7（上がり方で合図を分ける）と同じ向き。新しい案ではなく、優先7の裏付けとして扱う。
16. 【ツール1・ツール2】決算の日の滑り（損切りの下で寄り付いた回数と幅）を、毎週の約定のずれの記録で決算の日だけ分けて測る（ルールは変えない）。
    - 出典: [OxPhoros](https://phorosoxbeta.substack.com/p/managing-trades-around-earnings)（2023〜26年は決算の約3割が損切りの下で寄り付き）／証拠: 個人の検証／日足: 可（バックテストでも始値で約定させれば測れる）／違い: 今の約定のずれの記録は決算の日を分けていない。
17. 【検証の方法】日足のブレイクアウトの検証で勝率が40%を超えたら、入った日の安値の損切り・すでに上抜けた銘柄の扱いの先読みを疑う。
    - 出典: [What Works in Trading, 2026-10-17](https://whatworksintrading.substack.com/p/muninn-found-7-things-qullamaggies)（+2.4186R→−0.4308R）、[martkling6](https://github.com/martkling6/qullamaggie-bo-backtester)（日足では高値と安値の順番が分からない）／証拠: 検証のやり直しの実例／違い: ツール2はすでに「直した数え方」を使っている。新しいルール（案7・8・11）を検証するときの注意として使う。

**B. 外部の検証が否定的、またはすでに試したものに近い案（試す価値は低い）**

18. 【ツール2】3〜5日で1/3〜1/2を売り建値へ、残りを10日線・20日線（Kullamägi）: 3日で売る形は悪い（[Stonks part 2](https://stonkscapital.substack.com/p/modeling-kullamagi-part-2-momentum)）、+1Rで半分売り建値は+23,019ドル対持ち続け+33,392ドル、3R以上は10回対41回（[American Compound](https://americancompound.substack.com/p/he-made-3348-in-one-year-this-8-rule)）。ツール2では「1.5〜5倍で利益確定・建値へ」で年率17〜25%に下がり、10日線割れ・20日線割れの売りも年率を下げた — すでに試したものに近い。
19. 【ツール1】2倍より前の部分売り（例 +25〜+75%で1/4〜1/2）: どの目標・割合でも年率が下がった（[Reid, 2026-03-02](https://enlightenedstocktrading.substack.com/p/is-taking-partial-profits-in-trend)、基準21.6%・最大下落41.7%・MAR 0.52）。未試行だが外部の証拠は反対。2倍で全部売る形は試した。
20. 【ツール2】短い線・短いチャネルのトレーリング: 「Shorter lookback, more exits, less money」、5日の終値チャネルは1回−0.17%（[SetupAlpha, 2026-08-09](https://setup4alpha.substack.com/p/trailing-stop-vs-fixed-stop-tested)）、トレーリングは3×ATRでも害（[VladPetrariu](https://github.com/VladPetrariu/Qullamaggie-breakout-scanner)）。ツール2の売り55種類で試した（シャンデリアほか）。
21. 【ツール2】N週後に買値より下なら売る（時間で売る）: 年率・最大下落率を良くしない（[Alvarez](https://alvarezquanttrading.com/blog/dtays-weekly-breakout-strategy-with-time-stops/)）。
22. 【ツール2】損切りをADR（1日の平均値幅）以内にする: 3×ATRより狭いと中央値がマイナス（[VladPetrariu](https://github.com/VladPetrariu/Qullamaggie-breakout-scanner)）。損切りの幅（8・10・18〜30%）はすでに試した。
23. 【ツール2】勝ちに買い増す（ピラミッディング）: 全額を使う状態ではリスクの集中（[Optuma](https://www.optuma.com/help/models/examples/breakout-trend-following/)）、最大下落率が増える（[QuantStrategy.io](https://quantstrategy.io/blog/backtesting-pyramiding-strategies-does-scaling-in-actually/)）。ツール2の「上がったら買い増す」は年率が下がった。
24. 【ツール2】連勝で増やす・連敗で減らす（5連勝で+25%、3連敗で−50%）: 主張のみ（[TraderLion](https://traderlion.com/risk-management/progressive-exposure/)）。「損が続いたら金額を減らす」「3連敗で止める」はすでに試して年率が下がった。連勝で増やす側は信用取引が要る（保留中）。
25. 【ツール2】資産曲線の移動平均・下落のはしご（10%で半分、15%で1/4、20%で休む）: 安定して良くならない（[FundingOptimal](https://blog.fundingoptimal.com/blog/equity-curve-smoothing)、[tradernewbie](https://tradernewbie.com/blog/2026-07-01-equity-curve-management-drawdown-repair)）。「資金全体の下げで止める（最高値から15%・20%）」は見送り済み。
26. 【ツール2】Darvasボックスを買いのルールに: 日足の株で悪い（[Bulkowski](https://thepatternsite.com/Darvas.html)）、頑健性の確かめに落ちた（[Finlab](https://finlab.finance/en/blog/darvas-box-strategy)）。タートル55日などの上抜けのルールは試した。
27. 【ツール2】Weinsteinのステージ2: 移動平均のフィルターと同じ（[Roskill, SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7429238)）。30週線が上向き・RS≧90、ワインスタイン10週は試した。
28. 【両方】指数の線で買いを止める（SPY>140日EMA、SPY>100日線）: [Stonks part 2](https://stonkscapital.substack.com/p/modeling-kullamagi-part-2-momentum)、[Alvarez](https://alvarezquanttrading.com/blog/dtays-weekly-breakout-strategy-with-time-stops/)。すでに試した（Kullamägi・Clenow の形、市場全体の判定104通り）。
29. 【ツール1】相場が直前に走っていない日の合図だけ買う（Muninn「calm market」70.73%対56.33%、[What Works in Trading](https://whatworksintrading.substack.com/p/muninn-found-7-things-qullamaggies)）: ブレッドス・50日線からの乖離で見送る形を試した範囲に近い。
30. 【ツール2】入れ替えを増やす: 週ごとの入れ替えは指数に勝った形が0%、四半期は100%（[Momentum Shortlist, 2026-06-22](https://momentumshortlist.substack.com/p/an-analysis-of-my-backtesting-results)）。回転売買はすでに試した。

### Inferences
**強い案（証拠があり、日足で検証でき、まだ試していない）— 7件**

| 順 | 案（番号） | ツール | 選んだ理由 | 気をつける点 |
|---|---|---|---|---|
| 1 | 決算の前日の引けで含み損なら売り、含み益なら決算をまたぐ（案2） | 1・2 | 外部の検証の件数が一番多い（約27,000件・186件）。ツール2の「全部売る」の悪化とは別の形で、ツール2の結果（決算をまたいだ売買の1回平均+2.58%）とも矛盾しない。損の銘柄が決算で損切りの下に寄り付く（2023年〜約3割）のを避ける向きなので、最大下落率に効く余地がある | OxPhoros自身は「どの決まりも最大下落率を下げなかった」と書いている。ツール1は1期間16回ほどなので、前の報告の優先2（少ない売買で判断する手順）で判定する |
| 2 | 期限の日に買値より下なら売り、上なら持ち続ける（案1） | 1 | 時間で売る形は良くならないという検証が2つ（Alvarez・Radge）。ツール1の自前の探索でも期限の長さは126〜252日でほぼ同じで、長さではなく条件を変える余地が残っている | 1銘柄なので、持ち続けると次の合図を逃す。合図の取り逃しの回数も一緒に出す |
| 3 | 合図の翌日の寄り付きが大きく窓を開けたら見送る（案4） | 1（V2にも） | Kullamägi本人の370回で、勝ちほど「窓のない朝」の買いが多い（78%対68%）。窓の日の約2/3は陰線。始値と前日終値だけで検証できる | 特徴の比較で、資金での検証ではない。見送った合図の後の値動き（買い逃し）を必ず並べる |
| 4 | 厳しいEP（窓10%以上・直前30日の上げが小さい・売上の伸び・20日線で売る）を5つ目のルールに（案7） | 2 | 第三者の再現で年率30%・最大下落率29%（1,878回）。全部の決算の日では優位性0で、条件で絞ると効くという向きがはっきりしている。試した決算後のドリフト（窓+5%）より条件が多い | EPSサプライズは使えない。対象・費用が不明な数字なので、ツールの数え方で確かめるまで数字は当てにしない。空き枠はQQQで年率が上がっているので、それに勝つ必要がある |
| 5 | 恩株の残りの半分を強さ（200日線から+100%以上・クライマックス）で売る（案6） | 1 | 試した恩株の出口はすべて弱さで売る形で、強さで売る形は空いている。大きな勝ち銘柄の天井は平均200日線の+111%という記述統計がある。天井の近くで持ち高を減らすので、最大下落率に効く余地がある | 証拠は主張と記述統計だけ。恩株の件数は少ない（1期間で恩株1〜11件）ので、結果は数回の天井で決まる |
| 6 | 恩株の残りに、指数の局面で幅を変えるトレーリング（−40%↔−10〜20%）（案5） | 1 | 公開された売買システム（Weekend Trend Trader）の中心の工夫。試した固定の幅の出口とは違い、強い局面では持ち続け、弱い局面だけ締める | 数字の検証結果を確認できなかった。前の報告の優先4と一緒に1本の検証で比べるとよい |
| 7 | テーマの外の候補を1・3・6・12か月の上昇率の上位＋保ち合いの締まりで選ぶ（案8） | 2 | 第三者の再現で年率19%・最大下落率21%（2,382回、2007年末〜）。今のテーマの外の選び方（RS≧90ほか）は年率を上げなかったので、選び方を変える余地がある | テーマの外は著者の判定の都合で続けている枠で、改善の幅は小さいかもしれない |

- 次点: 案9（O'Neilの8週ルール。考え方は筋が通るが証拠が11回だけ）、案3（ツール1の決算の6日前の見送り）、案13（出来高の条件を緩める。すでに倍率を比べたかを先に確かめる）。
- どの案も、採用の基準（2015〜2020年／2021年〜／2015年〜NVDAを除く／2019年〜NVDAを除く、の4期間すべてで年率と最大下落率の両方が良くなる）で判定する。外部の記事の数字は、対象・費用・期間がツールと違うので、ツールでの検証の前に「良くなる」とは言えない。
- 外部の証拠がそろって否定的な形（部分売り・建値・短いトレーリング・時間で売る・ピラミッディング・資産曲線・Darvas・Weinstein）は、ツールでの結果とも一致しているので、ユーザーに次の検証として出す必要は低い。

### Gaps
- 強い案のうち、案5（局面でトレーリングの幅を変える）と案6（強さで売る）は、外部に資金での検証の数字がない。
- 案7のEPの「直前30日の上げが小さい」「窓の大きさ」のしきい値は、Stonks Capitalが数字を出していないので、ツールの検証で決める必要がある（選びすぎの割り引きが要る）。
- 恩株ツールの合図（6か月で+100%・52週高値・売上+10%）にそのまま当てはまる外部の検証（6か月で2倍になった銘柄のその後の持ち方）は見つからなかった。近いのはハイタイトフラッグ（Bulkowski）とMinerviniのパワープレイで、後者はツール1の「短期間で2倍の合図で買う」で試した範囲に近い。
- 有料部分・読めなかったページ: What Works in Trading（EPの年ごとの結果・7つの特徴のR）、SetupAlpha（上位4つ）、Quantified Strategies（Weekend Trend Trader）、Medium（Weekend Trend Trader、403）、Linköping大学の論文（503）、Financial Wisdom TV の Martin Luk 氏の記事（本文なし）。
