# 半導体・AI株のサイクルと局面の指標、個別株2倍ETFのスイングでの使い方（ブログ・記事・研究から集めた改善案）

調べた日: 2026-12-08。2024〜2026年の記事を優先した。「検索要約」と書いたものは検索結果の要約から取ったもので、本文は確かめていない（403などで開けなかった）。「自分の計算」と書いたものは、ローカルのキャッシュ（`~/.cache/stock_backtest/long/index/` の `^SOX.json`〜2026-11-06、`SOXX_full.json`・`SPY_full.json`〜2026-11-20、`^GSPC_full.json`）で計算したもので、記事の数字ではない。

## 質問1: 半導体サイクルの局面（上昇・ピーク・下降・底）を事前に見分ける指標と、その数字・データの取り方

### Takeaway
業界の統計（WSTS/SIAの売上・鉱工業生産・在庫・メモリ価格・韓国の輸出）で売買を切り替えたバックテストは、無料で読める範囲では見つからなかった。記事は「株は売上の伸びのピークの約1四半期後に天井」（Truist）と「株が売上より約4か月先に動く」（ニッセイ系の分析を引いたブログ）で食い違い、2026年は韓国の輸出が+265%なのに株は6月の高値から大きく下げた。業界の統計は「株価の下げが業績の天井か、評価の調整か」を見分ける補助になるが、それだけで売買のタイミングを決められるという証拠は弱い。価格だけで作れる指標（業種の2年の上昇の大きさと加速、対S&P500の相対の向き）の方に、学術研究と集計の裏付けがある。

### Cited Findings

