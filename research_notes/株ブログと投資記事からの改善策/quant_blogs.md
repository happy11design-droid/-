# 英語のクオンツ・研究系ブログに載った、個別株のモメンタム・52週高値・成長株・短期の逆張り・ブレイクアウトの改善策（2つのツールへの当てはめ）

調べた日: 2026-12-08。調べた先: Quantpedia、Alpha Architect、CXO Advisory、Concretum Group、Newfound Research、CFA Institute（Robeco の研究者の寄稿）、Quantified Strategies、Price Action Lab と、それらが引用している元の論文（SSRN・NBER・学術誌）。Allocate Smartly・Robot Wealth・Return Stacked・Verdad・AQR・Research Affiliates・Two Centuries Investments は、この問いに使える記事が見つからなかった（各節の Gaps に書いた）。
「すでに試したもの」は、依頼文の一覧と、リポジトリの記録（`新分析ツール/バックテスト結果/`・`恩株ツール/バックテスト結果/`・`恩株ツール/次の改善の議題.md`・`新分析ツール/現状まとめ.md`）で確かめた。前回の調査（`reports/AI米国株 発信者の手法と改善策.md`）の優先1〜9と重なる案は、その旨を書いた。

## 問1: 個別株のモメンタムの改善（残差・業種調整、52週高値への近さ、12-7、売上・利益のモメンタム、崩れへの対策、MAX、季節性）と、1銘柄・少数集中に当てはめる注意

### Takeaway
研究の裏付けが一番厚いのは「市場・業種の動きを除いた上昇（残差・固有モメンタム）」と「値動きの大きさで量を調整する形」で、どちらもリスク調整後の成績をおよそ2倍にし、最大下落を減らしたと報告されている。ただし、ほぼすべてが数百〜千銘柄の上位・下位10%を毎月入れ替える（多くは空売りも含む）研究で、1〜4銘柄の集中した形では効果の大きさは保証されない。さらに、残差モメンタムは第三者の再現が弱く、52週高値への近さも実務家の再現で市場に負けた例があり、値動きでの量の調整は両ツールで試して良くならなかった。