**業界の売上（WSTS・SIA）**
- WSTSの「Historical Billings Report」は無料でダウンロードできる（XLSX。地域別の月次と3か月移動平均。ログイン不要）。転載には許可が要る — [WSTS Historical Billings Report](https://wsts.org/67/Historical-Billings-Report)
- SIAは毎月、WSTSのデータで世界の半導体売上を発表している。2026年10月分のリリースは2026-12-08の時点で出ていて（約5週の遅れ）、10月の売上は前年比+149.9%、20か月連続の増加（検索要約） — [SIA](https://www.semiconductors.org/global-semiconductor-sales-increase-5-9-month-to-month-in-october/)
- Truist（William Stein、2026-10-20のメモ。StockWire Xの2026-10-21の記事経由で、メモ本体は非公開）: 半導体株は、売上の伸び（前年比）のピークの**約1四半期（約3か月）後**に天井を打つのが普通で、「2四半期前」という通説は違う。ただし2000年・2018年・2021〜22年は株が業績より先に下げた。需要の伸びは普通は約29%で、周期の7四半期目にピーク。2026年10〜12月期の予想は前年比+74%（15四半期連続で改善） — [StockWire X](https://stockwirex.com/analysis/semiconductor-stocks-cycle-peak-truist-october-2026/)
- SOX指数は実際の半導体売上より約4か月早く動く、という記述（ニッセイアセットマネジメントの分析を引いた個人ブログ。一次資料は未確認。検索要約） — [note（ゆるっと半導体）](https://note.com/handoutainews/n/n30cd7ff7e899)
- アモーヴァ・アセットマネジメント（旧日興アセット、2024-01-24）: 世界の半導体売上の前年比は約3〜4年周期で好不調が入れ替わり、SOX指数の前年比は「先行性を伴いながら」同じ周期を描いた（先行の月数・数字は記載なし。図は2008年1月〜2023年12月の月次） — [アモーヴァ](https://www.amova-am.com/market/rakuyomi/2024/vol-1959)
- Morningstar（2025-09-16、Business Insider経由）: 典型的な半導体の周期は約4年。半導体の出荷額の伸びは「すでに鈍り始めた」とし、AIの支出は2025年がピークで2026年に減速の危険があるとした（数字なし） — [Yahoo Finance](https://finance.yahoo.com/news/even-ai-gold-rush-cant-154213354.html)
- Fidelity International（2024年ごろの記事。検索要約）: 2022年10月に始まった周期は18か月目で、ピークに近いとした — [Fidelity International](https://fidelityinternational.com/editorial/article/chart-room-time-to-be-semicautious-dab5a0-en5)
- JPMorgan（2026年、検索要約）: 在庫・生産能力・納期には業界全体の天井の合図は見当たらず、注意点はメモリの長期契約の価格だとした — [EconoTimes](https://econotimes.com/JPMorgan-Finds-No-Broad-Peak-Signal-Across-Semiconductor-Cycle-1781345)

**BBレシオ（受注÷出荷）**
- SEMIの北米半導体製造装置のBBレシオは2016年12月分（1.06）が最後で、2017年に打ち切られた。理由は一部の参加企業の報告の仕方が変わったこと。出荷額（billings）の月次報告は続くが、月次のプレスリリースは2022年2月にやめた。BBレシオ1991〜2016年・出荷額1991〜2025年の過去データは有料で販売 — [SEMI（2017年1月の出荷額）](https://semi.org/en/north-american-semiconductor-equipment-industry-posts-january-2017-billings)、[SEMI Historical Billings](https://www.semi.org/en/products-services/market-data/historical-billings)

**米国・日本の公的統計（無料）**
- 個人ブログ「コンボイ」（2026-08-25）は、無料の公的統計4つで「波の何合目か」を測るとする: (1) 経済産業省の鉱工業生産「電子部品・デバイス工業」の出荷の伸び−在庫の伸び（プラスなら「作っても足りない」、マイナスなら「売れ残りが積み上がる」。符号と向きで判断し、数値のしきい値はない）、(2) 内閣府の機械受注「電子計算機等」（約1.5〜2か月遅れ）、(3) 台湾の輸出（7日前後に公表。2026年7月は753億ドル、前年比+32.9%、33か月連続のプラス）、(4) 韓国の輸出（2026年7月の半導体は410.1億ドル、+179%）。バックテストはない — [note（コンボイ）](https://note.com/anatanotame/n/n5c491c3c6f00)
- 米国のFREDには、半導体・電子部品の鉱工業生産（IPG3344S、1972年〜）、半導体の生産者物価指数（PCU334413334413、1967年〜）、コンピュータ・電子製品の新規受注（A34SNO、1992年〜）と在庫（A34HTI、1992年〜）がある。2026-12-08に取得して、どれも最新は2026年10月分だった（自分で確認） — [FRED IPG3344S](https://fred.stlouisfed.org/series/IPG3344S)、[FRED PCU334413334413](https://fred.stlouisfed.org/series/PCU334413334413)、[FRED A34SNO](https://fred.stlouisfed.org/series/A34SNO)、[FRED A34HTI](https://fred.stlouisfed.org/series/A34HTI)

**ISM新規受注**
- ISMの2025年9月の新規受注は48.9（縮小）で、半導体関連の回答者は関税の影響を挙げた — [ISM 2025年9月（Webull経由）](https://www.webull.com/news/13606601746043904)
- ISMの2026年7月の新規受注は56.7で7か月連続の拡大。回答者は「半導体の最終製品と接続（電源・ネットワーク・フォトニクス）の需要が好調」とした — [ISM 2026年7月](https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/pmi/july)
- SentimenTraderは、ISM新規受注は製造業の生産の先行指標だが、株式市場の主な合図ではないとする — [SentimenTrader](https://sentimentrader.com/blog/a-recovery-in-manufacturing-bodes-well-for-stocks)

**韓国・台湾の輸出**
- 韓国の2026年11月の半導体輸出は前年比+264.9%の629.8億ドルで、輸出全体の51.8%。輸出全体は1,216.4億ドル（前年比+100.2%）で過去最高 — [techi](https://www.techi.com/south-korea-chip-exports-record-november-sk-hynix-samsung-micron-shares/)、[FX Broker Trust](https://www.fxbrokertrust.com/insights/south-korea-november-exports-hit-record-1216b-as-chips-reach-52)
- 韓国の半導体輸出は2026年8月に前年比+209%、9月の最初の20日間は+259%（Citi） — [CNBC 2026-09-03](https://www.cnbc.com/2026/09/03/south-korea-semiconductor-exports-surging-concerns.html)
- 一方で、輸出が伸び続けているのに、KOSPIは2026年6月の最高値から約39%下にあり、売りは輸出の増加中に起きた（検索要約。techiまたはInvesting.comの記事） — [techi](https://www.techi.com/south-korea-chip-exports-record-november-sk-hynix-samsung-micron-shares/)、[Investing.com](https://www.investing.com/analysis/asia-open-the-ai-tide-comes-rolling-back--and-chip-trade-is-catching-every-boat-200692584)
- LPLは、韓国の輸出はS&P500の利益の合図になりうるとした（約2年前の記事で、別の期間の話） — [LPL Research](https://www.lpl.com/research/blog/korean-exports-surge-what-this-may-signal-for-the-s-p-500.html)
- 韓国の輸出とSOXの先行の月数を数字で示した資料は見つからなかった（日本語・英語とも。検索要約）。

**メモリ価格（DRAM・NAND）**
- Silicon Analysts（2026-08-28、個人名なし）: スポット価格は、公開市場から見られる中で「3〜6か月先の契約価格の最良の先行指標」。天井ではスポットが契約より先に下がる。チップのスポットがモジュールのスポットを上回る逆転は、モジュール価格の急騰の約2〜4週前の合図（筆者の推定）。売り手が在庫を出し惜しむのは上昇の初期、在庫を一気に出すのはスポットの天井の早い合図 — [Silicon Analysts](https://siliconanalysts.com/analysis/dram-spot-price-signals-2026)
- 同記事の過去データの入手先は、TrendForceのスポット価格の報告と、自社のデータ（匿名利用は1日20回まで）。無料で長い日次の履歴が取れるとは書いていない — [Silicon Analysts](https://siliconanalysts.com/analysis/dram-spot-price-signals-2026)
- Luminixは、スポットが契約に先行する期間を過去の目安で8〜12週とする — [Luminix](https://www.useluminix.com/reports/industry-analysis/dram-cycle-position-analysis-peak-timing-indicators)
- Bernstein（2026年12月ごろ）はMicronを格下げし、NANDの価格のピークは約6か月先、DRAMは約12か月先とした。消費者向けDDR4のスポットは下がり、一部は契約価格を下回った — [TechNewsReel](https://technewsreel.com/semiconductors-and-chips/bernstein-downgrades-micron-as-memory-prices-approach-peak)
- TrendForceは2026年10〜12月期の汎用DRAMの契約価格を+10〜15%、NANDを+15〜20%と予想。2026年1〜3月期のDRAMは+90〜95%だった（検索要約） — [Blockwest](https://blockwest.co/research/memory-shortage-tracker-dram-nand-prices-micron-sandisk-december-2026/)

**ハイパースケーラーの設備投資**
- DollarLiquidityのページは、MSFT・AMZN・GOOGL・METAの設備投資の合計の前期比の伸び（「2次微分」）を載せる。動画の作者の考え方として、設備投資が過去最高でも前期比の伸びが横ばい・マイナスになったら手仕舞う、とする（数値のしきい値なし）。2022-03〜2026-09の19点で、最新は22.34%（未発動）、最小−14.07%、最大27.21%、発動4回・警戒3回。バックテストや株価のピークとの比較はない — [DollarLiquidity](https://stock.dollarliquidity.com/en/cloud-capex-growth)
- J.P. Morganは、設備投資の伸びは2027年以降に大きく鈍る見込みとし、5社の2027年の予想は1.2兆ドル。2026年前半は、AIの設備を作る側（半導体・ハード）が、使う側より上がったとする — [J.P. Morgan AM](https://am.jpmorgan.com/us/en/asset-management/institutional/insights/market-insights/market-updates/on-the-minds-of-investors/where-to-invest-in-stocks-amidst-the-ai-selloff/)
- GQGは、ハイパースケーラーの設備投資の伸びが鈍れば、半導体の利益の上振れは反転するとする（主張） — [GQG](https://gqg.com/insights/dotcom-on-steroids-part-iii/)
- UBSの設備投資の伸びの予想は2026年+76%、2027年+25%、2028年+6%（StockWire Xの記事中） — [StockWire X](https://stockwirex.com/analysis/semiconductor-stocks-cycle-peak-truist-october-2026/)

**相対強度（SOX・SMHとS&P500の比）**
- SentimenTrader（Jason Goepfert、2024-12-02）: SMH÷S&P500の「相対トレンドスコア」（0〜10。平均線の長さは非公開）が10から0に落ちたとき、SMHはその後6か月で1回を除いて全部マイナス。S&P500の2か月後の平均は−2.9%、プラスは25%。半導体が30日以内に高値を付けた後8%以上下げ、S&P500が最高値のとき、S&P500が最高値から1%以内という厳しい版では翌月の勝ちは7回中2回 — [SentimenTrader](https://sentimentrader.com/blog/the-problem-with-a-lagging-semiconductor-sector)
- SentimenTraderの別の研究（検索要約。どの記事かは未確認）: 半導体のファンドと市場の比が78週の平均線の上（有利な期間）の最大下落は−31.7%（2020年のコロナ）、下（不利な期間）は−57.8% — [SentimenTrader](https://sentimentrader.com/blog/why-semiconductors-matter)
- SOXは2000年と2007年の天井で、S&P500より約6か月早く天井を打った（AJ Bellの記事。検索要約。ページは開けなかった） — [AJ Bell](https://www.ajbell.co.uk/group/news/sox-index-pauses-breath-ahead-nvidia-results-after-massive-surge)

### Inferences
- 予想の外れの例がそろっている: Fidelity（2024年に「18か月目で天井に近い」）とMorningstar（2025-09に「AIの支出は2025年がピーク」）の後も、SOXは2025年に+42.2%（S&P500は+16.4%）上がり、2026-06-22に天井を付けた（自分の計算: `^SOX.json`）。周期の年齢や「伸びの鈍化」の言葉だけで守りに入るルールは早すぎる危険がある。
- 2026年の天井（SOXは2026-06-22から2026-11-05までに−38.4%。自分の計算）は、韓国の半導体輸出・SIAの売上がまだ大きく伸びている中で起きた。Truistの言う「株が先に下げる」型（2000・2018・2021〜22）に当たる。業界の統計は、天井を「先に」知らせる道具ではなく、下げの後に「業績はまだ崩れていない（評価の調整）」か「業績も崩れた」かを分ける道具として使う方が、記事の内容に合う。
- 無料で月次の履歴が取れて、発表の遅れを入れて検証できるのは、FRED（IPG3344S・A34SNO・A34HTI・PCU334413334413。改定前の当時の値はALFREDで取れる）とWSTSの月次売上（約5週遅れ）。メモリのスポット価格の長い履歴は無料では取れないので、過去の検証は難しい。
- 価格だけで作る指標（対S&P500の相対の向き）は、毎日あり、遅れもなく、キャッシュのデータですぐ検証できる。

### Gaps
- 業界統計（WSTSの前年比・BBレシオ・メモリ価格・韓国の輸出）で売買を切り替えたバックテストの数字は、無料で読める範囲では見つからなかった。
- 韓国・台湾の半導体の輸出の月次の履歴を無料で機械的に取る方法（APIやCSV）は確かめられなかった（韓国貿易協会・関税庁・台湾財政部の公式サイトは開いていない）。
- Truistのメモの元の表（何回の周期で、各回の遅れの月数）は非公開。
- TrendForce・DRAMeXchangeの過去のスポット価格を無料で取る方法は見つからなかった。

## 質問2: 半導体株の季節性・決算の集中の効果

### Takeaway
半導体株は「10月〜2月が強く、9月が弱い」という集計が複数ある（SOXXの2001〜2026年の月平均で9月−2.52%、11月+5.24%）。ただし2026年9月はSOXXが+11.3%で、季節性はAIの需要や金利に負けることがある。NVIDIAの決算日やTSMCの月次売上の発表日の前後の効果を系統的に数えた資料は見つからなかった。

### Cited Findings
- TradingViewのSOXXの季節性の表（2001年8月〜2026年9月。検索要約）: 10月の平均+2.98%、11月+5.24%、12月+0.28%、9月−2.52%（プラスの月は44%）。ETFの値で、SOX指数そのものではない — [TradingView](https://in.tradingview.com/symbols/NASDAQ-SOX/seasonals)
- 過去25年で、10月〜2月の5か月が半導体株を持つのに一番良い期間。Bank of AmericaのVivek Aryaは10〜12月期と1〜3月期を最良の2つの季節とする（検索要約） — [Webull（Benzinga）](https://www.webull.com/news/15673403701396480)
- 9月は普通、半導体株の一番悪い月だが、SOXXは2026年9月に+11.3%で、2001年以降で2番目に良い9月だった（検索要約） — [Benzinga](https://www.benzinga.com/markets/stocks/26/10/62108975)
- Schaeffer'sは、半導体株は5月に上回りやすいとする。NVIDIAは過去10年で5月が一番良い月（検索要約） — [Schaeffer's](https://www.schaeffersresearch.com/content/bgs/2026/05/05/your-semiconductor-stock-cheat-sheet-for-may)
- Interactive Brokers（2026年6月、検索要約）: 季節性から見て、半導体株はその後4か月（6〜9月ごろ）下がりやすい — [Interactive Brokers](https://www.interactivebrokers.com/campus/traders-insight/semiconductors-vs-sp-500-who-wins-seasonally/)
- Motley Foolは、この2年は強い利益・金利の低下・AIの計算需要が季節のパターンを打ち消したとする — [Motley Fool](https://www.fool.com/investing/2026/04/23/semiconductor-stocks-historic-run-history-says/)
- SOXの長い連騰の後（David Dierking、Motley Fool、2026-04-23。Yahoo Financeのデータで筆者が計算）: 9日以上の連騰は1994〜2025年に8回。その後の平均は1か月+3.4%、3か月+8.4%、6か月+13.1%、12か月+28.1%。1・3・6か月後は8回中7回プラス。2026年3月31日〜4月23日は17日連続で+40.7% — [Yahoo Finance（Motley Fool）](https://finance.yahoo.com/markets/stocks/articles/semiconductor-stocks-historic-32-run-031036467.html)
- 2026年5月のNVIDIAの決算前に半導体株が上げた、という個別の報道はあるが、決算前後の平均の動きを数えた研究は見つからなかった — [Yahoo Finance](https://finance.yahoo.com/markets/article/intel-micron-and-other-semiconductor-stocks-extend-bounce-ahead-of-nvidia-earnings-114957534.html)

### Inferences
- 季節性は、キャッシュの日足（SOXX 2001年〜、^SOX 1994年〜）ですぐ確かめられる。使うなら「6〜9月は2倍ETFを使わず株で買う」のように、2倍ETF（値動きの大きさと目減りが効く部分）だけに当てる形が、買いの合図を減らさずに済む。ただし月を選ぶ自由度が大きく、過剰適合しやすい。
- 長い連騰の後の成績は良い（n=8）。「過熱で売る・見送る」を業種単位で入れる案を退ける材料になる。
- NVIDIAの決算日は `earnings.json` にあるので、決算の前後の2倍ETFの目減り・ギャップの大きさは自分で数えられる。

### Gaps
- NVIDIAの決算日・TSMCの月次売上の発表日（毎月10日ごろ）の前後の効果を数えた記事・研究は見つからなかった。
- Quantpedia・CXO Advisoryの半導体の季節性の研究は、今回は確かめられなかった。

## 質問3: 個別株の2倍ETFの目減り・追随の誤差・保有日数・局面ごとの成績と、スイングでの使い方

### Takeaway
目減りは「値動きの大きさの2乗×保有期間」に比例し（理論式）、同じ向きに続く相場では逆に得になる（自己相関）。個別株の2倍ETFは、値動きが大きく直近によく上がった株に後から作られるので、天井近くで始まりやすい（学術）。投資家の平均保有は約4日。「何日まで」「値動きがいくら以上なら使わない」という数値のルールは、信頼できる出典では見つからず、自分で検証するしかない。

### Cited Findings
- Bessembinder（2025年8月）の個別株レバレッジETFの研究（Alpha Architectの要約）: 対象は運用開始〜2025年6月で、6本から33本に増え、合計約174億ドル。目減りは前の日と逆に動きやすいときに起き、同じ向きが続くときは得になる — [Alpha Architect](https://alphaarchitect.com/leveraged-single-stock-etfs/)
- Murray & Sammon「The Costs and Benefits of Leveraged ETFs」（arXiv、2026-11-01、v2は11-03）: 個別株のレバレッジETFは、値動きの大きさと過去のリターンの分布の上の方の株に作られやすく、宝くじのような支払いを求める個人の需要に応えるが、目減り・高い資金調達コスト・悪いタイミングの影響を大きくする。株価指数のレバレッジETFは上げ相場で得をし、投資家の利益は1,000億ドル超（うち約400億ドルは元の資産を持つより多い分） — [arXiv 2611.01392](https://arxiv.org/abs/2611.01392)
- Huang（FMA 2025、「The Rise of Single-Stock ETFs and More Volatile Stock Prices」）: 個別株の買いのETFの投資家の平均保有は約4日、売りのETFは約1.2日。個人投資家の平均は約2日で、指数ETFの約20分の1。個別株ETFの経費は平均で年1.13%。日々のリバランスのため、保有期間が長いほど株の倍数から離れる — [FMA（PDF）](https://www.fmaconferences.org/Taipei/Papers/261.pdf)
- MDPI（2025）: レバレッジ商品の目減りと追随の誤差は、保有期間が長いほど、元の資産の値動きが大きいほど大きい（検索要約） — [MDPI JRFM](https://www.mdpi.com/1911-8074/19/10/805)
- Cheng & Madhavan（2009）の近似式（Trainor 2025が引用。検索要約）: レバレッジβのファンドの期間Tのリターン ≈ (元の資産のリターン)^β × exp(((β−β²)/2)×σ²_T) − 1。目減りは期間中の分散σ²_Tで決まる。中くらいのリターン・値動きの仮定でのみ比較的正確 — [MDPI JRFM 19(1)](https://www.mdpi.com/1911-8074/19/1/20)
- Hsieh・Chang・Chen（arXiv、2025-04-28）: 目減りは値動きの大きさだけでなく、リターンの自己相関で決まる。AR(1)の係数がプラス（トレンド）なら複利の効果はプラス、マイナス（平均回帰）ならマイナス。SPY・QQQの約20年で、60・90・120日の窓の複利の効果は、持続的な上げ（2009年以降、2016〜17年、2020〜21年）でプラス、2014〜15年と2022年でマイナス。自己相関の係数は−0.4〜+0.6の間で動く。経費などで年0.8〜1.0ポイント負ける。値動きの集まり（GARCH）の方が自己相関より効くこともある — [arXiv 2504.20116](https://arxiv.org/html/2504.20116v1)
- Morningstar: 個別株のレバレッジETF 518本の中央値は、2026年7月までの4年で−38%（既存の報告の引用） — [Morningstar](https://morningstar.com/funds/these-etfs-had-one-job-they-didnt-do-it-costing-traders-billions)
- 2026年は半導体ETFで1日±4%超の動きが34回あり、記録的な値動きの年だった（暗号資産系のニュースサイト。質に注意） — [Crypto Briefing](https://cryptobriefing.com/semiconductor-etf-record-volatility-2026/)
- NVIDIAが前の高値を26%上回った時点で、NVDLは前の高値の約4%下にいた（既存の報告の引用。今回はページが403で開けなかった） — [ETF.com](https://www.etf.com/sections/news/nvdl-etf-explained-leveraged-nvidia-decay-risk-and-who-should-actually-own-it)

### Inferences
- 2倍の場合、上の式から目減り ≈ σ²×T（σは年率の値動き、Tは年）。年率60%の株を20取引日持つと約2.9%、年率100%なら約7.9%の目減りになる（自分の計算: 0.36×20/252、1.00×20/252）。今のルール（直近1年の実測の目減りが年15%未満の銘柄だけ2倍ETF）は銘柄ごとの過去1年の平均で決めるので、買う日の値動きがその時だけ大きい場合（決算の後・急落の底の買いなど）を区別していない。コナーズの急落の底（5日で−15%）は、まさに値動きが一時的に大きく、翌日に戻りやすい（逆向きの動き）場面なので、2倍ETFの目減りが一番効く場面のはず。
- Murray & Sammonの「上場は天井に近い株に起きる」と、Ben-Davidらの「新しいテーマETFの上位5銘柄は上場後に負ける」（質問4）を合わせると、新しい2倍ETFが上場した直後の株で2倍ETFを使うのは、タイミングが悪くなりやすい。ただし2倍ETFの実データは2022年以降が多いので、採用の基準の4期間のうち2015〜2020年では効果が出ない。
- 2022年より前の仮の2倍ETFには経費も資金調達コストも入っていない（既存の報告の注記）。年1.13%（経費）＋資金調達のずれを入れると、2倍ETFを使う案の評価が変わりうる。

### Gaps
- Bessembinderの研究の、保有日数ごとの不足分の数字は、要約からは取れなかった（Alpha Architectのページは今回403）。
- 個別株の2倍ETFについて、「値動きがいくら以上なら使わない」「何日まで持つ」を検証した資料は見つからなかった。
- 「Preying on Leveraged ETFs」（arXiv 2608.03703、引け前のリバランスの先回り）は開いていない。
- 検索要約には「5取引日を超えて持たない、1回の取引は資金の5%以下」（質の低いブログ。SECの「1日を超える保有向きではない」という文言の引用も一次資料で確かめられない）と、「NVDLは数時間〜数日持つ短期トレーダー向けで、数週間・数か月向きではない」という記述があったが、どのページの記述かを特定できなかったので、出典付きの事実としては使わない。

## 質問4: テーマ株（AI・半導体）のブームの終わり方と、終わりの前の合図

### Takeaway
一番しっかりした研究は Greenwood・Shleifer・You（2019）で、業種の2年の超過上昇が+100%を超えると2年以内に−40%の暴落の確率は53%（+150%で80%）。暴落した例は、上がり方の「加速」・値動きの増加・増資・若い会社の上昇が目立った。天井は合図の最初から平均約6か月後。テーマETFの新規上場も天井の近さを示す（Ben-Davidら）。広がりの衰えなどの実務家の合図には、数字の裏付けがほとんどない。

### Cited Findings
- Greenwood・Shleifer・You「Bubbles for Fama」（Journal of Financial Economics 131(1), 2019, pp.20–43。米国の業種1926〜2014年、海外の業種1986〜2014年で確認）: 業種の急な上昇は平均の将来リターンを下げないが、暴落の確率を大きく上げる。2年の超過リターンが50%→100%で、暴落（その後2年以内に−40%の下げ）の確率は20%→53%、150%で80% — [NBER要約（検索）](https://www.nber.org/system/files/working_papers/w23191/w23191.pdf)、[論文PDF（NJIT）](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)、[RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:131:y:2019:i:1:p:20-43)
- 同論文の表4（米国の41回の急上昇）: 暴落した例とそうでない例の差は、加速（2年リターン−最初の1年のリターン）1.213 vs 0.911（t=2.54）、値動きの1年の変化 +0.079 vs −0.023（t=2.07）、年齢の傾き（若い会社が古い会社より上がる分）0.052 vs −0.029（t=2.73）、増資した会社の割合（1年で5%以上の株式発行かIPO）33.1% vs 21.8%（t=1.78）、市場のCAPE 25.3 vs 18.4（t=1.90）。売買高は差がない（−0.061、t=−1.12）。売上の伸びも差がない（−0.016） — [論文PDF（NJIT）](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)
- 同論文の表6: 急上昇の業種をすべて持ち続けると、1年+9%、2年0%、4年+10%。値上がりだけで売ると1年では約5%負けるが、無リスク資産に移すと2年で+13%上回る。値上がり＋値動き（暴落例の平均より大きい）で売ると20回が対象で65%が暴落し、無リスク資産に移すと受け身に対して1年+1%、2年+10%、4年+13%（4年で有意）。値動き・年齢・簿価時価比・加速による戦略は2年で10%以上上回る。暴落を正しく当てても、業種はその後平均6か月上がり続けた — [論文PDF（NJIT）](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)
- 発表のスライドでは、暴落を正しく当てた場合も、価格は急上昇を最初に見つけてから約5.4か月後に天井 — [Wharton（Greenwoodのスライド）](https://jacobslevycenter.wharton.upenn.edu/wp-content/uploads/2018/09/Greenwood-Slides-1.pdf)
- Ben-David・Franzoni・Kim・Moussawi「Competition for Attention in the ETF Space」（Review of Financial Studies 36, 2023）: 特化型（業種・テーマ）ETFは最初の5年でリスク調整後に約30%負ける。全体では年−3.2%、上場5年以内では約−6%（4ファクターのアルファ−5.88%/年）。原因は上場時に元の株が割高なこと。上場12か月以内のETFの上位5銘柄を買う戦略でも同じくらい負ける — [論文PDF](https://gwern.net/doc/economics/2022-bendavid.pdf)、[NBER](https://nber.org/papers/w28369)
- セクターETF 34本が200日線を50%上回った後（Rocky White、Schaeffer's、2026-06-03。検索要約）: 翌月の平均は−0.6%で、SPYに勝ったのは33%。2週間後は+1%で63%が勝ち。同じ時期のSPYは6か月で+9.1%（93%がプラス）。50日線を25%上回った後は翌月−3%、SPYに勝ったのは31% — [Schaeffer's](https://www.schaeffersresearch.com/content/analysis/2026/06/03/now-could-be-the-time-to-buy-these-2-etfs)
- 実務家の主張（数字なし）: 相対強度の線が平らになり、業種内の広がりが止まり、主力株が業種の平均に負け始めると、物色の循環は成熟 — [Nader Trader](https://www.nadertrader.org/ahead-of-the-herd-tactical-framework-positioning-sector-rotations-before-they-become-crowded/)
- BTIGのJonathan Krinskyは、テクノロジーの中の大きなずれなど2000年の天井に似た合図が増えているとする（主張） — [BigGo Finance](https://finance.biggo.com/news/bbde8d5b-dff1-4612-9522-f1d556b0052f)
- 半導体ETFへの資金の流れ（2026年）: 4月はSOXXが20.5億ドル（前の月の記録の2倍超）、SMHが34億ドルで、ともに過去最高 — [DayTraders](https://daytraders.com/news/2026/04/21/soxx-smh-record-inflows-april-2026)。6月中旬〜下旬までの1か月で、個人の半導体ETFの買いが過去最高の120億ドル — [Crypto Briefing](https://cryptobriefing.com/retail-semiconductor-etf-buying-record-12-billion/)。7月にSOXXが1日で過去最高の54億ドルの流入（検索要約） — [ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/semiconductor-etf-s-record-cash-haul-masks-a-market-still-wrestling-with/69916301)。「熱狂の時の大きな流入は逆張りの合図」という主張に、バックテストを付けた記事はなかった（検索要約）。

### Inferences
- 自分の計算（キャッシュの`^SOX.json`と`^GSPC_full.json`の月末値。配当なし）: SOXの2年の超過上昇が+100%以上になった月は、1994年以降で1999-12〜2000-10と、2026-05・06・09だけ。最初の合図（1999-12、2026-05）からSOXの天井（2000年3月ごろ、2026-06-22）まで約1〜3か月で、論文の平均（約6か月）より短い。加速はどちらも論文の暴落例の平均（1.21）を超えていた（1999-12は1.34、2026-05は1.58）。
- 自分の計算（SOXX÷SPYの配当込み、2001年〜）: 2年の超過上昇が+50%以上の月は、2010-11〜2011-01、2017-07〜2018-06、2020-10〜2022-03、2024-06〜10、2026-04〜2026-11。どの期間の後にも半導体の大きな下げ（2011年、2018年10〜12月、2022年、2024年7月以降、2026年6月以降）があった。ただし2020-10〜2021年末は上げが1年以上続いており、「その時点で売る」と大きな上げを逃す。2倍ETFだけを止める、枠を減らす、など弱い形にする方が合う。
- 自分の計算（SOXXの200日線からの乖離、2001年〜）: 200日線を50%以上上回った日は2026-04-24〜2026-07-10の47日だけ。Schaeffer'sの合図は、2015年以降の半導体では1回しか起きていないので、検証の回数が足りない。
- 自分の計算（SentimenTraderの「半導体が先に崩れる」の再現。定義を簡単にした版）: SOXが30日以内に最高値を付けた後8%以上下げ、S&P500が最高値から1%以内の日は1994年以降10回（間隔40日以上）。S&P500の21日後は10回中8回プラスで、「S&P500が下がる」とは出なかった。SentimenTraderの数字は、使う指数（S&P1500の半導体指数）と定義に敏感な可能性がある。
- 増資の割合・若い会社の上昇は、SECのXBRL（株数）と日足の初日（上場日の代わり）で87銘柄について作れる。論文の中で海外でも効いたのは値動きと増資。

### Gaps
- 2018年の暗号資産・半導体、2021年のEV・グロースのブームの終わりの合図を、日足で比べた研究は見つからなかった（検索では実務家の意見だけ）。
- 半導体ETFの資金の流れの過去の日次データを無料で取る方法は確かめられなかった（発行済み口数の履歴）。

## 目的: 改善案の一覧（25件）と強い案の選定

### Takeaway
25件の案を集めた。学術の裏付けがあり、キャッシュのデータで検証でき、まだ試していないのは、(1) 業種の2年の超過上昇と加速で守る、(2) 買う日の短期の値動きで2倍ETFか株かを選ぶ、(3) 仮の2倍ETFに経費・資金調達コストを入れる点検、(4) 対S&P500の相対の向き、(5) 増資の広がり、など。業界統計（WSTS・鉱工業生産・在庫・メモリ価格・設備投資）は、無料で取れるものはあるが、売買を切り替えた証拠は記事にない。

### Cited Findings（案の一覧。出典の詳細は上の各節）

各案: ルール案／出典／証拠の種類／示された数字／今のデータで検証できるか／すでに試したものとの違い。

**A. 価格だけで作る局面の指標（毎日、遅れなし）**

1. **業種の2年の超過上昇＋加速で守る**
   - ルール案: SOX（または87銘柄の等金額平均、あるいは小グループ）の2年リターン−S&P500の2年リターンが+100%以上（弱い版は+50%）で、加速（2年リターン−最初の1年のリターン）が1.2以上、または値動きの1年の変化がプラスなら、2倍ETFを使わない・同時に持つ数を減らす・待機資金をQQQから短期国債に移す。合図から6か月は様子を見る形も。
   - 出典: Greenwood・Shleifer・You（JFE 2019） — [論文PDF](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)
   - 証拠: 学術（米国41回＋海外で確認）。
   - 数字: +50%で暴落確率20%、+100%で53%、+150%で80%。加速1.213 vs 0.911（t=2.54）。値上がり＋値動きで無リスク資産へ移すと、2年+10%、4年+13%。天井は平均約6か月後。
   - 検証: できる（`^SOX.json` 1994年〜、`SOXX_full.json` 2001年〜、SPY）。ただし+100%は2015年以降で2026年の1回だけ（自分の計算）なので、+50%の弱い版か、87銘柄の小グループ（メモリ・光通信・装置など）に当てて回数を増やす必要がある。
   - 違い: 「過熱を見送る・待つ」は銘柄ごとの短い期間の過熱。「市場全体の判定」は市場の指標。「SOXの30週線（ステージ2）」は向き。これは業種全体の2年の上昇の大きさと上がり方の形（加速）を使う。

2. **対S&P500の相対の向きで2倍ETFを使うかを決める**
   - ルール案: SOX÷S&P500（またはSMH÷SPY）が78週（約390日）の平均線の上なら2倍ETF、下なら株で買う（または同時に持つ数を3にする）。
   - 出典: SentimenTrader（Goepfert 2024-12-02、別の研究は検索要約） — [SentimenTrader](https://sentimentrader.com/blog/the-problem-with-a-lagging-semiconductor-sector)
   - 証拠: バックテスト（有料サービス。定義の一部が非公開）。
   - 数字: 比が78週線の上の期間の最大下落は−31.7%、下は−57.8%。相対スコア10→0の後、SMHは6か月で1回を除きマイナス。
   - 検証: できる（キャッシュの指数・ETF）。
   - 違い: 試したのは「SOXが上昇の局面のときだけ2倍ETF」「SOXが30週線の上の後40日だけ2倍ETF」で、SOXそのものの向き。これは市場に対する相対の向き。

3. **半導体が先に崩れてS&P500が高値のとき、待機資金をQQQから短期国債へ**
   - 出典: SentimenTrader（Goepfert 2024-12-02）、AJ Bell（検索要約） — [SentimenTrader](https://sentimentrader.com/blog/the-problem-with-a-lagging-semiconductor-sector)、[AJ Bell](https://www.ajbell.co.uk/group/news/sox-index-pauses-breath-ahead-nvidia-results-after-massive-surge)
   - 証拠: データの集計（回数が少ない）。
   - 数字: S&P500の2か月後の平均−2.9%、プラス25%。厳しい版は翌月7回中2回の勝ち。SOXは2000年・2007年にS&P500より約6か月早く天井。
   - 検証: できる（`BIL_full.json`・`SHY_full.json` がある）。ただし自分の簡単な再現では、S&P500は21日後に10回中8回プラスで、裏付けられなかった。
   - 違い: 試した「社債ETFで暴落を検知」「恐怖指数・相場の幅」とは使う指標が違う。待機資金の置き場所だけを変える。

4. **SOXが200日線を50%以上上回る間は、2倍ETFの新規使用をやめる（最初の2週間は除く）**
   - 出典: Rocky White（Schaeffer's 2026-06-03、検索要約） — [Schaeffer's](https://www.schaeffersresearch.com/content/analysis/2026/06/03/now-could-be-the-time-to-buy-these-2-etfs)
   - 証拠: データの集計（34本のセクターETF。回数は少ない）。
   - 数字: 翌月平均−0.6%、SPYに勝つ33%。2週間後は+1%、63%。
   - 検証: できるが、SOXXで該当は2026-04〜07の47日だけ（自分の計算）。
   - 違い: 「過熱を見送る」（銘柄ごと）に近い。業種単位で、2倍ETFだけに当てる点が違う。回数が少なく優先度は低い。

5. **SOXの長い連騰は売りの合図にしない（反証の材料）**
   - 出典: Dierking（Motley Fool 2026-04-23） — [Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/semiconductor-stocks-historic-32-run-031036467.html)
   - 証拠: データの集計（n=8）。
   - 数字: 9日以上の連騰の後、1か月+3.4%、3か月+8.4%、6か月+13.1%、12か月+28.1%。1・3・6か月は8回中7回プラス。
   - 検証: できる。新しいルールではなく、業種単位の「過熱で売る」案を退ける根拠。

**B. 暦・決算の日付**

6. **季節性: 6〜9月は2倍ETFを使わず株で買う（10〜2月は使う）**
   - 出典: TradingView（SOXX 2001〜2026、検索要約）、Benzinga・Webull（BofA）、Interactive Brokers（2026年6月、検索要約） — [TradingView](https://in.tradingview.com/symbols/NASDAQ-SOX/seasonals)、[Webull](https://www.webull.com/news/15673403701396480)、[Interactive Brokers](https://www.interactivebrokers.com/campus/traders-insight/semiconductors-vs-sp-500-who-wins-seasonally/)
   - 証拠: データの集計。
   - 数字: 9月−2.52%（プラス44%）、10月+2.98%、11月+5.24%。10〜2月が25年で最良の5か月。2026年9月は例外で+11.3%。
   - 検証: できる（SOXX・SOX・87銘柄の日足）。月の選び方の自由度が大きいので、近い形（5〜9月、7〜9月など）でも良いかを確かめる必要がある。
   - 違い: 試したものに暦の案はない。

7. **NVIDIAの決算の直前（2〜3日）は、2倍ETFで新しく買わない（株で買う）**
   - 出典: 系統的な研究なし。決算前に半導体株が上げた個別の報道のみ — [Yahoo Finance](https://finance.yahoo.com/markets/article/intel-micron-and-other-semiconductor-stocks-extend-bounce-ahead-of-nvidia-earnings-114957534.html)
   - 証拠: 主張なし・逸話。
   - 検証: できる（`earnings.json`）。
   - 違い: 試した「決算後のドリフト」とは別（決算の前のギャップの危険を2倍ETFで倍にしない）。優先度は低い。

**C. 2倍ETFの使い方**

8. **買う日の元の株の短期の値動きで、2倍ETFか株かを選ぶ**
   - ルール案: 買う日の元の株の直近20日の値動き（年率）がX%（例: 60〜80%）を超えるなら株、以下なら2倍ETF。または予想の目減り σ²×(予定の保有日数/252) が一定以上なら株。
   - 出典: Cheng & Madhavan（2009）の式（Trainor 2025の引用、検索要約）、Hsieh ほか（2025）、MDPI（2025） — [MDPI JRFM 19(1)](https://www.mdpi.com/1911-8074/19/1/20)、[arXiv 2504.20116](https://arxiv.org/html/2504.20116v1)、[MDPI JRFM 19(10)](https://www.mdpi.com/1911-8074/19/10/805)
   - 証拠: 学術（理論式と実証）。
   - 数字: 2倍の目減り ≈ σ²×T。年率60%で20日持つと約2.9%、100%なら約7.9%（自分の計算）。持続的な上げでは複利の効果がプラス、2014〜15年・2022年はマイナス。
   - 検証: できる（キャッシュの株価で20日の値動き。2倍ETFの実データは2022年〜、それ以前は仮の値）。
   - 違い: 今の条件は「直近1年の実測の目減りが年15%未満」で、銘柄ごとに1年の平均で決める。優先6は自己相関で決める。「ATRで金額を変える」は金額の調整で、2倍ETFか株かの選択ではない。これは買うたびに、その時の値動きで決める。とくにコナーズの急落の底のように、値動きが一時的に大きい買いを分けられる。

9. **2倍ETFを持つ日数に上限（N日を超えたら株に乗り換え）** — 優先6と重複
   - 出典: Huang（FMA 2025）、MDPI（2025、検索要約） — [FMA](https://www.fmaconferences.org/Taipei/Papers/261.pdf)、[MDPI JRFM 19(10)](https://www.mdpi.com/1911-8074/19/10/805)
   - 証拠: 学術（保有日数の実態）。
   - 数字: 個別株の買いのETFの平均保有は約4日、個人は約2日。経費は平均年1.13%。「5日以内」という数値のルールは出典を特定できなかった。
   - 違い: 既存の報告の優先6に「持って一定の日数を超えたら元の株に乗り換える」がすでにある。新しいのは数字（約4日）だけ。

10. **新しく2倍ETFが上場した株は、上場後6〜12か月は2倍ETFを使わない（株で買う）**
    - 出典: Murray & Sammon（arXiv 2026-11）、Ben-Davidほか（RFS 2023） — [arXiv 2611.01392](https://arxiv.org/abs/2611.01392)、[論文PDF](https://gwern.net/doc/economics/2022-bendavid.pdf)
    - 証拠: 学術。
    - 数字: 個別株のレバレッジETFは値動き・過去リターンの上の方の株に作られる。特化型ETFは最初の5年で約30%負ける（年約−6%）。上場12か月以内のETFの上位5銘柄でも同じくらい負ける。
    - 検証: 2倍ETFの日足の初日で上場日がわかる。2022年以降だけで、2015〜2020年の期間では効果が出ない（採用の基準の4期間すべてで良くなるかは判定できない）。
    - 違い: 今の条件は過去1年の目減りで、上場からの日数は見ていない。

11. **仮の2倍ETF（2022年より前）に、経費と資金調達のコストを入れて点検する**
    - 出典: Huang（経費年1.13%）、Hsieh ほか（経費などで年0.8〜1.0ポイント）、Murray & Sammon（個別株は資金調達コストが高い） — [FMA](https://www.fmaconferences.org/Taipei/Papers/261.pdf)、[arXiv 2504.20116](https://arxiv.org/html/2504.20116v1)、[arXiv 2611.01392](https://arxiv.org/abs/2611.01392)
    - 証拠: 学術・データ。
    - 検証: できる。仮の値に年1.5〜3%の費用を日割りで引き、今のルール（2倍ETFを使う）が4期間で良いままかを見る。
    - 違い: ルールは変えない点検。既存の報告の「経費や実際の約定のずれは入らない」の穴を埋める。

12. **2倍ETFの自己相関で使い分ける** — 既存の優先6そのもの
    - 出典: Hsieh ほか（2025）。追加の数字: 自己相関の係数は−0.4〜+0.6で動く、値動きの集まり（GARCH）の方が効くこともある — [arXiv 2504.20116](https://arxiv.org/html/2504.20116v1)
    - 違い: 再提案しない。優先6の検証で、案8（値動き）と並べて比べるのがよい。

**D. 業界の統計（月次・四半期）**

13. **WSTSの世界売上の前年比のピークから約3か月後に、2倍ETFをやめる・枠を減らす**
    - 出典: Truist（StockWire X経由） — [StockWire X](https://stockwirex.com/analysis/semiconductor-stocks-cycle-peak-truist-october-2026/)
    - 証拠: 主張（集計の詳細は非公開）。反対の主張あり（SOXが売上より約4か月先行）。
    - 数字: 株の天井は売上の伸びのピークの約1四半期後。需要の伸びのピークは約29%、7四半期目。例外は2000・2018・2021〜22。
    - 検証: できる（WSTSの月次は無料。発表は約5週遅れなので、遅れを入れる）。ピークの判定は後でしかわからないので、「前年比が3か月続けて下がった」のように、その時にわかる形にする。
    - 違い: 試した金利・物価・雇用は経済全体。これは業界の売上。

14. **株の前年比が下を向いたのに、売上の前年比はまだ上（株が先に下げる型）なら守る**
    - 出典: Truist（2000・2018・2021〜22の例）、韓国の2026年（輸出+264.9%なのにKOSPIは高値の約39%下） — [StockWire X](https://stockwirex.com/analysis/semiconductor-stocks-cycle-peak-truist-october-2026/)、[techi](https://www.techi.com/south-korea-chip-exports-record-november-sk-hynix-samsung-micron-shares/)
    - 証拠: 主張・逸話。
    - 検証: できる（SOXとWSTS）。
    - 違い: 案13と逆向きの使い方。業界統計を「下げの性質の判定」に使う。

15. **米国の半導体・電子部品の鉱工業生産（FRED IPG3344S）の前年比の向きで攻めと守り**
    - 出典: アモーヴァ（SOXの前年比は売上の前年比に先行）、コンボイ（生産の向き） — [アモーヴァ](https://www.amova-am.com/market/rakuyomi/2024/vol-1959)、[note](https://note.com/anatanotame/n/n5c491c3c6f00)
    - 証拠: 主張のみ（バックテストなし）。
    - 検証: できる（FRED無料、1972年〜、約1.5か月遅れ。改定前の値はALFRED）。
    - 違い: 試した経済指標は金利・物価・雇用。これは業界の生産。

16. **在庫循環: 新規受注（出荷）の伸び−在庫の伸びがプラスなら攻め、マイナスなら守り**
    - 出典: コンボイ（日本の鉱工業「電子部品・デバイス」の出荷−在庫） — [note](https://note.com/anatanotame/n/n5c491c3c6f00)
    - 証拠: 主張のみ。
    - 検証: できる（FREDのA34SNO・A34HTI＝コンピュータ・電子製品の受注と在庫、1992年〜。経済産業省の鉱工業指数も無料）。米国の系列は半導体だけではない。
    - 違い: 新しい。

17. **メモリのスポット価格の天井（スポットが契約価格を下回る、チップとモジュールの逆転）でメモリ株の買いを止める**
    - 出典: Silicon Analysts（2026-08-28）、Bernstein、Luminix — [Silicon Analysts](https://siliconanalysts.com/analysis/dram-spot-price-signals-2026)、[TechNewsReel](https://technewsreel.com/semiconductors-and-chips/bernstein-downgrades-micron-as-memory-prices-approach-peak)、[Luminix](https://www.useluminix.com/reports/industry-analysis/dram-cycle-position-analysis-peak-timing-indicators)
    - 証拠: 主張。
    - 数字: スポットは契約価格に3〜6か月先行（別の記事は8〜12週）。NANDのピークは約6か月先、DRAMは約12か月先（Bernstein）。
    - 検証: 過去の日次は無料では取れない。前向きに毎朝記録すれば、数年後に検証できる。
    - 違い: 新しいが、今は検証できない。

18. **ハイパースケーラーの設備投資の前期比の伸びがゼロ以下になったら守る**
    - 出典: DollarLiquidity（動画の作者の考え方）、J.P. Morgan、GQG — [DollarLiquidity](https://stock.dollarliquidity.com/en/cloud-capex-growth)、[J.P. Morgan AM](https://am.jpmorgan.com/us/en/asset-management/institutional/insights/market-insights/market-updates/on-the-minds-of-investors/where-to-invest-in-stocks-amidst-the-ai-selloff/)
    - 証拠: 主張のみ（バックテストなし）。
    - 数字: 2022-03〜2026-09の19点で発動4回。最新22.34%（未発動）。
    - 検証: できる（SECのXBRLの設備投資「PaymentsToAcquirePropertyPlantAndEquipment」を、今ある四半期売上と同じ方法で取る。決算日もある）。ただしAIの設備投資と半導体のつながりは2023年以降で、回数が少ない。
    - 違い: 新しい。

19. **韓国の半導体輸出（毎月1日、10日・20日の速報）の前年比**
    - 出典: CNBC・techi・LPL — [CNBC](https://www.cnbc.com/2026/09/03/south-korea-semiconductor-exports-surging-concerns.html)、[LPL](https://www.lpl.com/research/blog/korean-exports-surge-what-this-may-signal-for-the-s-p-500.html)
    - 証拠: 主張・逸話（相関の研究なし）。2026年は輸出が伸びる中で株が下げた。
    - 検証: 無料の機械的な取り方は未確認。
    - 違い: 新しいが、証拠が弱い。

20. **台湾の輸出・日本の機械受注（電子計算機等）**
    - 出典: コンボイ — [note](https://note.com/anatanotame/n/n5c491c3c6f00)
    - 証拠: 主張のみ。優先度は低い。

21. **ISM新規受注**
    - 出典: ISM、SentimenTrader — [ISM 2026年7月](https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/pmi/july)
    - 証拠: 主張のみ。2025年はISMの受注が縮小（9月48.9）の中でSOXが+42.2%（自分の計算）で、つながりが弱い。優先度は低い。

**E. ブームの終わりの合図（テーマの中の性質）**

22. **増資の広がり: 87銘柄のうち、株数が1年で5%以上増えた会社の割合が高いと守る**
    - 出典: Greenwood・Shleifer・You — [論文PDF](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)
    - 証拠: 学術。
    - 数字: 暴落した急上昇の増資の割合33.1% vs 21.8%（t=1.78）。海外の方が予測力が少し強い。
    - 検証: できる（SECのXBRLの発行済み株数。無料）。
    - 違い: 新しい。

23. **若い会社が古い会社より上がっているときは守る（年齢の傾き）**
    - 出典: Greenwood・Shleifer・You — [論文PDF](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)
    - 証拠: 学術。
    - 数字: 0.052 vs −0.029（t=2.73）。
    - 検証: できる（上場日の代わりに日足の初日、または上場年。87銘柄の若い3分の1と古い3分の1の1年リターンの差）。
    - 違い: 新しい。

24. **テーマETFへの資金流入の記録を逆張りの合図にする**
    - 出典: DayTraders・Crypto Briefing（2026年の記録） — [DayTraders](https://daytraders.com/news/2026/04/21/soxx-smh-record-inflows-april-2026)、[Crypto Briefing](https://cryptobriefing.com/retail-semiconductor-etf-buying-record-12-billion/)
    - 証拠: 主張のみ。4月・6月・7月に流入の記録が続き、SOXは6月22日に天井を付けた（逸話）。
    - 検証: 流入の履歴はない。SOXL（`SOXL_full.json`）の売買代金の急増で代用はできる。
    - 違い: 新しいが証拠が弱い。

25. **周期の年齢（底から何か月）で天井を読む** — 反例として記録
    - 出典: Fidelity（2024年に「18か月目で天井に近い」）、Morningstar（2025-09に「4年周期、AIの支出は2025年がピーク」）、Truist（7四半期目） — [Fidelity International](https://fidelityinternational.com/editorial/article/chart-room-time-to-be-semicautious-dab5a0-en5)、[Yahoo Finance](https://finance.yahoo.com/news/even-ai-gold-rush-cant-154213354.html)
    - 証拠: 主張。その後もSOXは2026年6月まで上がった。
    - 違い: 採用しない方がよい例として残す。

**参考（再提案しない）**: テーマの中の広がりの衰え（指数は高値なのに、テーマの中で50日線の上の銘柄が減る）は、実務家の主張だけで（[Nader Trader](https://www.nadertrader.org/ahead-of-the-herd-tactical-framework-positioning-sector-rotations-before-they-become-crowded/)）、試した「87銘柄のうち強い銘柄の割合で守りと攻め」とほぼ同じ。違うのは「価格と広がりのずれ」を見る点だけ。

### Inferences（強い案の選定と理由）

証拠があり、今のデータで検証でき、まだ試していないものから選んだ（順位は目安）。

1. **案8: 買う日の短期の値動きで2倍ETFか株かを選ぶ** — 目減りが値動きの2乗に比例するのは理論で、実証もある。今の条件（1年の平均）と違い、急落の底のように値動きが一時的に大きい買いを分けられる。キャッシュの株価だけで作れて、検証は `opt2` 1本ずつ。優先6（自己相関）と並べて同じ回で比べると効率がよい。
2. **案11: 仮の2倍ETFに経費・資金調達コストを入れる点検** — ルールの変更ではないが、2倍ETFに関わる全部の比較（今のルールを含む）が甘くなっていないかの確かめ。短時間で済み、他の2倍ETFの案を評価する前提になる。
3. **案1: 業種の2年の超過上昇＋加速** — 一番しっかりした学術の裏付け（暴落確率53%〜80%、加速のt=2.54）。2000年と2026年の天井の前にSOXが条件を満たしていた（自分の計算）。弱点は回数の少なさなので、+50%の弱い版、または87銘柄の小グループに当てる。弱い形（2倍ETFだけを止める、枠を4→3）で、上げを逃す損を小さくする。「今回の期間（2026年）→過去の似た下げ（2000年）→全期間」の順の検証に合う。
4. **案2: SOX÷S&P500の相対の向きで2倍ETFを使い分ける** — バックテストの数字（最大下落−31.7% vs −57.8%）があり、試した「SOXそのものの向き」と違う。キャッシュで計算できる。
5. **案22・23: 増資の広がり・若い会社の上昇** — 学術の裏付けあり（t=1.78・2.73）。SECのデータ（今ある取得の仕組み）で作れる。ただし作るのに手間がかかるので、案1の補助として後に回してもよい。
6. **案6: 季節性で2倍ETFだけを止める** — データの集計の裏付けがあり、検証は一番簡単。ただし過剰適合しやすいので、近い月の組み合わせでも良いかを必ず確かめる。
7. **案13: WSTSの売上の前年比（発表の遅れを入れる）** — 無料で取れて、試していない。証拠は主張だけで、記事どうしで向きが食い違うので、「効かない」ことの確認になる可能性が高い。
8. **案10: 新しい2倍ETFの上場直後** — 学術の裏付けは強いが、2022年以降しか検証できず、採用の基準（4期間すべて）を満たせるかは判定できない。前向きの記録（既存の優先9）に「上場からの日数」の列を足すのが現実的。

選ばなかった主な案: 案3（自分の簡単な再現で裏付けられなかった）、案4（2015年以降で1回だけ）、案17（メモリ価格の過去データが無料でない）、案18（回数が少なく、AIとのつながりは2023年以降）、案19〜21・24（証拠が主張だけ）、案25（外れた例）。

### Gaps
- 業界統計で売買を切り替えたバックテストは見つからなかったので、案13〜21の効き目は自分で検証するまでわからない。
- Alpha Architect・Morningstar・ETF.com・Benzinga・Interactive Brokersの記事は今回403で開けず、数字は検索要約か既存の報告から取った。
- 自分の計算はキャッシュのデータで簡単に確かめたもので、ツールの `opt2` の検証ではない。SOXの指数は配当なし、SOXXは配当込み。