### Cited Findings
**残差（固有）モメンタム**
- Quantpedia の「Residual Momentum Factor」: Fama-French の3ファクターで回帰した残差で順位を付ける。元の論文は Blitz, Huij, Martens (2011)。総リターンのモメンタムに比べ、リスク調整後の利益をおよそ2倍にし、時期による成績のばらつきが小さいと紹介。12-1か月版でシャープ0.34、最大下落−59.74%、月ごとの入れ替え、対象は約1,000銘柄 — [Quantpedia（戦略のページ）](https://quantpedia.com/strategies/residual-momentum-factor)
- 同じ戦略の期間は1926〜2009年、年率9.18%（指標値） — [Quantpedia Screener](https://quantpedia.com/Screener/Details/136)
- QuantConnect 上の Quantpedia の再現（NYSE・AMEX・NASDAQ、1ドル超、等ウェイト、上位・下位10%の買いと空売り）は成績が弱く、シャープが負、下落は約54% — [QuantConnect の再現](https://www.quantconnect.com/terminal/quantpediaBacktestResult/embedded_backtest_8ba835610e9771c32c3d3598787100be.html)（検索の要約で確認）
- Ehsani & Linnainmaa (2022) は、残差モメンタムの利益は銘柄固有のモメンタムだけでなく「省かれたファクターのモメンタム」と低ベータの効果が混ざったものだと反論 — [AEA 2023](https://www.aeaweb.org/conference/2023/program/paper/8Ah8THYY)（検索の要約で確認、本文は未読）
- Hanauer & Windmueller "Enhanced Momentum Strategies" (2019, SSRN 3437919)。米国1930〜2017年・48か国1991〜2017年で、固有モメンタム・一定の値動きへの調整・動的な調整の3つはどれも、米国でシャープとt値をおよそ2倍にした。最大下落を一番減らしたのは固有モメンタムで、海外では固有モメンタムの改善が値動きの調整の2倍超。1月（普通のモメンタムが負になる月）でも一番良い。3つとも売買の回転は普通のモメンタムより多いが、損益分岐の手数料は高い — [Quantpedia 2019-11-12](https://quantpedia.com/three-methods-to-fix-momentum-crashes/)
- Baltussen, Dom, van Vliet, Vidojevic（CFA Institute Enterprising Investor、2025-12-17。元は "Momentum factor investing: Evidence and evolution"、Journal of Portfolio Management 2026 予定）: 米国株の単純な価格モメンタム（買いと空売り、1866〜2024年、手数料前）は年率約8〜9%だが、最大下落は−88%に達した。作り方を変えた4,000通り超はすべてシャープが正で、中央値0.61（0.38〜0.94）。価格モメンタムと別の10個の信号（売上・利益、残差、52週高値、業種・ネットワーク、ファクターのモメンタム）を等しく混ぜた形（1927年〜）は、平均リターン・t値・下落のどれも価格モメンタムより良い（数字は図だけ）。銘柄と全体の両方で値動きの大きさに合わせて量を調整した形（RM_MOM）は、年率約18%、値動きは同程度、下落はほぼ半分 — [CFA Institute 2025-12-17](https://rpc.cfainstitute.org/blogs/enterprising-investor/2025/momentum-investing-a-stronger-more-resilient-framework-for-long-term-allocators)

**52週高値への近さ**
- George & Hwang (2004): 52週高値への近さは、過去のリターン（モメンタム）だけより将来のリターンをよく予測し、過去のリターンが極端かどうかに関係なく効く。長期で反転しない。理由は、良いニュースで52週高値に近づいた株を投資家がそれ以上買い上がるのをためらうこと（反応の遅れ）。対象は1963〜2001年の NYSE・AMEX・Nasdaq の全銘柄 — [Alpha Architect 2014-11-11](https://alphaarchitect.com/the-secret-to-momentum-is-the-52-week-high/)
- George, Hwang, Li (2018): 52週高値に一番近く、資産の伸びが一番小さい組は、平均で月0.81%の超過リターン — [Alpha Architect 2018-06-14](https://alphaarchitect.com/2018/06/14/52-week-high-q-factor-investment-model/)
- Alpha Architect は著書 *Quantitative Momentum* で、52週高値は使えるモメンタムの作り方の1つだが、自分たちは総リターンのモメンタムを好むとした — [Alpha Architect 2014-11-11](https://alphaarchitect.com/the-secret-to-momentum-is-the-52-week-high/)
- 反対の実務家の検証: 52週高値への近さで上位を選ぶと市場に年2.2%負けた — [The Chartist "Testing momentum with 52 week high"](https://www.thechartist.com.au/testing-momentum-with-52-week-high/)（検索の要約で確認、本文は未読）。Quantpedia も「リターン・リスクと相関を決めるには厳密なバックテストが要る」と注記 — [Quantpedia](https://quantpedia.com/strategies/52-weeks-high-effect-in-stocks)

**12〜7か月前の上昇（中期モメンタム）**
- Novy-Marx "Is Momentum Really Momentum?" (JFE 103(3), 2012): モメンタムは主に12〜7か月前の成績から来る — [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:103:y:2012:i:3:p:429-453)。12〜7か月は6〜2か月より強く、大型の時価加重で年約10%（1927〜2008年） — [CXO Advisory](https://www.cxoadvisory.com/momentum-investing/isolating-the-decisive-momentum-echo/)
- Goyal & Wahal "Is Momentum an Echo?" (JFQA) は米国での結果は確かめたが、12〜7か月の変数に疑問を出した — [Cambridge](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/is-momentum-an-echo/5E4B893AFD2F110B7347F8F483D28ED3)。Alpha Architect は、買いだけの投資家から見ると12-2と12-7はほぼ同じとした — [Alpha Architect 2016-09-01](https://alphaarchitect.com/when-academics-disagree-on-momentum-investing/)

**売上・利益のモメンタム**
- Novy-Marx "Fundamentally, Momentum is Fundamental Momentum" (NBER w20984, 2015): 利益のモメンタム（決算のサプライズ）が価格モメンタムの成績を説明し、価格モメンタムの時系列の成績は利益のモメンタムとの共分散で完全に説明される。決算のサプライズを入れると、過去のリターンは銘柄間の回帰で説明力を失う — [NBER](https://www.nber.org/papers/w20984)、[Alpha Architect 2016-01](https://alphaarchitect.com/2016/01/is-price-momentum-a-brother-from-another-mother/)
- Chen, Chen, Hsin, Lee "Does Revenue Momentum Drive or Ride Earnings or Price Momentum?" (Journal of Banking & Finance 38, 2014): 売上のサプライズ・利益のサプライズ・過去のリターンはそれぞれ互いに説明し切れないモメンタムを生む。3つを合わせた戦略は月約1.44%、売上と利益のサプライズで価格モメンタムの約19%を説明（要旨と検索の要約、本文は未読） — [EconPapers](https://econpapers.repec.org/RePEc:eee:jbfina:v:38:y:2014:i:c:p:166-185)
- Verdad の成長の続き方の研究（2022年10月の更新）を紹介した記事: 市場は会社が平均以上の利益の伸びを続ける力を高く見積もりすぎる — [Morningstar](https://www.morningstar.com/markets/what-stock-analysts-investors-are-getting-wrong-about-market)（二次情報）

**モメンタムの崩れ（momentum crash）への対策**
- Daniel & Moskowitz "Momentum Crashes" (JFE 122(2), 2016): 崩れは市場が下げて値動きが大きい「パニック」の時期の、市場の反発と同時に起きる。弱気相場でモメンタムの組（勝ち組買い・負け組売り）の上昇局面のベータは−1.51、下落局面は−0.70で、売ったコールのようにふるまう。この非対称は主に過去の負け組（空売り側）から来る。崩れの合図として、過去2年の市場リターンが負（弱気相場）などを提案 — [NBER](https://www.nber.org/papers/w20439)
- Han, Zhou, Zhu "Taming Momentum Crashes: A Simple Stop-Loss Strategy"（2016-09 版）: 6か月の上昇で上位・下位10%を作り、1か月持つ。持っている月の中で、勝ち組が作った時の値段から閾値だけ下げたら売る。1926〜2013年、等ウェイト、手数料前で、普通のモメンタムは月平均0.99%・シャープ0.17・最悪の月−49.8%。10%の損切りはシャープ0.50・最悪の月−15.4%、15%は月平均1.93%・シャープ0.40・最悪−17.4%、20%はシャープ0.32・最悪−16.79%。CXOは手数料（損切りの時は流動性が低い）、空売り、当てはめすぎを注意 — [CXO Advisory 2016-10-13](https://www.cxoadvisory.com/technical-trading/stop-losses-to-avoid-stock-momentum-crashes/)
- Goulding, Harvey, Mazzoleni "Momentum Turning Points" (JFE 149(3), 2023): 遅い（12か月）と速い（1か月）の時系列モメンタムで市場を強気・調整・弱気・反発の4つに分ける。2つが食い違う時は転換点の可能性が高い。中間の速さの混ぜ方は、遅い・速いのシャープの平均より高い — [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:149:y:2023:i:3:p:378-406)、[Alpha Architect](https://alphaarchitect.com/momentum-trends/)

**MAX効果（宝くじ株）**
- Bali, Cakici, Whitelaw "Maxing Out: Stocks as Lotteries and the Cross-Section of Expected Returns" (JFE 2011): 過去1か月の1日の最大リターン（MAX）と将来のリターンは負の関係。MAXが一番低い10%と一番高い10%の差は、生でもリスク調整後でも月1%超 — [NBER w14804](https://nber.org/papers/w14804)
- MAXが一番低い10%を買い持ち（VIXで量を調整）する QuantConnect の版は、1998年からシャープ0.57（SPYは0.335） — [QuantConnect](https://www.quantconnect.com/research/20886/the-max-effect-with-vix-based-leverage-scaling/)
- 2021年の論文は、大きく上げた日の後の不振は「宝くじ株」かどうかに関係ない一般的な現象で、過剰反応で説明できるとした — [論文PDF](https://cfr.ivo-welch.info/published/papers/gorman2021could.pdf)（検索の要約で確認、本文は未読）

**季節性**
- Sias (2007) の要約: 1月を除くと、米国株のモメンタムは四半期末の月に月310bp、そのほかの月は59bp。1月は過去の負け組が勝ち組を上回りやすい。原因は機関投資家の決算の見栄え（window dressing）と節税の売り。Alpha Architect は自社ファンドの入れ替えの月をこれに合わせている — [Alpha Architect 2015-11-30](https://alphaarchitect.com/2015/11/momentum-seasonality/)
- 反対意見: ファクターの季節性は銘柄ごとの季節性の表れで、独立したリスク・ファクターではない — [Alpha Architect（Seasonality のカテゴリ）](https://alphaarchitect.com/category/architect-academic-insights/factor-investing/seasonality/)

**このリポジトリで試した近い形（比べる相手）**
- 恩株ツールで値動きの大きさで金額を減らす形（ボラティリティ・スケーリング）、新分析ツールでATRで金額を変える形は、どちらも良くならなかった（依頼文の「すでに試した案」）。
- 恩株ツールの売上の条件は、≧10%が一番良く、≧20%はほぼ同じ、≧30%や売上の加速（+10ポイント以上）は少し悪い。売上の条件なしより≧10%の方が良い — `恩株ツール/バックテスト結果/買い方・売り方・現金の探索.md`
- 新分析ツールの同じ日の候補の順番は、「50日線の傾きの小さい順」がランダムに負け、「RSの高い順」だけが両方の監視銘柄・乱数2組・両方の期間で上回った（2026-10-17 採用） — `新分析ツール/現状まとめ.md`

### Inferences
- 研究のほとんどは「上位10%を買い、下位10%を空売り」の分散した形で、崩れの大きな原因は空売り側の負け組の急騰（Daniel & Moskowitz）。買いだけの2つのツールでは、崩れの仕組みが違い、研究の「下落が半分」はそのまま当てはまらない。
- 恩株ツールは2015年以降の売買が約16回しかない。合図を減らす条件（残差で絞る・資産の伸びで絞る）は、1回の大当たりが入るか外れるかで結果が決まり、確かめが難しい。恩株ツールで試すなら、合図を減らさない「同じ日の順番」や「手じまい」の変更の方が判定しやすい。
- 新分析ツールは合図が多い（2015年〜で8,353件、`新分析ツール/バックテスト結果/直した数え方_2026-10-17/買う時刻の比較.md`）ので、候補の順番や条件の変更を統計的に確かめやすい。研究の「並べ方の改善」（残差・52週高値・12-7・売上）は、新分析ツールの「同じ日の候補の順番」に当てはめるのが一番素直。ただしRSの順番は既にランダムに勝っており、改善の余地は小さいかもしれない。
- 値動きでの量の調整は、研究では一番強い改善の1つだが、両ツールで試して良くならなかった。研究の効果は分散したポートフォリオ全体の値動きの調整から来ており、1銘柄の値動きで金額を変えるのとは別物（推論）。

### Gaps
- Blitz, Huij, Martens (2011)、Hanauer & Windmueller (2019)、CFA 2025 の EW_ALL の、表の正確な数字（年率・最大下落）は本文・図でしか出ておらず確認できなかった。
- 52週高値への近さの「市場に年2.2%負けた」検証（The Chartist）は本文を読めていない。期間・対象・入れ替えの頻度は不明。
- AQR・Research Affiliates・Two Centuries Investments（Samonov）の、2024〜2026年の個別株モメンタムの改善の記事は見つからなかった。Samonov の研究は "Two Centuries of Price-Return Momentum"（FAJ 2016、12〜2か月の上昇・1か月保有）が中心で、ツールに当てはめる具体的な数字はなかった — [CFA Institute](https://rpc.cfainstitute.org/research/financial-analysts-journal/2016/two-centuries-of-price-return-momentum)
- Verdad の「売上の伸びは上位4分の1でやや続く」という記述は、どの記事の記述か確かめられなかった。

## 問2: 極端な勝ち組（6か月で+100%など）を買った後の継続・反転と、その後の手じまい（時間・トレーリング・利益確定）の最適化

### Takeaway
「すでに2倍になった株を買う・持つ」ことの平均の成績は、研究では良くない（2倍の後に買うと4年で市場比−28%、速く2倍になったものほど悪い。大きな倍率に達した後の異常リターンはほぼない）。一方、少数の売買が利益の大半を生む（全売買の7%未満）という強い偏りもあり、勝ち組を長く持つと平均の利益が増える。極端な勝ち組は決算の前に上げ、決算の直後の5日間に下げる傾向がある。手じまいは、値動きの大きさ（ATR）に合わせた追跡の損切りが実務家の研究で使われている。

### Cited Findings
- Foerster "Double then Nothing: Why Stock Investments Relying on Simple Heuristics May Disappoint" (Review of Behavioral Finance 3(2), 2011): 株価が2倍になった後に買うと、4年で市場比−28%と予測できる失望になる。速く2倍になった銘柄ほど悪い。2倍株を避ける投資家はほぼ市場並み — [EconPapers](https://econpapers.repec.org/RePEc:eme:rbfpps:v:3:y:2011:i:2:p:115-140)、[CORE（作業論文版）](https://core.ac.uk/download/357242642.pdf)（要旨と検索の要約で確認、本文は取得できなかった）
- Bessembinder "Long-Run Stock Market Returns: Probabilities of Big Gains and Post-Event Returns"（2021、旧題 "Stock Market Winners: Conditional Probabilities, Elapsed Times, and Post-Event Returns"）: 1973〜2020年の25,775銘柄で、ある倍率に達した銘柄を買う戦略に、その後の数か月の異常リターンはほぼない — [Evidence Investor（Swedroe の要約）](https://www.evidenceinvestor.com/?p=20119)
- George & Hwang (2004): 52週高値への近さで予測したリターンは長期で反転しない（過去のリターンのモメンタムとは違う） — [Alpha Architect](https://alphaarchitect.com/the-secret-to-momentum-is-the-52-week-high/)
- Lee & Swaminathan "Price Momentum and Trading Volume" (JF 55(5), 2000): 価格モメンタムは続く5年で反転し、出来高の多い勝ち組・負け組は出来高の少ないものより早く反転する。出来高の少ない勝ち組が出来高の多い勝ち組を有意に上回るまで12か月以上かかる — [EconPapers](https://econpapers.repec.org/RePEc:bla:jfinan:v:55:y:2000:i:5:p:2017-2069)。欧州の追試ではモメンタムが有意なのは出来高の少ない銘柄だけ — [Lopes 2018](https://run.unl.pt/bitstream/10362/49540/1/Lopes_2018.pdf)。2021年の "Momentum life cycle, revisited"（JBF）はこの説を、2つの既知の効果の掛け合わせによる見かけのものとした — [NCU](https://scholars.ncu.edu.tw/en/publications/momentum-life-cycle-revisited/)
- Gutierrez & Kelley（週次モメンタムの作業論文）: 極端な1週間のリターンの後、短い反転の後に同じ向きの動きが52週続き、1年の累計のモメンタムの利益は3%超 — [Tulane の PDF](https://breesefine7110.tulane.edu/wp-content/uploads/sites/16/2015/10/Weekly-Momentum-Kelly-and-Gutierrez.pdf)（検索の要約で確認）
- Aboody, Lehavy, Trueman "Limited attention and the earnings announcement returns of past stock market winners" (Review of Accounting Studies 15(2), 2010): 過去12か月のリターンが上位1%の銘柄は、決算の4日前〜当日に市場比+1.58%、翌日〜5日目に−1.86%。個人投資家の限られた注意が一因。データは1971年〜2005年第3四半期 — [IDEAS](https://ideas.repec.org/a/spr/reaccs/v15y2010i2d10.1007_s11142-009-9104-9.html)、[Alpha Architect 2013-04](https://alphaarchitect.com/2013/04/go-long-make-money-go-short-make-money-all-good/)（検索の要約で確認）
- Zarattini, Pagani, Wilcox "Does Trend-Following Still Work on Stocks?"（Concretum Group、2025-01-07、SSRN 5084316。Wilcox & Crittenden 2005 の追試）: 1950〜2024年10月の生存バイアスのない流動性のある米国株で、66,000回超の買いだけの売買。上場来高値の引けで買い（株価10ドル超、42日平均売買代金100万ドル超）、損切りは「上場来高値 ×（1 − 10 × ATR(42) ÷ 終値）」を毎日計算し上げるだけで下げない。引けで割ったら翌日の寄り付きで売る。利益の大半は全売買の7%未満から。勝率43.90%、勝ちの平均+1.90R、負けの平均−0.70R。勝ちの平均保有は370日、2年持った売買は約2R、1年未満は1R未満に集まる。8%（5,497回）は最初のリスクを超えて負けた（多くは悪材料の夜間の窓）。発表後（2005〜2024年）も平均の利益は少し下がったが維持 — [Concretum](https://concretumgroup.com/does-trend-following-still-work-on-stocks/)、[論文PDF](https://concretumgroup.com/wp-content/uploads/2026/02/Does-Trend-Following-Still-Work-on-Stocks.pdf)
- 同じ論文の組み合わせ（値動きで量を決めて分散、1991〜2024年、手数料前）: 年率15.02%、値動き14.93%、シャープ0.85、最大下落31.75%、アルファ年6.19%（市場は年率11.18%、シャープ0.54、最大下落54.68%）。手数料・滑り・金利を入れると、運用額10万ドルで年率2.45%・最大下落39.79%、100万ドルで9.01%、500万ドルで12.13%、1,000万ドルで12.53% — [論文PDF](https://concretumgroup.com/wp-content/uploads/2026/02/Does-Trend-Following-Still-Work-on-Stocks.pdf)
- Han, Zhou, Zhu の月ごとの損切り（10%で最悪の月−49.8%→−15.4%） — [CXO Advisory](https://www.cxoadvisory.com/technical-trading/stop-losses-to-avoid-stock-momentum-crashes/)

**このリポジトリの記録（比べる相手）**
- 恩株ツールで「2倍で全部売る」（②）は、4つの期間のうち3つで年率が今のルール（③、恩株を残す）より高いが、最大下落率は大きい（例: 2021年〜 62.5%（38%）→69.2%（41%）、2019年〜NVDAを除く 53.4%（36%）→59.4%（43%）） — `恩株ツール/次の改善の議題.md`
- 恩株ツールの売るまでの期間は、126〜252取引日がほぼ同じで、63取引日はやや悪い — `恩株ツール/バックテスト結果/買い方・売り方・現金の探索.md`
- 恩株の出口（52週高値から−25〜−50%、200日線割れ）、+30〜+75%の後に損切りを買値へ、+50%の後に50日線割れで売る、売った後の買い戻しは、試して見送り（依頼文の「すでに試した案」）。

### Inferences
- 研究の平均の姿（2倍の後は平均で市場並みかそれ以下、速い2倍ほど悪い）は、恩株ツールが「2倍で一部を売り元本を回収する」形をとっていることと合う。また「2倍で全部売る」が年率で上回った自前の結果とも同じ向き。恩株（44.3%）が平均で得をしているかは、研究からは疑わしい。
- 一方で、Zarattini らの結果（利益は少数の長い保有から、2年持つと約2R）は、恩株のような「長く持つ少数の当たり」が全体の利益を作ることも示す。2つを両立させるのは、一律の出口ではなく、銘柄の値動きに合わせて「崩れたら売る」形（ATRの追跡）である（推論）。ただし一律の出口（52週高値から−25〜−50%）は試して良くならなかったので、期待は控えめにする。
- 恩株ツールの合図（6か月で+100%）はほぼ「過去12か月の上昇の上位1%」に入るので（推論）、Aboody ほかの「決算の直後の5日間に−1.86%」がそのまま当てはまる可能性がある。合図はしばしば決算の窓上げの直後に出るので、決算直後の合図だけ数日遅らせる形は試す価値がある。
- 189日の期限は、Zarattini らの「勝ちの平均保有370日」より短いが、恩株ツールでは126〜252日がほぼ同じだったので、期限の長さを変える余地は小さい。
- 研究は分散したポートフォリオか、多数の売買の平均。恩株ツールは1銘柄・年数回なので、1回の売買の結果は平均から大きくぶれる。

### Gaps
- 「S&P500の銘柄で、6か月で+100%・52週高値・売上+10%以上」という恩株ツールに近い条件で、その後の継続・反転を調べた研究は見つからなかった。Foerster (2011) の対象・期間・2倍の数え方（何か月で2倍か）は本文が取れず不明。
- Reinganum (1988) "The Anatomy of a Stock Market Winner"（1970〜83年に1年で2倍以上になった222社の共通点）は本文を読めなかった — [CFA Institute](https://rpc.cfainstitute.org/research/financial-analysts-journal/1988/the-anatomy-of-a-stock-market-winner)
- 利益確定の割合（例: 2倍で半分売る）そのものを最適化した研究・ブログの数字は見つからなかった。
- 検索の要約に「Trueman ほか (2003) は決算の翌週に売るのを避けるとモメンタム戦略が改善すると示唆」という記述があったが、Aboody ほか (2010) の「決算の翌日〜5日目は−1.86%」と向きが合わず、元の文を確かめられなかったので使わない。

## 問3: 短期の逆張り（RSI(2)・急落の底・押し目）やブレイクアウトの改善（決算、寄り付きと引け、夜間と日中、保有日数、合図の組み合わせ、業種の集中）

### Takeaway
短期の逆張りは「業種全体の下げ」「ニュース（ファンダメンタル）のある下げ」「出来高の多い下げ」では効きにくく、「業種の中で1銘柄だけの下げ」「ニュースのない下げ」「出来高の少ない下げ」でよく効く、という研究が複数ある。決算の直前の週の急落は決算後に強く戻る。モメンタムの利益はほぼすべて夜間（引け→翌朝）に生じるので、順張りは合図の日の引けで買う方が理屈に合う。新分析ツールの自前の検証は、決算をまたいだ売買の方が成績が良いこと、急落の底は翌日の寄り付きで買う方が翌日の引けより良いことを示しており、研究と同じ向き。

### Cited Findings
- Da, Liu, Schaumburg "A Closer Look at the Short-Term Return Reversal" (Management Science 60(3), 2014): ファンダメンタル（キャッシュフローのニュース）で説明できない値動きの方が短期で反転しやすい。アナリスト予想の修正でニュースを測ると、強化した反転戦略のリスク調整後のリターンは普通の反転の4倍。買い側の反転の利益は流動性のショックから、売り側は投資家心理から来る — [EconPapers](https://econpapers.repec.org/RePEc:inm:ormnsc:v:60:y:2014:i:3:p:658-674)
- 同じ著者の前の版（NY Fed Staff Report 513、2011）: 普通の反転の利益は「業種をまたぐモメンタム」「業種の中の期待リターンの差」などに分けられ、残差の部分だけを取る単純な反転戦略は、1982〜2009年でリスク調整後に普通の反転の3倍 — [NY Fed](https://www.newyorkfed.org/research/staff_reports/sr513.html)。業種の中では短期の反転、業種の間ではモメンタム — [NUS の論文での引用](https://web2-bschool.nus.edu.sg/wp-content/uploads/media_rp/publications/BwXb81392625636.pdf)（検索の要約）
- Medhat & Schmeling "Short-term Momentum" (Review of Financial Studies 35(3), 2022): 先月のリターンは、回転率の低い銘柄では反転、高い銘柄では継続する — [EconPapers](https://econpapers.repec.org/RePEc:oup:rfinst:v:35:y:2022:i:3:p:1480-1526.)。米国と22か国で、回転率の低い銘柄の反転は年約17%、高い銘柄の継続は年約16% — [Bayes（旧Cass）の要約 2018](https://www.bayes.citystgeorges.ac.uk/faculties-and-research/research/bayes-knowledge/2018/november/short-term-momentum-award-winning-research-paper)。短期モメンタムは普通のモメンタムと同じくらいの利益と持続性があり、手数料後も残り、大型で流動性の高い銘柄で一番強い — [City Research Online](https://openaccess.city.ac.uk/id/eprint/31278/)。普通のモメンタムより崩れの危険がずっと小さい — [Alpha Architect](https://alphaarchitect.com/short-term-momentum/)
- Lehmann (1990) の要約: 前の週の勝ち組は次の週に平均0.35〜0.55%下げる — [Alpha Architect 2015-01-14](https://alphaarchitect.com/quantitative-momentum-research-short-term-return-reversal/)（実務家ブログの要約）
- Jansen & Nikiforov "Fear and Greed: a Returns-Based Trading Strategy around Earnings Announcements" (2016): 1971年後半〜2012年の2ドル以上の米国株。決算前の週に規模別の平均より−10%以上下げた銘柄（全体の3.9%）を決算日〜翌日に買うと、手数料前で+1.49%。+10%以上上げた銘柄の空売りは+1.20%。決算の時の反転は決算でない日の後の反転より約60%大きい。42年のうち40年で利益。2000年以降、往復0.70%の手数料込みで1回+0.76%。基準を−15%にすると買いは+2.26% — [CXO Advisory 2016-10-07](https://cxoadvisory.com/animal-spirits/stock-return-reversals-triggered-by-earnings-announcements)
- 決算の時期の短期の反転は、決算でない時期の6倍という研究がある — [Quantpedia "Reversal During Earnings-Announcements"](https://quantpedia.com/strategies/reversal-during-earnings-announcements)
- 簡単な短期の平均回帰戦略から決算の時期を除くと、リターンは半分になったがシャープはほぼ同じ（決算の後の反転は正だが値動きが大きい） — [Quantopian の議論のアーカイブ](https://quantopian-archive.netlify.app/forum/threads/enhancing-short-term-mean-reversion-strategies-1)（掲示板のバックテスト）
- 決算の月のプレミアム: 米国株は決算の月の方が決算でない月より高いリターンを得て、世界でも同じ（Barber, De George, Lehavy, Trueman）。売買の回転が多く、取りに行く費用は高い — [Alpha Architect 2016-09-28](https://alphaarchitect.com/2016/09/28/introducing-the-global-earnings-announcement-premium/)。Frazzini & Lamont は個人投資家の買いと結びつけた — [AQR](https://www.aqr.com/Insights/Research/Working-Paper/The-Earnings-Announcement-Premium-and-Trading-Volume)
- Lou, Polk, Skouras "A Tug of War: Overnight Versus Intraday Expected Returns" (JFE 134, 2019, 192–213): モメンタム戦略の超過リターンの100%が夜間に生じ、日中の平均は経済的にも統計的にも意味がない。機関投資家は日中にモメンタムと逆向きに売買する。夜間と日中は綱引きのように反転し合う。取引コストを入れると夜間・日中の差を取りに行く戦略の利益は小さくなる — [LSE PDF](https://personal.lse.ac.uk/polk/research/TugOfWar.pdf)。夜間の3ファクター・アルファ0.95%、日中0.11%（有意でない） — [Alpha Architect 2015-02](https://alphaarchitect.com/2015/02/overnight-momentum-vs-intraday-momentum/)
- Quantified Strategies の RSI の記事は、S&P500指数・SPYの検証が中心: RSIの下げ（2026-05）は244回・1回平均+0.7%・勝率81% — [Quantified Strategies](https://quantifiedstrategies.substack.com/p/rsi-drop-trading-strategy)、RSIの押し目（2026-07、SPY）は184回・勝率78%・年率3.9% — [Quantified Strategies](https://quantifiedstrategies.substack.com/p/rsi-pullback-strategy)。個別株（まずNASDAQ100、次にS&P500）でもRSIの戦略が効くと書いた記事があるが、回数・勝率・年率は検索の要約に出ておらず、どの記事かも特定できなかった（Quantified Strategies の substack の検索結果の要約による）
- 第三者の RSI(2) の検証（S&P500指数、2016-10〜2026-10）: 73回・勝率71.2%・勝ちの平均+1.22%・負けの平均−2.10%、年率1.7%（買い持ちは13.5%） — [Backtrex](https://backtrex.com/en/backtests/connors-rsi-2-sp-500)
- Price Action Lab（Michael Harris）: 平均回帰は弱気相場で踏み上げの反発のため良く、モメンタムは強気相場に向く、とする切り替え戦略（SPY・QQQ・TLT・GLD のETFが対象） — [Price Action Lab](https://priceactionlab.com/Blog/?p=57616)

**このリポジトリの記録（比べる相手）**
- 新分析ツールで、決算をまたいだ売買は875件・勝率61%・1回平均+2.58%、またがなかった売買は2,374件・65%・+1.28%（15%以上の損の割合はどちらも12%）。「決算の5営業日前までに入る合図は買わない」は乱数3組のうち2組で両方の期間を上回り、今のルールは「決算の5・3営業日前からは買わない」。保有中に決算の前日に売る形は年率が大きく下がった — `新分析ツール/バックテスト結果/決算をまたぐかどうか.md`、`新分析ツール/バックテスト結果/底の見分け方_2026-11-06/見落としの点検.md`
- 買う時刻: 翌日の寄り付き（今）と翌日の引けで、急落の底の1回平均は1.67%と0.73%、全体の年率は11.8%と10.9%（最大下落率は42.1%と38.9%）。合図の日の引けで買う形は試していない — `新分析ツール/バックテスト結果/直した数え方_2026-10-17/買う時刻の比較.md`
- 急落の底は「合図の日の終値の2%下に指値を置き、3取引日待つ。途中で終値が5日線を上回ったら取り消す」（2026-11-03 採用） — `新分析ツール/現状まとめ.md`
- 「E1 出来高の少ない押しの後の大陽線」などローソク足と出来高の5つの形は、仕掛けとして試して大きくは良くならなかった — `新分析ツール/バックテスト結果/ローソク足と出来高.md`、`新分析ツール/バックテスト結果/点検_2026-10-17_全バックテストの計算し直し.md`

### Inferences
- 新分析ツールの急落の底（5日で−15%以上・RSI(2)≦10）は、研究から見ると「どんな下げか」で成績が分かれるはず。半導体・AIの87銘柄は業種全体で一緒に下げることが多いので、「SOX（業種）との差の下げ」「出来高の少ない下げ」「決算・ニュースのない下げ」で分けると差が出る可能性がある。どれも日足・出来高・決算日・ニュースの見出しで計算できる。
- 決算については、研究と自前の結果が同じ向き（決算をまたぐと良い、決算前の過剰な動きは決算後に反転する）。今の「決算の5・3営業日前からは買わない」は全ルール一律なので、急落の底だけは決算前の週の急落をむしろ買う、という例外が研究から出てくる。
- 夜間にモメンタムの利益が出るという研究と、新分析ツールで「翌日の寄り付きの方が翌日の引けより良い」という結果は同じ向き。順張りでは、合図の日の引けで買えばさらに1晩分を取れる可能性がある。逆に急落の底は、夜間に反転が出るなら指値（2%下）で待つ形が夜間の反発を逃している可能性もあるが、指値の形は検証で採用済み。
- RSI(2) の指数の検証で年率が買い持ちに大きく負けるのは、市場にいる時間が短いため。新分析ツールが待っている現金をQQQに置いているのは、この弱点を補う形になっている。
- 保有日数の上限、複数の合図の組み合わせ方、業種の集中の抑え方について、ブログの具体的な数字は見つからなかった（Gaps）。業種の集中は、自前で「同じ業種は2銘柄まで」を採用済み（2015年〜 年率12.9%→14.0%、`新分析ツール/現状まとめ.md`）。

### Gaps
- Robot Wealth の個別株の短期逆張り・夜間の窓の記事は見つからなかった。
- Quantified Strategies の個別株（S&P500・NASDAQ100）のRSI・急落・ブレイクアウト（ドンチャン、2026-08）の数字は有料部分で読めなかった — [Quantified Strategies（ドンチャン）](https://quantifiedstrategies.substack.com/p/donchian-breakout-strategy)
- 急落の底の手じまい（5日線の上で売る、前日の高値の上で売る、保有日数の上限）を個別株で比べたブログの数字は見つからなかった。
- 短期の反転が夜間と日中のどちらで起きるか（Lou ほかの論文の、反転についての分解）は確かめられなかった。
- Concretum の日中のモメンタム（SPY）や日中の戦略は、日中のデータがないので対象外とした。

## 問4: 戦略の組み合わせ・資金の配分（複数ルールへの配分、待っている現金、トレンドフォローとの組み合わせ）で、全体の年率と最大下落率を同時に改善した例

### Takeaway
年率と最大下落の両方が良くなった例として記録があるのは、相関の低い戦略どうしをリスクに合わせて混ぜた場合（同じリスク寄与で年+0.5%超・下落が大きく減る、最大分散で年+約1%・リターン÷下落が約2倍）と、業種ごとのトレンドフォロー（年18.5%対市場9.7%、シャープ1.46）。このリポジトリでも、恩株ツールと新分析ツールを組み合わせると、新分析ツールだけより4期間すべてで年率が高く、3期間で最大下落率が小さかった。Return Stacked（株＋マネージド・フューチャーズ）や Allocate Smartly の具体的な数字は見つからなかった。

### Cited Findings
- Quantpedia "How to Combine Different Momentum Strategies"（2021-11-15）: 米国株の5つのモメンタム戦略（普通のモメンタム、残差モメンタム、高値を買うトレンドフォロー、重ねたモメンタム、似た銘柄の短期モメンタム）を混ぜた。等分（20%ずつ）に比べ、値動きの目標化は少しリターンが下がるが曲線が滑らか、同じリスク寄与は年+0.5%超で下落が大きく減る、最大分散は年+約1%で下落と値動きが減り、リターン÷下落がほぼ2倍、平均分散の最適化は標本外でもリターン÷下落を改善、階層クラスタリングが一番シャープが高い（正確な数字は図表だけ） — [Quantpedia](https://quantpedia.com/how-to-combine-different-momentum-strategies/)
- CFA 2025: 価格モメンタムと10個の別の信号を等しく混ぜると、平均リターン・t値・下落のどれも良くなる。値動きで量を調整した形は年率約18%で下落がほぼ半分 — [CFA Institute 2025-12-17](https://rpc.cfainstitute.org/blogs/enterprising-investor/2025/momentum-investing-a-stronger-more-resilient-framework-for-long-term-allocators)
- Zarattini & Antonacci "A Century of Profitable Industry Trends"（Concretum、2024-06-07、SSRN 4857230）: 48業種の買いだけのトレンドフォロー（1926〜2024年）で年平均18.5%（米国株市場は9.7%）、シャープ1.46。31の業種ETFの20年でも確認 — [Concretum](https://concretumgroup.com/tag/trend-following/)、[SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4857230)
- Newfound Research: ファクター指数の「入れ替えの日の運（rebalance timing luck）」はしばしば年100bpを超え、速い信号（モメンタム）と集中したポートフォリオほど大きい。対策は少しずつ頻繁に入れ替える分割（tranching）で、分割の損益の形は「戦略的な入れ替え＋モメンタム」に近い — [Newfound Research](https://blog.thinknewfound.com/tag/rebalance-timing-luck/)
- Zarattini ほか (2025): 同じトレンドフォローでも、運用額10万ドルでは手数料・滑りで年率15.02%→2.45%に落ちる。売買の回転を抑える仕組み（Turnover Control）で小さめの口座でも成り立つとした — [論文PDF](https://concretumgroup.com/wp-content/uploads/2026/02/Does-Trend-Following-Still-Work-on-Stocks.pdf)
- マネージド・フューチャーズは株・債券との相関が低く、分散の役に立つが、株の下げを確実に打ち消すかはデータの数（10回程度の下げ）が少なく確かでない — [Newfound Research（managed futures のタグ）](https://blog.thinknewfound.com/tag/managed-futures)
- Price Action Lab のモメンタムと平均回帰の切り替え（SPY・QQQ・TLT・GLD）は、2026年6月時点で年初から約+9.7%（ETFが対象） — [Price Action Lab](https://priceactionlab.substack.com/p/systematic-tradingjune-2026-update)

**このリポジトリの記録（比べる相手）**
- 資金18,000ドル・新分析ツールと組み合わせ・倍増用に25%をQQQ、税引き後の年率（含み損込みの最大下落率）。今の採用ルール（③）: 2015〜2020年 30.9%（30%）、2021年〜 62.5%（38%）、2015年〜NVDAを除く 39.3%（37%）、2019年〜NVDAを除く 53.4%（36%）。新分析ツールだけ: 26.2%（26%）、52.6%（50%）、37.2%（52%）、48.0%（51%）。年率は4期間とも組み合わせが高く、最大下落率は3期間で組み合わせが小さい（2015〜2020年だけ30%対26%で大きい） — `恩株ツール/次の改善の議題.md`
- 待っている現金の置き場所（QQQ・XLK・SMH・TQQQ）、QQQの損切りは試した（依頼文の「すでに試した案」）。

### Inferences
- 2つのツールの組み合わせはすでに「年率も下落も良くなる」例になっている。次の一歩は、固定の割合（倍増用25%）を、リスク（日々の資産の変動）に合わせて決める形を確かめること。ただし恩株ツールは年数回の売買で、保有中だけ値動きが大きく、Quantpedia の研究（数百銘柄の戦略どうし）とは形が違う。
- 新分析ツールの4つのルールの間の配分（今はRSの高い順で枠を取り合い、急落の底・新高値V2は4件まで）も「戦略の組み合わせ」と見なせる。ルールごとの枠の上限をルールの値動きで決める形は研究の延長。
- 時期のずれの運が年100bpを超えうるという Newfound の結果は、16回ほどの売買の恩株ツールでは特に大きいはず。合図を確かめる日を1〜5日ずらした結果のばらつきを、前回の優先2（16回で判断する手順）に足すのがよい。
- 小さい口座ほど取引コストで成績が大きく落ちる（Zarattini ほか）。新分析ツールは12,000ドル・合図が多いので、片道0.1%より厳しいコスト（2倍ETFの滑りを含む）でも今のルールが勝つかを確かめる価値がある。

### Gaps
- Allocate Smartly の戦略の組み合わせの記事、Return Stacked（株＋トレンド）の実際のバックテストの数字は見つからなかった。待っている現金の置き場所に「株＋マネージド・フューチャーズ」を足す案は、使えるデータ（RSST などのETFは2023年から）が短く、検証もできない。
- Research Affiliates・AQR の、戦略の組み合わせで個別株のモメンタムを改善した2024〜2026年の記事は見つからなかった。

## （目的）ツールに当てはめられる案の一覧（30件）と、強い案（8件）

### Takeaway
30件のうち、証拠が強く、今のデータで検証でき、まだ試していないのは、(1) 急落の底を「業種との差の下げ」で絞る、(2) 急落の底を「出来高の少ない下げ」で絞る、(3) 決算前の週の急落を「決算前は買わない」の例外にする、(4) 合図の日の引けで買う、(5) 恩株・全体にATRの追跡の損切り、(6) 決算直後の恩株ツールの合図を数日遅らせる、(7) 新分析ツールの候補の順番を残差モメンタムか52週高値への近さに変える、(8) 順張りの候補を売上の伸びで並べる、の8件。NotebookLMへの質問はどれも要らない。どれもまだ「年率と最大下落率の両方が良くなる」とは確かめられていない。

### Cited Findings
各案の数字は、上の問1〜問4の Cited Findings の出典から取った（同じ出典を再掲）。「検証」は今のデータ（日足・SECの四半期売上・決算日・業種・ETF・FRED・ニュースの見出し）でできるか。「違い」はすでに試したものとの違い。

| 番号 | 案 | ツール | 主な出典（年） | 証拠の種類 | 検証 | すでに試したものとの関係 |
|---|---|---|---|---|---|---|
| 1 | 合図の日の引けで買う | 1 | Lou, Polk, Skouras (JFE 2019) | 学術論文 | できる | 「1日遅れ」は試した。早める形は未 |
| 2 | 残差の6か月の上昇で合図をふるう・並べる | 1 | Blitz ほか (2011)、Hanauer & Windmueller (2019) | 学術論文（再現は弱い） | できる | 未 |
| 3 | 1日の最大上昇（MAX）が大きい合図を後回し | 1 | Bali ほか (JFE 2011) | 学術論文 | できる | 前回の優先7（上がり方）に近い |
| 4 | 出来高の伸びが大きい勝ち組を後回し | 1 | Lee & Swaminathan (JF 2000) | 学術論文（反論あり） | できる（回転率は代用） | 未 |
| 5 | ATR(42)の10倍の追跡の損切り（恩株／全体） | 1（2も） | Zarattini, Pagani, Wilcox (2025) | 実務家の論文 | できる | 一律の幅・移動平均の出口は試した。ATRは未 |
| 6 | 月初の値段から−10%で売る（毎月基準を上げる） | 1 | Han, Zhou, Zhu (2016) | 学術論文 | できる | 買値からの早い損切りに近い |
| 7 | 決算の翌日〜5日目の合図は6日目まで待つ | 1 | Aboody, Lehavy, Trueman (2010) | 学術論文 | できる | 一律の遅らせ・押し目待ちは試した。決算に合わせた形は未 |
| 8 | 期限の売りが決算直前なら決算の日まで持つ | 1 | Aboody ほか (2010)＋自前 | 学術論文＋自前 | できる（当たる売買が少ない） | 未 |
| 9 | 52週高値＋資産の伸びが小さい銘柄を優先 | 1 | George, Hwang, Li (2018) | 学術論文 | 総資産を足せばできる | 未 |
| 10 | 2倍で売る割合を70・85%に上げる | 1 | Foerster (2011)、Bessembinder (2021) | 学術論文 | できる | 0%（全部売る）と44.3%は試した。間は未 |
| 11 | 速く2倍になった合図を後回し | 1 | Foerster (2011) | 学術論文 | できる | 前回の優先7と同じ（裏付けのみ） |
| 12 | 急落の底を業種・SOXとの差の下げで絞る | 2 | Da, Liu, Schaumburg (MS 2014) | 学術論文 | できる | 未（SOXで保有を売る形とは別） |
| 13 | 急落の底を出来高の少ない下げで絞る | 2 | Medhat & Schmeling (RFS 2022) | 学術論文 | できる | E1（大陽線の形）とは別 |
| 14 | 決算前の週の急落は「決算前は買わない」の例外 | 2 | Jansen & Nikiforov (2016) | 学術論文 | できる | 一律の形は試して採用。例外は未 |
| 15 | 決算で下げた急落を見送る | 2 | Da ほか (2014)、Quantopian | 学術論文＋掲示板 | できる | 未（14と向きがぶつかる） |
| 16 | 候補の順番を52週高値への近さに | 2 | George & Hwang (JF 2004) | 学術論文（反対の検証あり） | できる | RS・傾き・期待値の順は試した |
| 17 | 候補の順番を残差モメンタムに | 2 | Blitz ほか (2011) | 学術論文（再現は弱い） | できる | 未 |
| 18 | 候補の順番を12〜7か月前の上昇に | 2 | Novy-Marx (JFE 2012) | 学術論文（反論あり） | できる | 未 |
| 19 | 候補の順番を複数の強さの平均に | 2 | Baltussen ほか (CFA 2025) | 実務家の研究 | できる | 未 |
| 20 | 順張りの候補を売上の伸びで並べる・絞る | 2 | Novy-Marx (2015)、Chen ほか (JBF 2014) | 学術論文 | できる（テーマの外は一部欠け） | 新分析ツールでは未（恩株ツールでは売上≧10%が有効） |
| 21 | 順張りで1か月の回転が高い銘柄を優先 | 2 | Medhat & Schmeling (2022) | 学術論文 | できる | 1日の出来高2倍とは別 |
| 22 | 順張りでMAXが大きい銘柄を後回し | 2 | Bali ほか (2011) | 学術論文 | できる | 過熱の見送り・E5に近い |
| 23 | 順張りの3ルールを合図の日の引けで買う | 2 | Lou ほか (2019) | 学術論文 | できる | 翌日の引けは試した（悪い）。合図の日は未 |
| 24 | 業種のトレンドが上向きの銘柄だけ順張り | 2 | Zarattini & Antonacci (2024) | 実務家の論文 | できる | テーマの外には業種の強さを使用中 |
| 25 | 1月・四半期末で順張りと逆張りの優先を変える | 2 | Sias (2007) | 学術論文（古い・反論あり） | できる | 未（当てはめすぎの危険大） |
| 26 | 2年の市場の上昇が負の時は順張りを止める | 2 | Daniel & Moskowitz (JFE 2016) | 学術論文 | できる | 市場の判定104通りに近い |
| 27 | 市場の速い・遅いモメンタムの食い違いで新規を減らす | 2 | Goulding ほか (JFE 2023) | 学術論文 | できる | 市場の判定に近い |
| 28 | 2つのツール・4つのルールの資金をリスクで配分 | 1・2 | Quantpedia (2021) | ブログのバックテスト | できる | 固定25%は計算済み。リスクでの配分は未 |
| 29 | 小さい口座のコストを厳しめに入れて確かめる | 2 | Zarattini ほか (2025) | 実務家の論文 | できる | 確かめ方（ルールは変えない） |
| 30 | 合図を確かめる日をずらした運のばらつきを測る | 1・2 | Newfound Research | ブログの研究 | できる | 確かめ方（前回の優先2に足す） |

#### 案1（ツール1）合図の日の引けで買う
- ルール: 合図（6か月+100%・52週高値・売上+10%以上）を引けの直前（例: 15:45 ET）の値段で判定し、その日の引けの成行（MOC）で買う。今は翌日の寄り付き。
- 出典: Lou, Polk, Skouras "A Tug of War: Overnight Versus Intraday Expected Returns", JFE 134 (2019) 192–213 — [LSE PDF](https://personal.lse.ac.uk/polk/research/TugOfWar.pdf)、[Alpha Architect 2015-02](https://alphaarchitect.com/2015/02/overnight-momentum-vs-intraday-momentum/)
- 証拠: 学術論文（米国株、上位・下位10%の買いと空売り）
- 数字: モメンタムの超過リターンの100%が夜間。夜間の3ファクター・アルファ0.95%、日中0.11%（有意でない）。
- 検証: できる（日足で、終値で買ったことにする）。恩株ツールの1トレードの集計（調査4・6・8）はもともと合図の日の終値で買ったことにしていた（`恩株ツール/バックテスト結果/点検_2026-10-16_恩株ツールのバックテスト.md` の15番）ので、その台帳と翌日の寄り付きの台帳を並べればすぐ比べられる。実運用では日本時間5:45ごろ（米国の冬時間は6:45ごろ）に判定と注文が要り、Routineの時刻の変更が必要。引け直前の値段と終値の違い（52週高値の判定が変わる日）は日足では再現できない。
- 違い: 試したのは「1日遅れ（翌々日）で買う」。これは逆に1晩早める形。

#### 案2（ツール1）残差（市場・業種を除いた）6か月の上昇で合図をふるう・並べる
- ルール: 過去36か月の月次リターンをSPYと業種ETF（半導体ならSMHなど）で回帰し、直近6か月の残差の合計÷残差の標準偏差が正（または上位）の合図だけ買う。または同じ日の合図の順番に使う。
- 出典: Blitz, Huij, Martens (2011) — [Quantpedia](https://quantpedia.com/strategies/residual-momentum-factor)；Hanauer & Windmueller (2019) — [Quantpedia 2019-11-12](https://quantpedia.com/three-methods-to-fix-momentum-crashes/)；Baltussen ほか — [CFA 2025-12-17](https://rpc.cfainstitute.org/blogs/enterprising-investor/2025/momentum-investing-a-stronger-more-resilient-framework-for-long-term-allocators)
- 証拠: 学術論文。第三者の再現（QuantConnect）は弱く、Ehsani & Linnainmaa (2022) の反論あり。
- 数字: 1926〜2009年 年率9.18%、12-1か月版 シャープ0.34・最大下落−59.74%。リスク調整後の利益をおよそ2倍、固有モメンタムが最大下落を一番減らす。
- 検証: できる（業種ETFの長い日足がキャッシュになければ取って `~/.cache/stock_backtest/long/index/` に置く）。
- 違い: 試した売上・EPS・50日線の乖離・ブレッドスは、どれも市場・業種の動きを取り除いていない。
- 注意: 合図がさらに減り、16回が数回になるおそれ。恩株ツールの合図の多くはテーマ全体の上げに乗った銘柄（推論）。

#### 案3（ツール1）1日の最大上昇（MAX）が大きい合図を後回し・見送る
- ルール: 合図の日までの21取引日の1日の最大上昇（または上位5日の平均）が、例えば+20%以上なら見送る、または同じ日の順番を下げる。
- 出典: Bali, Cakici, Whitelaw (JFE 2011) — [NBER](https://nber.org/papers/w14804)；[QuantConnect](https://www.quantconnect.com/research/20886/the-max-effect-with-vix-based-leverage-scaling/)
- 証拠: 学術論文（2021年の論文は過剰反応による一般的な現象と再解釈）
- 数字: MAXの最低10%と最高10%の差は月1%超。低MAXの買い持ちは1998年〜シャープ0.57（SPY 0.335）。
- 検証: できる。
- 違い: 前回の優先7（上がり方の滑らかさ＝FIP）と同じ向き。MAXは「一番大きい1日」だけを見る別の測り方なので、優先7と同じ検証の中で並べて比べるのがよい。

#### 案4（ツール1）出来高の伸びが大きい勝ち組を後回し
- ルール: 6か月の平均出来高÷その前の1年の平均出来高が上位の合図を後回し・見送る。
- 出典: Lee & Swaminathan (JF 2000) — [EconPapers](https://econpapers.repec.org/RePEc:bla:jfinan:v:55:y:2000:i:5:p:2017-2069)；反論 (JBF 2021) — [NCU](https://scholars.ncu.edu.tw/en/publications/momentum-life-cycle-revisited/)
- 証拠: 学術論文（反論あり）
- 数字: 出来高の多い勝ち組は早く反転。出来高の少ない勝ち組が上回るまで12か月以上。
- 検証: できる（発行株数がないので、自分の過去の出来高との比で代用）。
- 違い: 未。ただし反転は年単位の話で、恩株ツールの保有（最長189日）とは時間が合わない。優先は低い。

#### 案5（ツール1、2の順張りにも）ATR(42)の10倍の追跡の損切り
- ルール: 毎日の引けで「買ってからの最高値（論文は上場来高値）×（1 − 10 × ATR(42) ÷ 終値）」を計算し、上げるだけで下げない。終値で割ったら翌日の寄り付きで売る。(a) 恩株（44.3%）だけに使う、(b) 2倍になる前の全体に使い、−30%の損切りと189日の期限を置き換える、の2通り。倍率は8・10・12倍で感度を見る。
- 出典: Zarattini, Pagani, Wilcox "Does Trend-Following Still Work on Stocks?"（Concretum Group、2025-01-07、SSRN 5084316） — [Concretum](https://concretumgroup.com/does-trend-following-still-work-on-stocks/)、[PDF](https://concretumgroup.com/wp-content/uploads/2026/02/Does-Trend-Following-Still-Work-on-Stocks.pdf)。元は Wilcox & Crittenden (2005)。
- 証拠: 実務家の論文（生存バイアスのないバックテスト、査読なし）
- 数字: 1950〜2024年の66,000回超。勝率43.90%、勝ち+1.90R・負け−0.70R、勝ちの平均保有370日、利益は7%未満の売買から。組み合わせ（1991〜2024年、手数料前）は年率15.02%・最大下落31.75%（市場11.18%・54.68%）。
- 検証: できる（日足）。
- 違い: 試した恩株の出口（52週高値から−25〜−50%、200日線割れ）、早い損切り、+30〜+75%後に損切りを買値へ、+50%後に50日線割れは、どれも幅が銘柄によらず一定か移動平均。ATRの倍数は銘柄の値動きに合わせる（値動きの大きい銘柄ほど幅が広い）別の決め方。
- 注意: 論文の成績は数百銘柄への分散と値動きでの量の調整込み。1銘柄では売った後に上昇が続くと取り逃がす（売った後の買い戻しは試して見送り）。

#### 案6（ツール1）月初の値段から−10%で売る（毎月基準を上げる損切り）
- ルール: 毎月の初めの終値を基準にし、その月の中で基準から−10%（15・20%も）になったら売る。基準は毎月付け替える（含み益が増えると基準も上がる）。
- 出典: Han, Zhou, Zhu (2016) — [CXO Advisory 2016-10-13](https://www.cxoadvisory.com/technical-trading/stop-losses-to-avoid-stock-momentum-crashes/)
- 証拠: 学術論文（1926〜2013年、上位・下位10%の買いと空売り、手数料前）
- 数字: 最悪の月 −49.8%→−15.4%（10%）、シャープ 0.17→0.50。
- 検証: できる。
- 違い: 試した早い損切り（−8〜−15%）は買値から固定。これは毎月基準が上がるので、含み益の後の1か月の中の急落を切る形。ただし早い損切りが悪かった理由（倍増株の値動きが大きく振り落とされる）がこちらにも当てはまる可能性が高い。論文の改善には空売り側の急騰を止めた分も含まれる（推論）。

#### 案7（ツール1）決算の翌日〜5日目に出た合図は、決算後6日目まで待って買う
- ルール: 合図の日が決算発表日の翌日〜5取引日目なら、決算後6取引日目の寄り付きまで買いを遅らせる。その時点で合図の条件が残っていなくても買う形と、残っていなければ見送る形の2通り。
- 出典: Aboody, Lehavy, Trueman (Review of Accounting Studies 15(2), 2010) — [IDEAS](https://ideas.repec.org/a/spr/reaccs/v15y2010i2d10.1007_s11142-009-9104-9.html)、[Alpha Architect 2013-04](https://alphaarchitect.com/2013/04/go-long-make-money-go-short-make-money-all-good/)
- 証拠: 学術論文（1971年〜2005年第3四半期）
- 数字: 過去12か月の上昇が上位1%の銘柄は、決算の4日前〜当日に市場比+1.58%、翌日〜5日目に−1.86%。
- 検証: できる（決算日のデータがある）。
- 違い: 試した「1日遅れ」「−5〜−40%下がるのを待つ」は決算と関係なく一律。これは決算の直後の合図だけを数日遅らせる。
- 注意: 恩株ツールの合図が決算の直後に出る割合を先に数える。数回しかなければ判定できない。

#### 案8（ツール1）189日の期限が決算の直前に来たら、決算の日まで持つ
- ルール: 期限の売りの日が決算の4日前〜前日に当たるなら、決算の日の引けまで売りを延ばす。
- 出典: Aboody ほか (2010)（案7）。新分析ツールの自前の検証で、決算をまたいだ売買は1回平均+2.58%、またがない売買は+1.28%（`新分析ツール/バックテスト結果/決算をまたぐかどうか.md`）。
- 証拠: 学術論文＋自前のバックテスト
- 検証: できる。ただし当たる売買は16回のうち数回で、差は誤差に埋もれる。優先は低い。
- 違い: 恩株ツールで決算と手じまいの関係は試していない。

#### 案9（ツール1）52週高値に近く資産の伸びが小さい銘柄を優先
- ルール: 合図の銘柄の総資産の前年比が業種の中央値以下のものを優先。
- 出典: George, Hwang, Li (2018) — [Alpha Architect 2018-06-14](https://alphaarchitect.com/2018/06/14/52-week-high-q-factor-investment-model/)
- 証拠: 学術論文
- 数字: 52週高値に一番近く資産の伸びが一番小さい組は月0.81%の超過リターン。
- 検証: 総資産がキャッシュにないので、SECの同じデータから総資産を足せばできる。
- 違い: 未。ただし恩株ツールの合図はすべて52週高値なので近さで差はつかず、効くのは資産の伸びの部分だけ。成長株は資産も伸びやすく、合図がさらに減るおそれ。

#### 案10（ツール1）2倍で売る割合を55.7%より増やす（恩株を小さくする）
- ルール: 2倍で売る割合を70%・85%にし、残り30%・15%を恩株にする。
- 出典: Foerster (Review of Behavioral Finance 3(2), 2011) — [EconPapers](https://econpapers.repec.org/RePEc:eme:rbfpps:v:3:y:2011:i:2:p:115-140)；Bessembinder (2021) — [Evidence Investor](https://www.evidenceinvestor.com/?p=20119)
- 証拠: 学術論文
- 数字: 2倍の後に買うと4年で市場比−28%、速い2倍ほど悪い。大きな倍率に達した後の異常リターンはほぼない（1973〜2020年、25,775銘柄）。
- 検証: できる。
- 違い: 試したのは0%（2倍で全部売る：4期間のうち3つで年率が高いが最大下落率は大きい、`恩株ツール/次の改善の議題.md`）と今の44.3%。間の割合は記録に見当たらない。
- 注意: 恩株ツールは「2倍の後に買う」のではなく「2倍の後も一部を持ち続ける」形で、研究とは同じでない。「年率と最大下落率の両方」の基準では、②（全部売る）が下落で負けたので、間の割合も年率と下落の取り引きになる可能性が高い。

#### 案11（ツール1）速く2倍になった合図を後回し
- 出典: Foerster (2011)（案10）: 速く2倍になった銘柄ほど2倍の後の成績が悪い。
- 前回の優先7（上がり方で合図を分ける）と同じ向き。新しい案ではなく、優先7の裏付けとして扱う。

#### 案12（ツール2）急落の底を「業種・SOXとの差の下げ」で絞る
- ルール: 急落の底の合図（50日線>200日線、5日で−15%以下、RSI(2)≦10）に、「銘柄の5日のリターン − ベータ × SOX（または業種ETF）の5日のリターン」が−10%以下を足す。業種全体が同じだけ下げたなら見送る（または指値をさらに下に置く）。
- 出典: Da, Liu, Schaumburg (Management Science 60(3), 2014) — [EconPapers](https://econpapers.repec.org/RePEc:inm:ormnsc:v:60:y:2014:i:3:p:658-674)；NY Fed Staff Report 513 (2011) — [NY Fed](https://www.newyorkfed.org/research/staff_reports/sr513.html)
- 証拠: 学術論文（1982〜2009年）
- 数字: 残差の反転はリスク調整後で普通の反転の3倍。ニュースで説明できない下げほど反転しやすく、予想修正で測ると4倍。業種の中では反転、業種の間ではモメンタム。
- 検証: できる（SOX・SMH・業種ETFの日足、Yahooの業種の分類）。
- 違い: 試した「SOXが−7%で損の保有を売る」は保有中の売り、「指数の逆張り」は指数を買う形。買う銘柄の下げを業種の下げと分ける条件は未。
- 注意: 87銘柄は半導体・AIに偏り、急落の底の合図は業種全体の急落の日に集まる。条件を足すと合図が大きく減るので、先に自前の合図の台帳で「残差の下げ」の大小別の1回平均を見る。

#### 案13（ツール2）急落の底を「出来高の少ない下げ」で絞る
- ルール: 下げの5日間の平均出来高÷50日平均出来高が1.0未満の合図を優先し、2.0以上は見送る（しきい値は例）。
- 出典: Medhat & Schmeling (RFS 35(3), 2022) — [EconPapers](https://econpapers.repec.org/RePEc:oup:rfinst:v:35:y:2022:i:3:p:1480-1526.)、[Bayes の要約](https://www.bayes.citystgeorges.ac.uk/faculties-and-research/research/bayes-knowledge/2018/november/short-term-momentum-award-winning-research-paper)、[Alpha Architect](https://alphaarchitect.com/short-term-momentum/)
- 証拠: 学術論文（米国＋22か国）
- 数字: 回転率の低い銘柄の先月の下げは反転（年約17%）、高い銘柄は継続（年約16%）。大型・流動性の高い銘柄で一番強く、手数料後も残る。
- 検証: できる（発行株数がないので、自分の平均出来高との比で代用）。
- 違い: 試した「E1 出来高の少ない押しの後の大陽線」は大陽線を必要とする仕掛けの形。急落の底の合図そのものを下げの出来高で分けるのは未。
- 注意: 論文は1か月のリターンと月ごとの入れ替え。5日の急落と数日の保有で同じ向きが出るかは分からない。

#### 案14（ツール2）決算前の週の急落は「決算の前は買わない」の例外にする
- ルール: 急落の底の合図のうち、決算の前の5営業日の中で起きたものは買い、決算をまたいで持つ（今は全ルールで決算の5・3営業日前からは買わない）。
- 出典: Jansen & Nikiforov (2016) — [CXO Advisory 2016-10-07](https://cxoadvisory.com/animal-spirits/stock-return-reversals-triggered-by-earnings-announcements)；[Quantpedia](https://quantpedia.com/strategies/reversal-during-earnings-announcements)
- 証拠: 学術論文（1971年後半〜2012年）
- 数字: 決算前の週に−10%以上下げた銘柄を決算日〜翌日に買うと+1.49%（手数料前）、−15%基準では+2.26%。42年のうち40年で利益。2000年以降、往復0.70%込みで+0.76%。決算の時の反転は普段より約60%大きい（Quantpedia は6倍と紹介）。
- 検証: できる（決算日あり）。
- 違い: 「決算の前に買わない」は全ルール一律で試して採用した（`新分析ツール/バックテスト結果/決算をまたぐかどうか.md`）。急落の底だけの例外は未。

#### 案15（ツール2）決算で下げた急落を見送る
- ルール: 5日の下げの期間に決算発表日を含む急落の底の合図は見送る。ニュースの見出しの有無で分ける形も。
- 出典: Da ほか (2014)（案12）；[Quantopian の議論](https://quantopian-archive.netlify.app/forum/threads/enhancing-short-term-mean-reversion-strategies-1)
- 証拠: 学術論文＋掲示板のバックテスト
- 数字: ニュースで説明できない値動きほど反転しやすい（Da ほか）。一方、決算の時期を除くとリターンは半分になったがシャープはほぼ同じ（Quantopian）。
- 検証: できる（決算日。ニュースは `tools/news_headlines.py`）。
- 違い: 未。案14と向きがぶつかる（決算の「前」の過剰な下げは戻り、決算「で」下げたものは戻りにくい、という整理になるかを確かめる）。先に自前の台帳で1回平均を分けて見る。

#### 案16（ツール2）同じ日の候補の順番を52週高値への近さに
- ルール: 終値÷52週高値の大きい順（RSの高い順の代わり、またはRSと同点の時）。
- 出典: George & Hwang (JF 2004) — [Alpha Architect](https://alphaarchitect.com/the-secret-to-momentum-is-the-52-week-high/)；[Quantpedia](https://quantpedia.com/strategies/52-weeks-high-effect-in-stocks)；反対の検証 — [The Chartist](https://www.thechartist.com.au/testing-momentum-with-52-week-high/)（本文未読）
- 証拠: 学術論文（実務家の反対の検証あり）
- 検証: できる（`--stage opt2` の `OPT_COMBO` に順番の形を足す。今のルールとの比べ方は CLAUDE.md の注意どおり）。
- 違い: 試した順番は「50日線の傾きの小さい順」「期待値の高い順」「RSの高い順（採用）」。
- 注意: 新高値V2・ミネルヴィニの候補はほとんど52週高値で差がつかない。急落の底は52週高値から遠いので、ルールをまたぐ順番が大きく変わる（急落の底が後回しになる）。

#### 案17（ツール2）同じ日の候補の順番を残差モメンタムに
- ルール: QQQ（またはSOX）で回帰した残差の6〜12か月の合計÷残差の標準偏差の大きい順。
- 出典・数字: 案2と同じ。
- 検証: できる。
- 違い: 未。RS（総リターン）は業種の上げを含むので、半導体の一斉高の時は半導体ばかりが上位になる（同じ業種2銘柄までの上限で一部は止まる）。残差は業種の中で本当に強い銘柄を上に出す。

#### 案18（ツール2）同じ日の候補の順番を12〜7か月前の上昇に
- 出典: Novy-Marx (JFE 2012) — [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:103:y:2012:i:3:p:429-453)、[CXO](https://www.cxoadvisory.com/momentum-investing/isolating-the-decisive-momentum-echo/)；反論 Goyal & Wahal — [Cambridge](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/is-momentum-an-echo/5E4B893AFD2F110B7347F8F483D28ED3)
- 数字: 12〜7か月は6〜2か月より強く、大型の時価加重で年約10%（1927〜2008年）。買いだけでは12-2と12-7はほぼ同じ（Alpha Architect）。
- 検証: できる。違い: 未。優先は低い（反論があり、買いだけでは差が小さい）。

#### 案19（ツール2）同じ日の候補の順番を複数の強さの平均に
- ルール: RS・残差モメンタム・52週高値への近さ・売上の伸びの順位の平均。
- 出典: Baltussen ほか — [CFA 2025-12-17](https://rpc.cfainstitute.org/blogs/enterprising-investor/2025/momentum-investing-a-stronger-more-resilient-framework-for-long-term-allocators)
- 数字: 価格と10個の信号を等しく混ぜた形は、平均リターン・t値・下落が価格モメンタムより良い（1927年〜、数字は図のみ）。
- 検証: できる。違い: 未。
- 注意: 混ぜ方の選び方の自由が大きく、試した数が増える（前回の優先3の割り引きを使う）。

#### 案20（ツール2）順張りの候補を売上の伸びで並べる・絞る
- ルール: 直近の四半期の売上の前年比が+10%未満の順張り候補（ミネルヴィニ・新高値V2・ボリンジャー）を後回しにする。または同じ日の順番を売上の伸びの大きい順にする。
- 出典: Novy-Marx (NBER w20984, 2015) — [NBER](https://www.nber.org/papers/w20984)；Chen, Chen, Hsin, Lee (JBF 38, 2014) — [EconPapers](https://econpapers.repec.org/RePEc:eee:jbfina:v:38:y:2014:i:c:p:166-185)
- 証拠: 学術論文
- 数字: 利益のモメンタムが価格モメンタムを説明する。価格・売上・利益の3つを合わせると月約1.44%（要旨）。
- 検証: できる（SECの四半期売上。テーマの外の銘柄は売上が取れないことがある）。
- 違い: 新分析ツールは売上の条件を使っていない（業績は著者が注文を止める理由として判定）。恩株ツールでは売上≧10%が条件なしより良かった（`恩株ツール/バックテスト結果/買い方・売り方・現金の探索.md`）。
- 注意: 87銘柄の多くは売上が伸びている銘柄で、差がつく候補が少ないかもしれない。

#### 案21（ツール2）順張りで1か月の回転が高い銘柄を優先
- ルール: 新高値V2・ミネルヴィニの候補で、過去21日の平均出来高÷過去1年の平均出来高が高い順。
- 出典: Medhat & Schmeling (2022)（案13）
- 数字: 回転率の高い銘柄の先月の上げは翌月も続く（年約16%）。
- 検証: できる。
- 違い: ミネルヴィニの「上抜けの日の出来高2倍」とポケットピボットは1日の出来高。1か月の回転の高さは別。
- 注意: Lee & Swaminathan（案4）は出来高の多い勝ち組は年単位で早く反転するとしており、時間の長さで向きが逆。新分析ツールの保有は数日〜数週なので Medhat & Schmeling の方が近い（推論）。

#### 案22（ツール2）順張りでMAXが大きい銘柄を後回し
- ルール: 過去21日の1日の最大上昇が+15%以上（例）の順張り候補を後回し。
- 出典: Bali ほか（案3）
- 違い: 過熱（+2σ超かつRSI>70）を見送る形は試して見送り、E5（窓を空けた急騰）は仕掛けとして試した。MAXでの除外は未だが近い。決算の窓上げ（PEAD）とは向きがぶつかる。優先は低い。

#### 案23（ツール2）順張りの3ルールを合図の日の引けで買う
- 出典・数字: 案1と同じ（Lou ほか 2019）。
- 違い: 新分析ツールで「翌日の引け」は試して悪かった（全体の年率11.8%→10.9%、`買う時刻の比較.md`）。これは夜間の上昇を逃した結果と読める。合図の日の引けは未。急落の底は指値なので対象外。
- 注意: 判定を引けの15分前の値段で行う必要がある。2倍ETFの引けの注文も同時に要る。

#### 案24（ツール2）業種のトレンドが上向きの銘柄だけ順張りで買う
- ルール: 銘柄の業種（Yahooの分類で平均を作るか業種ETF）が上向き（例: 終値が業種の高値のチャネルの上、または業種の50日線が上向き）の間だけ、その業種の順張り候補を買う。
- 出典: Zarattini & Antonacci (2024) — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4857230)、[Concretum](https://concretumgroup.com/tag/trend-following/)
- 証拠: 実務家の論文
- 数字: 48業種のトレンドフォロー 年18.5%（市場9.7%）、シャープ1.46（1926〜2024年）。
- 検証: できる。
- 違い: テーマの外の候補には「業種の強さ上位20%」をすでに使っている（`新分析ツール/現状まとめ.md`）。87銘柄の候補には業種の条件はない。
- 注意: 87銘柄はほぼ半導体・AIの数業種なので、業種の条件はSOXの局面（試した形）に近くなる。

#### 案25（ツール2）1月・四半期末で順張りと逆張りの優先を入れ替える
- 出典: Sias (2007) の要約 — [Alpha Architect 2015-11-30](https://alphaarchitect.com/2015/11/momentum-seasonality/)；反対 — [Alpha Architect](https://alphaarchitect.com/category/architect-academic-insights/factor-investing/seasonality/)
- 数字: 1月を除き、四半期末の月は月310bp、ほかの月は59bp（1984〜2004年）。1月は負け組が勝ちやすい。
- 検証: できる。違い: 未。月で分けると件数が少なく、当てはめすぎの危険が大きい。優先は低い。

#### 案26（ツール2）2年の市場の上昇が負の「パニック」状態で順張りを止める
- 出典: Daniel & Moskowitz (JFE 2016) — [NBER](https://www.nber.org/papers/w20439)
- 数字: 弱気相場でのモメンタムの上昇局面のベータ−1.51・下落局面−0.70。主に負け組（空売り側）から。
- 違い: 市場全体の判定は104通り試して見送り。買いだけの形では崩れの主な原因（負け組の急騰）は関係が薄い（推論）。優先は低い。

#### 案27（ツール2）市場の速い・遅いモメンタムの食い違いで新規を減らす
- 出典: Goulding, Harvey, Mazzoleni (JFE 2023) — [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:149:y:2023:i:3:p:378-406)
- 違い: 市場の判定で試した範囲に近い。優先は低い。

#### 案28（ツール1・2）2つのツール・4つのルールの資金をリスクで配分
- ルール: 恩株ツール（今は倍増用25%、待つ間はQQQ）と新分析ツールの割合を、直近の日々の資産の変動の逆数か同じリスク寄与で毎月決める。新分析ツールの中では、ルールごとの枠の上限をルールの値動きで決める。
- 出典: Quantpedia (2021-11-15) — [Quantpedia](https://quantpedia.com/how-to-combine-different-momentum-strategies/)
- 証拠: ブログのバックテスト（分散した戦略どうし）
- 数字: 同じリスク寄与で年+0.5%超・下落が大きく減る、最大分散で年+約1%・リターン÷下落がほぼ2倍。
- 検証: できる（ツールごと・ルールごとの日々の資産を出す）。
- 違い: 固定25%の組み合わせは計算済み（新分析ツールだけより4期間とも年率が高く、3期間で下落が小さい、`恩株ツール/次の改善の議題.md`）。リスクでの配分は未。
- 注意: 恩株ツールは保有中だけ値動きが大きく、変動で割合を決めると保有中に割合が下がる。研究は数百銘柄の戦略どうし。

#### 案29（確かめ方、ツール2）小さい口座のコストを厳しめに入れる
- 出典: Zarattini ほか (2025) — [PDF](https://concretumgroup.com/wp-content/uploads/2026/02/Does-Trend-Following-Still-Work-on-Stocks.pdf)
- 数字: 運用額10万ドルで年率15.02%→2.45%（手数料・滑り・金利）。
- 当てはめ: 新分析ツールは12,000ドル・合図が多い。今は片道0.1%。2倍ETF・指値の滑りを含めて片道0.2〜0.3%でも今のルールと案の順位が変わらないかを確かめる。論文の大きな低下は数百銘柄の小口の売買の最低手数料が原因と思われ、4銘柄の新分析ツールではずっと小さいはず（推論）。

#### 案30（確かめ方、ツール1・2）合図を確かめる日をずらした運のばらつき
- 出典: Newfound Research — [timing luck のタグ](https://blog.thinknewfound.com/tag/rebalance-timing-luck/)
- 数字: ファクター指数の時期のずれの運は年100bp超になることが多く、速い信号・集中したポートフォリオほど大きい。
- 当てはめ: 恩株ツールの16回の結果が、合図を確かめる日を1〜5日ずらしただけでどれだけ変わるかを測り、案の差がその幅より大きいかで判定する（前回の優先2「16回ほどの売買で判断する手順」に足す）。

### Inferences
**強い案（8件）と理由**（証拠が強い・今のデータで検証できる・まだ試していない、の3つを満たすもの。どれもNotebookLMへの質問は要らない）
1. **案12 急落の底を「業種・SOXとの差の下げ」で絞る（ツール2）**: Management Science (2014) の論文で、残差の反転は普通の反転の3倍。87銘柄は業種で一緒に下げることが多く、効く余地が大きい。日足とSOXだけで計算でき、合図も多いので統計で確かめやすい。
2. **案13 急落の底を「出来高の少ない下げ」で絞る（ツール2）**: RFS (2022) の論文で、米国と22か国で再現（回転の低い銘柄の反転は年約17%）。大型・流動性の高い銘柄で一番強いので、87銘柄に合う。試した E1 とは別。
3. **案14 決算前の週の急落を「決算前は買わない」の例外にする（ツール2）**: 42年のうち40年で利益、2000年以降も手数料込みでプラス。今のルールがこの合図を一律に捨てているので、変更が小さく、比べやすい。Aboody ほか (2010) の「決算前の過剰な期待は決算後に反転」とも合う。
4. **案1・案23 合図の日の引けで買う（ツール1、ツール2の順張り）**: JFE (2019) の論文で、モメンタムの利益は100%夜間。新分析ツールの自前の結果（翌日の引けは寄り付きより悪い）とも同じ向き。恩株ツールは合図の日の終値で計算した台帳がすでにあり、数時間で比べられる。ただし実運用は日本時間の早朝の注文が要るので、運用できるかを先にユーザーに確かめる。
5. **案5 ATR(42)の10倍の追跡の損切り（ツール1）**: 66,000回超の売買で検証された手じまいで、試した一律の出口とは決め方が違う。恩株の出口と、2倍前の損切り・期限の置き換えの2通りで確かめられる。証拠は査読のない実務家の論文なので、強さは1〜3より一段下。
6. **案7 決算の翌日〜5日目の合図を6日目まで待つ（ツール1）**: 恩株ツールの合図（6か月で2倍）は研究の「上位1%の勝ち組」にそのまま当たり、−1.86%の5日間を避けられる。試した一律の遅らせとは違う。合図が決算直後に出る件数が少なければ判定できないので、件数を先に数える。
7. **案16・案17 新分析ツールの候補の順番を52週高値への近さ、または残差モメンタムに（ツール2）**: どちらも学術的な裏付けがあり、`opt2` の `OPT_COMBO` に足すだけで今のルール（RSの高い順＋遅らせて買う急落の底＋テーマの外で空き枠を埋める）と比べられる。ただしRSの順は既にランダムに勝っており、再現が弱い・反対の検証もあるので、改善の幅は小さいかもしれない。
8. **案20 順張りの候補を売上の伸びで並べる（ツール2）**: 「利益・売上のモメンタムが価格モメンタムを説明する」は複数の論文で確認され、恩株ツールでも売上≧10%が条件なしより良かった。新分析ツールは売上を使っていないので、新しい情報が入る。

**当てはめる時の共通の注意**
- 研究のほとんどは数百〜千銘柄の上位・下位10%の買いと空売りで、1〜4銘柄・買いだけの2つのツールに効果の大きさは移らない。採用は CLAUDE.md の基準（4つの期間すべてで年率と最大下落率の両方が今のルールより良い）で判定する。
- 恩株ツールは16回ほどの売買なので、合図を減らす案（2・3・4・9・11）は判定が難しい。前回の優先2・3（16回で判断する手順、試した数の割り引き）と、案30（日をずらした運）を先に用意する方がよい。
- 案12〜15は同じ急落の底の合図を別の切り口で分けるので、まとめて1回の台帳（合図ごとに残差の下げ・出来高の比・決算までの日数・決算を含むか・1回の損益）を作り、向きを見てから資金で回すと、試す数を抑えられる。
- 案14と案15、案21と案4、案22とPEADは向きがぶつかる。片方だけ良い結果が出たら、もう片方も確かめてから判断する。

### Gaps
- 依頼の15のブログのうち、Allocate Smartly、Robot Wealth、Return Stacked、Verdad（一次資料）、AQR、Research Affiliates、Two Centuries Investments は、この問いに当てはまる具体的な記事・数字を見つけられなかった。Price Action Lab と Quantified Strategies は指数・ETFの話が中心か、個別株の数字が有料部分だった。
- 2024〜2026年の記事は、Concretum（2024・2025年）、CFA Institute（2025-12）、Quantified Strategies（2026年、指数のみ）しか見つからず、残りは古典的な研究とその要約（年を書いた）。
- Foerster (2011)、Chen ほか (2014)、Aboody ほか (2010)、Medhat & Schmeling (2022) などは要旨・要約・検索の要約で確認し、本文の表は読めていない。数字は要約の値。
- 急落の底の手じまいや保有日数の上限、複数の合図の組み合わせ方を個別株で比べたブログの数字は見つからなかった。
- 各案にかかる計算の時間は測っていない。
