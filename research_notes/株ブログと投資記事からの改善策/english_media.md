# 英語の大手金融メディア・教育サイトに載る成長株・モメンタム株の売買ルールと、2つのツールの改善案

調べた日: 2026-12-08。調べた媒体: IBD（investors.com は直接開けず、Yahoo Finance の転載・Motley Fool 掲示板の転載・inkl の転載の検索結果で確認）、Yahoo Finance、Barron's（Tiger Brokers の転載）、Morningstar（本文は403。Firstlinks〔Morningstar の豪州サイト〕の同じ著者の記事で確認）、Motley Fool、Fidelity、StockCharts（ChartSchool・Arthur Hill の SystemTrader 記事）、24/7 Wall St.（Yahoo Finance 転載）、AAII、CXO Advisory、学術論文の要約（CFA Institute など）。
注意: investors.com・morningstar.com・seekingalpha.com・etf.com・inkl.com は取得が403/ブロックで本文を読めなかった。そこからの数字は「検索結果の要約のみ」と書いた。

---

## IBDの売りのルール（20〜25%の利益確定・8週ルール・10週線/50日線・クライマックス・決算）と、その検証

### Takeaway
IBDの売りのルールは「+20〜25%で利益確定、−7〜8%で損切り」が基本で、例外として「上抜けから3週以内に+20%なら8週持つ」がある。ほかに10週線の決定的な割れ、200日線から+70〜100%の伸び（クライマックス）、上げ始めから最大の1日の下げ、などの「売りの合図」がある。**どれもIBD自身は事例で示すだけで、第三者による資金ベースのバックテストは見つからなかった**（個人ブログの77件の小さな確かめと、StockChartsのArthur Hill氏の関連テストだけ）。

### Cited Findings
- **基本の2つ**: 「買値から+20〜25%で少なくとも一部の利益を確定」「損切りは7%（黄金律）」。+20〜25%は創業者 William O'Neil が1961年に「よいベースからの上抜けは+20〜25%上げてから調整することが多い」と観察して作った。記事は「慎重に考えずにこの目安から外れるべきでない」とする — [IBD（Dominic Gessel, 2025-03-25, Yahoo Finance 香港の転載。本文は冒頭のみ）](https://hk.finance.yahoo.com/m/b4d8c322-9da9-3ad0-85c2-d97f2a8e897a/when-to-take-profits-in.html)
- **8週ルール（IBDの記事 "How To Maximize Your Profits: 8-Week Hold Rule Helps Latch On To Big Winners" の転載）**: 「よいベースの上抜けから3週以内に+20%以上上げたら、本当の勝ち株かもしれない」→「売りの明確な合図がない限り最初の8週は持つ」。10週線まで、または少し下までの押しは普通で、それだけでは売らない。例外: 株が深刻な問題を起こした場合、後期のベースで株式分割の後に2〜3週のクライマックスの急騰が起きた場合、機関投資家の支持や業種の強さがない質の低い株の場合、利益を全部失いそうな場合。8週の後に改めて利益確定を決める。IBDは「この速い動きをする株は2倍・3倍になりうる」とするが、件数・期間などの数字は示していない — [Motley Fool 掲示板へのIBD記事の転載（2025-01-22投稿。IBD記事の日付・著者は記載なし）](https://discussion.fool.com/t/ibd-8-week-hold-rule/112549)
- 上抜けの週を1週目と数える。「新しい強気相場の最初の2年で一番効く」という条件付きの説明もある（IBD本文では未確認の二次資料） — [TraderLion（検索の要約のみ）](https://traderlion.com/trading-strategies/the-8-week-hold-rule/)
- **10週線**: 「大きな出来高で10週線を割り込むと、週足が『性格が変わった』と叫んでいる」。後期のベースからの上抜けの後に、最新の買値から7%下まで下げるのも警告 — [IBD（David Saito-Chung, 2024-05-30, Yahoo Finance 豪州の転載。冒頭のみ）](https://au.finance.yahoo.com/m/11c2412f-4874-3c81-a9a0-560eb4d4dd45/when-to-sell-stocks:-this.html)
- 「決定的な割れ」＝週の終値が10週線より2%以上下で、出来高が平均より多く、戻せない。10週線の下で9週以上続けて引けると、下げが長く深くなりやすい — [IBD転載（inkl、検索の要約のみ。本文は403）](https://inkl.com/news/sell-rules-in-investing-why-too-much-time-below-this-key-moving-average-hints-more-trouble-ahead)
- **オニールの7週ルール（10日線）**: 上昇中に10日線を少なくとも7週守ってきた株は、10日線の割れ（10日線の下で引け、翌日に前日の安値を下回る）で売る。そういう傾向のない株は50日線を売りの目安にする — [Morales & Kacher "Trade Like an O'Neil Disciple"（O'Reilly の抜粋、検索の要約）](https://www.oreilly.com/library/view/trade-like-an/9780470616536/9780470616536_using_moving_averages_as_sell_guides.html)
- **クライマックスの天井**: 長い上昇の後、日足で8日中7日・10日中8日の上げ、週足で2〜3週の急騰、上昇中で最大の1日の上げが最大の出来高で出る、出来高を伴う窓開け（イグゾースチョン・ギャップ）、行き過ぎた株式分割 — [IBD転載（inkl、検索の要約のみ）](https://inkl.com/news/why-the-climax-run-is-top-gun-of-a-sell-signal-axon-triggered-this-sell-rule)、[Nasdaq（IBDの引用、検索の要約）](https://www.nasdaq.com/articles/smci:-shades-of-qcom-in-99)
- **200日線から+70〜100%**: 「200日線より70〜100%上まで上げたら利益確定の時かもしれない。ほかの売りの合図にも注意」。200日線の大きな出来高での急な割れ、200日線の下に何週も留まり200日線が戻りを抑える、200日線が下向きになる、も売り。例: Home Depot は1997年5月の買いから1999年4月に+247%、2000年5月に40週線を割って9週下に留まり、2000-10-12 の業績下方修正で−29% — [IBD（2014-04-17、著者名なし、Yahoo Finance シンガポール）](https://sg.finance.yahoo.com/news/200-day-line-serve-last-220100598.html)
- O'Neil 本人は200日線からの伸びを本に売りの合図として載せたが「めったに使わない」と認め、IBDは50日線の大きな出来高での割れなど、2つ目の合図を待つよう勧める。Taser（現Axon）は2004年のクライマックスで200日線の100%超上にあり、その年の6月までに−63% — [IBD転載（inkl、検索の要約のみ）](https://www.inkl.com/news/when-to-sell-top-growth-stocks-how-far-does-it-rise-above-the-200-day-line)
- **上げ始めから最大の1日の下げ**: 大きく上げた株が、上抜けの後で最大の1日の下げを出したら売りの合図（O'Neil は「ほかの合図で確かめられたら」とする）。例: Tesla 2021年11月の約−12%、Netflix 2023年7月の窓を開けた下げ、Super Micro の2月の下げ、3D Systems 2013年1月の約−14%（2012年初めから最大の1日の下げ）→ その後8週で−42% — [IBD転載（inkl、検索の要約のみ）](https://inkl.com/news/when-to-sell-top-stocks-biggest-1-day-point-loss-can-mark-the-top)、[同（inkl）](https://www.inkl.com/news/this-trading-rule-helped-investors-avoid-big-declines-in-netflix-super-micro-tesla)
- **決算**: IBDの公式の「決算前に売る」ルールは見つからなかった。IBDの動画の要約は「決算の前、特にすでに上がっている株は持ち高を減らしてクッションを作る」。IBD系の記事は「上抜けで普段の半分を買い、決算の後に買い足すか減らす」とし、決まったルールはないとする — [IBD動画の要約（recapio、検索の要約）](https://recapio.com/digest/dont-fear-the-quarter-reduce-your-risk-around-earnings-season-ibd-by-investor-s-business-daily)。IBDの編集者がCAVAを決算をまたいで持った理由は「含み益のクッション・持ち高を減らしていた・上昇の初期だった」 — [IBD（inkl、検索の要約）](https://inkl.com/news/why-we-held-cava-stock-through-earnings)
- TraderLion: 「下げに備える十分なクッションがなければ決算をまたいで持たない」。オプションの流動性がない株は最低10%のクッション。クッションはオプションから計算した予想の値動きと比べる（例: 予想の値動き15%に対しクッション50%なら持てる） — [TraderLion](https://traderlion.com/trading-strategies/hold-through-earnings/)
- 「残す割合 ≒ クッション ÷ 予想の値動き（ドル）」。予想の値動きが4倍なら約25%、3倍なら約33%、2倍なら約50%を残す。予想の値動きは2/3や1/2に割り引いてもよい（実際の動きは小さいことが多い）。「わざと単純にした目安」 — [investingLive（Itai Levitan, 2026-01-22）](https://investinglive.com/stocks/how-to-mitigate-risk-before-earnings-20260122)
- **検証**: AAII の「売りの合図で成績を良くする」記事（Kate Stalter、2010年6月号、Web掲載 2019-07-12）は、7%損切り・ディストリビューション・デー・50日線の大きな出来高での割れ（MercadoLibre 2010年1月 → 6週で−36%）・新高値での下げの反転・長い上昇の後の大きな出来高の窓開け（Fuqi は2009年3月から+640%の後、2010-03-17 までに9月の高値から−63%）を、3社の事例で示すだけで、ルールあり・なしの成績の比較はない — [AAII](https://www.aaii.com/latest/article/10611-using-sell-signals-to-improve-results)
- 個人ブログ（MOEasymmetry）が IBD の上抜けの銘柄77件（2019〜2026年）を調べ、120日以内に+20%に届いたのは36%（IBDに載っていない似た株は22.5%）、+20〜25%で一部を売って50日EMAで残りを追う形が平均で少し良かった、と書いている（検索の要約のみ。記事は404で本文未確認。同じ著者の別の記事は結果が食い違う） — [MOEasymmetry（個人ブログ）](https://moeasymmetry.netlify.app/articles/ibd-said-buy-91-pct-moved-higher-most-gave-it-back)
- **関連の第三者テスト（StockCharts, Arthur Hill, 2017-08-03）**: S&P500（過去の構成銘柄で生存者バイアスを除く）、1997-08〜2017-08、125日の上昇率で順位、20銘柄の等金額、S&P500の50日EMA>200日EMAのときだけ買う、**10%の利益目標**＋トレンドの終わり（25日EMA<125日EMA）で売る、損切りなし → 年12%超（SPYの買い持ち 6.78%）、勝率76%、最大下落率 約27%。5%のトレーリング・ストップを足すと年率がマイナス、20%のトレーリングなら+12%超。「利益は早めに取り、損切りは広く（利益目標の2倍）」。買いの条件に「65日の上昇率が100%未満」「標準偏差（正規化）20%未満」がある — [StockCharts（Arthur Hill）](https://articles.stockcharts.com/article/articles-arthurhill-2017-08-systemtrader---reworking-the-chartcon-momentum-rotation-strategy---cut-your-profits-and-dont-worry-about-stops--/)
- 同氏の2023年の記事: ETFのトレンド・モメンタム戦略で10%の利益目標が年率を8.36%→9.6%に上げた（検索の要約のみ） — [StockCharts（Arthur Hill, 2023-05）](https://my.stockcharts.com/articles/arthurhill/2023/05/do-profit-targets-add-value-to-746.html)

### Inferences
- **このリポジトリでの既存の結果と合わせると**: オニールのルール一式（損切り8%・+20%で利益確定・8週ルール）は新分析ツールで単独・追加・置き換えとも改善せず、順張りの売りを「オニール式（+20%利確）」にすると直近3年で大きく悪化した（`新分析ツール/現状まとめ.md` 290行）。順張りに売りの合図を1つ足す55通り（週足の10週線割れ・25日線乖離+20%・出来高急増の天井・窓を開けて下げる、などIBDの合図に近いものを含む）は**通過0**（`新分析ツール/バックテスト結果/やり直し_売りの合図の組み合わせ.md`）。つまり新分析ツールでは「売りを足す」方向はほぼ尽きている。
- 逆に、**IBDの8週ルールは「売りを止める」方向のルール**で、このリポジトリではまだ「今の売りの合図を一定期間止める」形では試していない（オニールのルール一式の中で使っただけ）。売りを足すとすべて悪化したことは、今の順張りの手じまい（反転足の半分売り・かぶせ線・50日線割れ）が強い株を早く降ろしている可能性を示し、8週ルールで止める形を試す理由になる。
- Arthur Hill 氏の結果（20銘柄に分散したS&P500のモメンタムで、10%の利益目標が効いた）は、分散が大きく1銘柄の当たりが全体を左右しない形での結果で、恩株ツール（1銘柄・当たりのNVDAが成績の大半）には当てはまりにくい。新分析ツールでもリスクリワードの利益確定（1.5〜5倍）は悪化済み。
- 恩株ツールの合図（6か月で+100%・52週高値）の株は、買った時点で「200日線から+70%以上」というIBDのクライマックスの目安に近いことが多いと考えられる（未計測）。そのためIBDの200日線の目安をそのまま使うと、買ってすぐ売る合図になりやすい。使うなら「買った後に、さらに伸びが大きくなり、かつ確かめの合図（最大の1日の下げ・50日線の大きな出来高の割れ）が出た」形にする必要がある。

### Gaps
- investors.com の原文（8週ルールの元のIBD研究の件数・期間、「2倍・3倍になりうる」の根拠）は読めなかった。IBDが8週ルール・20〜25%ルールを資金ベースで検証した数字は、公開された範囲では見つからなかった。
- 「新しい強気相場の最初の2年で一番効く」はIBD本文で確認できなかった（二次資料のみ）。
- inkl に転載されたIBD記事（クライマックス・最大の1日の下げ・10週線）は403で本文を読めず、検索の要約だけで確かめた。

---

## 大きく上がった勝ち株を「持ち続ける・一部を売る・買い増す」判断の基準とデータ（Motley Fool・Morningstar・Fidelity・Barron's など）

### Takeaway
Motley Fool は「勝ち株を早く売るのが最大の間違い」と言うが、何倍で何%売るという数値の基準も、それを裏付けるデータも示していない。数値の基準は Fidelity の解説（「2倍で半分」「+40%ごとに20%」）にあるが主張のみ。データとして一番役に立つのは Barron's が報じた RenMac の研究（1984〜2026年、Russell 3000）で、**10〜252取引日で2倍になった株はその後36か月、市場に負けやすい（大型株はゆっくり、小型株は急に下げる）**。

### Cited Findings
- Motley Fool CEO Tom Gardner: 「投資家の一番大きな間違いは勝ち株を早く売ること」。例: NVDA は2000年代にほぼ5倍の後、2010〜2014年は約+12%しか上がらず、その後は約+33,000%。記事は何%で売る・減らすという数値の基準を示さず、売る理由は「予想外の成長の鈍化」など業績に限るとする — [Motley Fool（Matt Frankel, 2025-07-09）](https://www.fool.com/investing/2025/07/09/motley-fool-ceo-selling-winners-too-soon-is-invest/)
- Motley Fool の別の解説: 売る理由になるのは、評価が高すぎて大きな下落に弱くなったとき、または1つの勝ち株が大きくなりすぎて資産全体を乗っ取りそうなとき。「値段が上がったというだけで売るのはたいてい悪い考え」（検索の要約） — [Motley Fool](https://www.fool.com/investing/how-to-know-when-to-sell-a-stock.aspx)
- **Fidelity の解説（Jeffrey A. Hirsch, ©2012）**: ①2倍になったら半分を売る（元本を回収）。②+40%で20%を売り、さらに+40%でまた20%を売る（手数料・税を除くと、最初の株数の約125%相当の価値を持ちながら、元本の約60%を回収した状態になる）。2倍で半分を売った残りにも使える。③主力銘柄は売られすぎで満額、短期で伸びすぎなら2/3か1/3に減らす。④1銘柄の損は資産の2%まで、損切りは最大20%。⑤上位のアイデアから外れたら売る — [Fidelity](https://www.fidelity.com/learning-center/trading-investing/trading/managing-positions)
- Morningstar の John Rekenthaler: 「勝ち株が続くなら持ち続け、戻ってしまうなら利益を収穫する」。答えは勝ちが続くかどうかによる（検索の要約。ページは転送されて本文未確認） — [Morningstar](https://morningstar.co.uk/uk/news/212078/do-you-need-to-run-your-winners.aspx)
- Kiplinger: 「個人投資家は勝ち株をあまりに早く売る」という研究を紹介（検索の要約） — [Kiplinger](https://kiplinger.com/article/investing/t038-c000-s002-let-your-winners-run.html)
- **RenMac の研究（Barron's が2回報道）**: Renaissance Macro Research の Rafael Sanhueza・Jeffrey deGraaf が、Russell 3000 の1984〜2026年の「バブルの出来事」（10〜252取引日で株価が2倍）を調べ、**急に2倍になった株はその後36か月、大型株・小型株・市場全体のどの区分でも成績が劣る傾向**。大型株のその後は「おおむね弱い」がゆっくり下げ、小型株は「急で大きな下げ」。2倍になった株がさらに上がることもあるので「2倍になった株を機械的に空売りせよという意味ではない」。記事の助言は「急に2倍になった株をすぐ追いかけない」「迷ったら一部を売って残りを持つ」「大型株は急いで出る必要はない」。例: 12か月で+100%超のS&P500銘柄が24（Intel・AMD・Applied Materials・KLA など） — [Barron's（Paul R. La Monica, 2026-04-06, Tiger Brokers の転載。ログインの壁で一部のみ）](https://www.itiger.com/news/2625608557)、[Barron's（同, 2026-04-10）](https://www.itiger.com/news/2626111637)
- 1週間で+100%上げた株は、数か月後も多くが上げの大部分を保ったが、翌週はほとんどの区分で平均して押した（検索の要約） — [Nasdaq（2021-02-18）](https://www.nasdaq.com/articles/the-lowdown-on-high-flying-stocks-2021-02-18)
- 年の安値から高値まで2倍以上（安値が先）になった翌年、さらに大きく上げたのは53%（ほぼ五分五分。個人サイト、検索の要約） — [Bulkowski（thepatternsite）](https://www.thepatternsite.com/PriceDoubling.html)
- **持ち続ける側の研究**: Wilcox & Crittenden（2005）は、最高値で引けた株を買い、10ATRのトレーリング・ストップで売る形を22年・18,000回超で調べ、往復0.5%のコストを引いても、少数の大当たりによる右に長い分布を示した — [Wilcox & Crittenden（原論文）](https://www.cis.upenn.edu/~mkearns/finread/trend.pdf)。続編の Zarattini・Pagani・Wilcox（2025-01）は1950〜2024年の生存者バイアスのないデータで、Russell 3000（1991-01〜2024-10）に、最高値で買う・最高値と42日ATRから計算した損切りを上げていく・42日の値動きで金額を決めて資産全体の値動き30%を目標にする形を当て、**コスト込みで年率15.0%（時価総額加重の市場 11.2%）**。手取りは資金の大きさで変わる — [CXO Advisory（Steve LeCompte, 2025-02-07、有料の壁で一部のみ）](https://cxoadvisory.com/momentum-investing/all-time-high-trend-following)。AAII は「最高値のトレンド戦略にはコストとリスクがある」と注意 — [AAII](https://www.aaii.com/investor-update/article/277265-all-time-high-trend-strategies-are-not-without-costs-and-risks)

### Inferences
- 恩株ツールの今の形（2倍で55.7%を売って元本を回収、残りを持つ）は、Fidelity の「2倍で半分」とほぼ同じで、媒体の定番の考え方に沿っている。これより細かい数値の基準（何倍で何%）を、データで裏付けた媒体の記事は見つからなかった。
- RenMac の研究は、恩株ツールの恩株（189取引日以内に2倍になった株＝まさに「急に2倍になった株」）が、その後36か月で市場（待っている現金のQQQ）に劣りやすいことを示唆する。一方「大型株はゆっくり下げる」「さらに上がる株もある」ので、値段の割れで売る出口（試して失敗済み: NVDA・PLTR・MU の大きな戻りを失った）ではなく、**時間で区切る出口**（2倍から一定の期間が経ったら恩株をQQQに移す）は、まだ試していない別の形になる。
- Motley Fool の「資産を乗っ取りそうなら減らす」は、恩株ツールでは恩株が増えて資産の大部分を占める場合に当てはまるが、根拠はなく、恩株の出口（値段の形）が年率を下げた結果から見て、良くなる見込みは低い。

### Gaps
- RenMac の研究の数字（36か月の相対成績が何%か、何割がさらに上がったか、S&P500の大型株に限った値）は、Barron's の記事が壁の向こうで読めなかった。元の RenMac のレポートも公開されていない。
- Morningstar の Rekenthaler 氏の記事の本文（勝ち株の持続のデータ）は読めなかった。
- Seeking Alpha の勝ち株の扱いの記事は本文が403で確認できなかった。

---

## 押し目買い・急落の逆張り・ブレイクアウトの改善（フィルター・時間の手じまい・決算をまたがない等）の具体的なルールと根拠

### Takeaway
教育サイトで数値の根拠があるのは、①コナーズのRSI(2)（200日線より上・RSI(2)≦5・5日線の上で売る＝新分析ツールですでに使用）、②「上がり方」の研究（少しずつ上がった株の方が上げが続く: Frog in the Pan）、③1日の最大上昇が大きい株は後で劣る（MAX効果、ただし再現性に議論あり）、④上抜けの後の戻り（スローバック）は普通に起きる（約58%）、⑤戦略全体の値動きで金額を変えると暴落を避けやすい（ボラティリティ管理）。時間の手じまい・上抜けの失敗で売るルールは、教育サイトでは主張のみで、数字の根拠は見つからなかった。

### Cited Findings
- **RSI(2)（ChartSchool）**: コナーズは200日SMAで大きなトレンドを判定し、200日線より上でRSI(2)が5以下を買い、5日SMAの上に戻ったら売る。RSI(2)が5を下回った後、50を上回るのを待つというフィルターも紹介 — [StockCharts ChartSchool](https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/rsi-2)
- **Frog in the Pan（Da・Gurun・Warachka, Review of Financial Studies 2014）**: 同じ上昇率でも、小さな上げが毎日続いた株（連続的な情報）は上げが続き、少数の大きな跳ねで上がった株（離散的な情報）は続かない。モメンタムの利益は、連続的な株の5.94%から離散的な株の−2.07%まで単調に下がる（作業論文では6か月保有で8.86%と2.91%）。離散的な情報は売買高・報道・決算サプライズの大きさと重なる — [CFA Institute（要約）](https://rpc.cfainstitute.org/research/cfa-digest/2015/03/frog-in-the-pan-continuous-information-and-momentum-digest-summary)、[原論文](https://www3.nd.edu/%7Ezda/Frog.pdf)
- **MAX効果（Bali・Cakici・Whitelaw）**: 1か月の最大の1日の上昇率が上位10%の株は、その後成績が劣る — [NBER](https://nber.org/papers/w14804)。ただし、7か国で調べると関係が消えたり逆になったりし（米国では期間を変えると消える）、小型株の現象という指摘もある。過剰反応による説明もある — [Gorman ほか（2022）](https://cfr.ivo-welch.info/published/papers/gorman2021could.pdf)
- **52週高値（George & Hwang, Journal of Finance 2004）**: 52週高値への近さは過去の上昇率より将来の成績をよく予測し、長期の反転がない（52週高値に近い株を買い遠い株を売る形で月0.45%の超過） — [Alpha Architect（要約）](https://alphaarchitect.com/2014/11/the-secret-to-momentum-is-the-52-week-high)。楽観的な時期には大きくプラス、悲観的な時期にはマイナス — [Brunel大学の研究](https://bura.brunel.ac.uk/bitstream/2438/31239/1/FullText.pdf)
- **上抜けの戻り（Bulkowski の統計の要約）**: 上への上抜け10,305件（2000年〜）の約58%が上抜けの水準まで戻る。30日平均より多い出来高での上抜けは約70%が戻る（一次資料で未確認）。戻った後に約35%はパターンの下まで下げ続ける — [TradingView（Bulkowski の統計の要約）](https://in.tradingview.com/chart/SPX500/QitTP6fy-Probabilities-of-Retest-Bulkowski-Throwback-Theory)。Bulkowski は「上抜けの向きに5%動く前に反転したもの」を失敗と数える — [LuxAlgo](https://www.luxalgo.com/library/concept/pattern-failure-statistics.md)、[thepatternsite](https://www.thepatternsite.com/tptrends.html)
- ミネルヴィニ: 「上抜けはすぐに機能しなければならない。機能しなければすぐ売る」（日数・値段の決まりは示さず） — [TradingView の売買の振り返り（引用）](https://www.tradingview.com/chart/GOOGL/GElXAR04-Trade-Review-Why-I-Ejected-GOOGL-Before-the-Slide)
- **時間の手じまい**: 決めた期間内に損切りにも目標にも届かない売買を閉じる。期間は過去の勝ちの売買がどれくらいの速さで進んだかで決める。代わりに「動き出す直前に閉じてしまう」こともあるので、時間で閉じた売買を全部記録して見直す — [therighttrader](https://therighttrader.com/learn/risk-management/time-stop)、[BabyPips](https://www.babypips.com/trading/explainer-time-stops-exit-trades-not-working)（どちらも数字の根拠はなし）
- **ボラティリティ管理のモメンタム（Barroso & Santa-Clara, Journal of Financial Economics 2015 "Momentum has its moments"）**: モメンタム戦略の直近の実現の値動きで持ち高を調整し、値動き12%を目標にすると、暴落がほぼ消え、シャープレシオがほぼ2倍になる — [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:116:y:2015:i:1:p:111-120)、[Alpha Architect](https://alphaarchitect.com/avoiding-momentum-crashes/)。ただし後の研究では、先読みを除くと成績が大きく下がったという指摘がある（Liu ほか 2019 の引用） — [Springer（2021）](https://link.springer.com/article/10.1057/s41260-021-00229-x)
- **市場のトレンドのフィルター（Arthur Hill, 2017-02-24）**: 9業種ETF・2000〜2017年、26週の上昇率で上位5を持つ形の最大下落率は、S&P500のフィルターなしで47.41%、ありで19.42% — [StockCharts](https://articles.stockcharts.com/article/articles-arthurhill-2017-02-systemtrader---testing-a-trend-timing-system-and-momentum-rotation-system-for-the-nine-sector-spdrs/)
- 決算をまたぐかどうかは、前の節（TraderLion・investingLive・IBD動画の要約）を参照。

### Inferences
- コナーズのRSI(2)の教育サイトの形（200日線より上・RSI(2)≦5・確認を待つ）は、新分析ツールですでに試して、今の形（50日線＞200日線・RSI(2)≦10・確認を待たない・2%下の指値）の方が良かった。教育サイトから急落の逆張りの新しい改善は出てこない。
- Frog in the Pan と MAX効果は、前回の調査の優先7（恩株ツールの合図を「上がり方」で分ける）の学術的な裏付けになる。新分析ツールでも、同じ日の候補を「RSの高い順」ではなく「上がり方がなめらかな順」で並べる、という別の使い方ができる（新高値V2・ミネルヴィニの候補が4件を超える日だけ効く）。
- Bulkowski の「上抜けの約58〜70%は上抜けの水準まで戻る」は、ミネルヴィニの「すぐ機能しなければ売る」と向きが逆で、上抜けの失敗で売るルールは良い売買も切る恐れが大きい。試すなら「戻り」ではなく「ピボットの数%下で引けた」「5日以内に+5%に届かずピボットの下で引けた」など失敗の定義を絞る必要がある。
- ボラティリティ管理は、新分析ツールで試した「銘柄ごとのATRで金額」「VIXで買わない」「3連敗で止める」とは違い、**ツール全体（4銘柄の資金の動き）の直近の値動き**で1銘柄の金額を変える形で、まだ試していない。ただし学術でも先読みで成績が崩れた例があり、判定の時点を厳密にする必要がある。

### Gaps
- Investopedia の時間の手じまい・上抜けの失敗の解説は検索に出てこず、確認できなかった。教育サイトの時間の手じまいは、どれも数字の根拠がなかった。
- Bulkowski の出来高別の戻りの率（70%）は二次資料のみで一次資料では未確認。

---

## 個別株のレバレッジETF（2倍）の目減り・注意点・使い方のルールと数字（2024〜2026年）

### Takeaway
2025〜2026年の媒体の数字は一致して「個別株の2倍ETFは、方向がはっきりした相場では元の株の2倍近く取れるが、荒れた相場で大きく目減りし、さらに資金調達のコストで毎日の目標にも届いていない」。目減りの理論値は2倍なら年におよそσ²（元の株の年の値動きの2乗）、加えてスワップの資金コストが年8.66%（Direxion）〜20%超（MSTX）。Morningstar の測定では、上げの日は目標より少なく、下げの日は目標より多く動く非対称がある。

### Cited Findings
- **NVDL（2倍NVDA）**: 2025年初めの下げでNVDLは高値から−68%（2025-04-04 が底）、NVDAは約−35%。2025-01-02〜04-30 はNVDL −51%（約70ドル→約35ドル）、NVDA −21%（単純な2倍なら−42%で、約8ポイントが値動きによる目減り）。NVDLが前の高値に戻るのに77取引日。直近12か月はNVDL +110%、NVDA +62%（実質約1.8倍）。横ばいで普通の値動きの相場の目減りは年5〜8%と推定。経費率1.06%＋スワップの資金コスト。「元の株がおおむね一方向に動くときに機能し、ぎざぎざに動くと出血する」「戦術的な道具として扱うべき」「出口を決めたスイング売買なら機能しうる」 — [Yahoo Finance（24/7 Wall St., Omor Ibne Ehsan, 2026-05-25）](https://finance.yahoo.com/markets/options/articles/nvdl-lost-67-percent-early-131558296.html)
- 2026年の年初来はNVDL +11.5%・NVDU（3倍）+11.73%・NVDA +13.78%、1年ではNVDL +9.3%・NVDU +9.12%・NVDA +17.9%（2倍・3倍が1倍に負けた）。一方、NVDLの上場（2022-12-13）以来は+2,405.55%（期間の違う比べ方なので注意）。「2倍は1日の目標であって1年の目標ではない」 — [24/7 Wall St.（Michael Williams, 2026-08-05）](https://247wallst.com/investing/etf/2026/08/05/from-100-to-2021-in-five-years-how-daily-reset-leverage-turns-trends-into-fortunes/)
- **Morningstar の測定（Jeffrey Ptak, 2025-12-03 Firstlinks 掲載）**: TSLL（2倍TSLA）は平均的な日に目標より約4bp少なく、1日の経費（約0.25bp）よりずっと大きい。積み上げると年に約10%（経費を除いても約9ポイント）。上位10本のうち9本が「上げの日は目標より少なく、下げの日は目標より多く」動いた。上場から2025-10-24 までの目標との差は合計約33億ドル。MSTU は上げの日約17bp・下げの日約14bp、MSTX は約17bp・16bp 不足。スワップの資金コストは Direxion で約8.66%、MSTX で年20%超（資産が増えるほど高くなった）。資金コストは経費率に含まれず、スワップの利益と相殺される — [Firstlinks（Morningstar, Jeffrey Ptak）](https://www.firstlinks.com.au/article/leveraged-single-stock-etfs-don-t-work-as-advertised)（元の記事: [Morningstar "These ETFs Had One Job..."](https://morningstar.com/funds/these-etfs-had-one-job-they-didnt-do-it-costing-traders-billions)、403で本文未確認）
- **Barron's（Ian Salisbury, 2025-11-07）**: TSLL は2022年の上場以来、Teslaの上げの日に1.91倍、下げの日に2.12倍を取った。Morningstar の推定で Tesla のファンドの持ち主のコストは7億ドル超、似たファンド全体で約33億ドル。2025年の最初の9か月に新しいレバレッジETFが170本（新しいETFの約4分の1） — [Barron's（Tiger Brokers の転載）](https://www.itiger.com/news/2581833665)
- Morningstar の別の調査（Bryan Armour）: 個別株ETFの中央値は2026年7〜8月までの4年（上場から）で−38%、19%が上場来−75%超、元の株に勝ったのは18%。中央値のファンドは30日平均で純資産の22%が毎日売買されており、1日だけ持つという規制当局の目安は守られていない（検索の要約のみ。本文は403） — [Morningstar](https://www.morningstar.com/funds/these-innovative-etfs-have-been-disastrous-investors)、[Morningstar](https://www.morningstar.com/funds/most-investors-single-stock-etfs-are-best-left-alone)
- 2026年は8月中旬までに米国でレバレッジETFが244本上場（2025年の年間より多い）一方、個別株のレバレッジETFが63本閉鎖（前年は3本）（検索の要約） — [Advisor Perspectives（2026-11-17）](https://www.advisorperspectives.com/commentaries/2026/11/17/leveraged-etf-math-doesnt-work-way-think?topic=income)
- **理論**: レバレッジETFの対数リターンの期待値 ≒ L×元の対数リターン − 資金コスト − L(L−1)/2×σ²。2倍ならL(L−1)/2=1で、目減りは年におよそσ²（例: 年の値動き50%の株なら約25%、30%なら約9%。数値例はこちらの計算）。どの間隔で調整しても同じ形の目減りが出る — [arXiv 2611.01392](https://arxiv.org/pdf/2611.01392)
- SEC: 1日より長い期間の成績は1日の目標と大きく違うことがあり、急で大きな損になりうる — [investor.gov](https://www.investor.gov/publications-research-studies/info-sheets/Leveraged-Inverse-ETFs)

### Inferences
- このリポジトリはすでに「直近1年の実測の目減り（元の株の2倍を毎日つないだ値との差）が年15%未満のETFだけ使う」「上昇の局面だけ使う」を決めており、媒体の数字（目減りは年8〜28%: リポジトリの実測、NVDLの横ばいで5〜8%、TSLLの資金の不足だけで約10%）と大きく食い違わない。
- 媒体から新しく取り込めるのは2点。①**目減りは過去1年の実測ではなく「今の値動きの2乗」で決まる**ので、買う日の元の株の直近の値動き（20〜60日）から予想の目減りを出し、その日に2倍ETFを使うかを決める（保有中に値動きが急に大きくなったら株に乗り換える）形。前回の優先6（同じ向きに動き続けやすいときだけ使う＝自己相関）とは別の物差し。②**上げの日の取り分が少なく下げの日が多い非対称**（TSLL 1.91倍/2.12倍）は、ETFが存在しない期間を「2倍を毎日つないだ値」で作る場合、年の目減りの一定の引き算より下げの局面で厳しく出る。2倍ETFの効果の見積もりが下げの局面で甘くないかを点検できる。
- 個別株の2倍ETFの閉鎖が急増している（2026年は63本）ので、毎週の対応表の見直しで閉鎖の告知も確かめる必要がある（運用の注意で、バックテストの案ではない）。

### Gaps
- Morningstar・etf.com・Seeking Alpha の個別株2倍ETFの記事は本文が403で読めず、数字は Firstlinks・Barron's の転載・検索の要約で確かめた。
- Schwab・Fidelity の個別株レバレッジETFの具体的な使い方の数字（保有日数の目安など）は見つからなかった。媒体はどれも「1日向け・短期の戦術用」と言うだけで、相場の状態や値動きの数値のしきい値は示していない。

---

## 改善案の一覧（24件）と強い案

### Takeaway
媒体の具体的なルールのうち、2つのツールでまだ試していない形は24件挙げられる（下の表）。ただし**媒体の売りのルールの多くは「主張＋事例」で、資金ベースの検証付きはほとんどない**。強い案は、①8週ルールで順張りの売りを止める（新分析ツール）、②恩株を時間で区切ってQQQに移す（恩株ツール、RenMacの40年の研究）、③2倍ETFを元の株の今の値動きで切り替える（新分析ツール、目減りの理論と2025〜2026年の実測）、④ツール全体の値動きで金額を変える（新分析ツール、学術）、⑤クライマックス／最大の1日の下げで2倍前の株を売る（恩株ツール）、⑥上抜けから3週で+20%の株は期限を延ばす（恩株ツール）、⑦候補の並べ方を「上がり方のなめらかさ」にする（新分析ツール）。どれも年率と最大下落率の両方が良くなるとは確かめていないので、すべて「次の検証の案」。

### Cited Findings
（各案の出典は上の4つの節の Cited Findings にある。表の「出典」列は短く書いた。）

#### 恩株ツール（ツール1）の案

| # | 案（具体的なルール） | 出典（媒体・著者・日付） | 証拠の種類 | 示された数字 | 今のデータで検証できるか | すでに試したものとの違い |
|---|---|---|---|---|---|---|
| 1-1 | **クライマックスの売り**: 2倍前の保有で、200日線からの伸びが+70〜100%以上かつ、8日中7日の上げ・上昇中で最大の1日の上げが最大の出来高・出来高を伴う窓開けのどれかが出たら、翌日の寄り付きで売る（または半分売る） | [IBD 2014-04-17（Yahoo SG）](https://sg.finance.yahoo.com/news/200-day-line-serve-last-220100598.html)、[IBD転載（inkl）](https://inkl.com/news/why-the-climax-run-is-top-gun-of-a-sell-signal-axon-triggered-this-sell-rule) | 主張＋事例 | Axon 2004年: 200日線の100%超上→6月までに−63% | できる（日足の始値〜出来高） | 試した出口はすべて「下げで売る」（52週高値から−25〜−50%、200日線割れ、+50%後の50日線割れ、損切りの引き上げ）。**上げの勢いで売る形は未試行**。合図の株は買った時点ですでに伸びているので、「買った時点より伸びが大きくなった」条件が要る |
| 1-2 | **上げ始めから最大の1日の下げで売る**: 買ってから（または恩株になってから）の最大の1日の下げ（率）を更新し、出来高が50日平均以上なら翌日に売る | [IBD転載（inkl）](https://inkl.com/news/when-to-sell-top-stocks-biggest-1-day-point-loss-can-mark-the-top) | 主張＋事例 | 3D Systems 2013年: 約−14%の後、8週で−42% | できる | 値段の水準で売る出口とは違い、その株自身の下げ方の変化で売る。新分析ツールの「出来高2倍の大陰線」（ATRの倍数）とも定義が違う |
| 1-3 | **恩株の時間の出口**: 2倍になった日から12・24・36か月で恩株を売り、代金をQQQに置く | [Barron's 2026-04-06・04-10（RenMac の研究）](https://www.itiger.com/news/2625608557) | 媒体が報じた研究（Russell 3000、1984〜2026年） | 10〜252取引日で2倍の株は36か月劣りやすい。大型株はゆっくり、小型株は急に下げる | できる（台帳97件・157件、恩株の実例） | 恩株の出口は値段の形（52週高値から−25〜−50%、200日線割れ）と買い戻しだけで、**時間の形は未試行**。値段の形はNVDA 2018-10→2020年末 2.64倍などの戻りを失ったが、36か月ならその多くを残せる |
| 1-4 | **2倍の前の分割の利益確定**: +40%で20%を売り、さらに+40%でまた20%（2倍で55.7%を売る決まりは残す、または置き換える） | [Fidelity（Jeffrey Hirsch, ©2012）](https://www.fidelity.com/learning-center/trading-investing/trading/managing-positions) | 主張のみ | 約125%の株数相当を持ちながら元本の約60%を回収（手数料・税を除く） | できる | 試したのは「2倍で全部売る」と今の形。**+40%ごとの段階売りは未試行**。ただし新分析ツールでの+20%利確やリスクリワードの利確は悪化し、恩株ツールは当たり1件の比重が大きいので、年率が下がる見込みが高い |
| 1-5 | **決算の前の扱い**: 合図が決算の5営業日前以内なら決算の翌日まで買いを遅らせる。または保有中、含み益（クッション）÷その株の過去の決算日の平均の値動きが1未満なら、決算前に半分売る | [TraderLion](https://traderlion.com/trading-strategies/hold-through-earnings/)、[investingLive 2026-01-22](https://investinglive.com/stocks/how-to-mitigate-risk-before-earnings-20260122)、IBD動画の要約 | 主張のみ | クッション÷予想の値動き＝残す割合（2倍→50%、4倍→25%） | できる（キャッシュの決算日。予想の値動きはオプションがないので過去の決算日の値動きで代用） | 恩株ツールでは決算は未試行。新分析ツールでは「決算の5営業日前までは買わない」が3組中2組で上回る惜しい候補、「決算前に売る」は悪化 |
| 1-6 | **上抜けから3週で+20%の株は期限を延ばす（8週ルールの応用）**: 買ってから15取引日以内に終値で+20%以上なら、189取引日の期限を252取引日（または期限なし）にする | [IBD 8週ルール（Fool掲示板の転載）](https://discussion.fool.com/t/ibd-8-week-hold-rule/112549) | 主張のみ（「2倍・3倍になりうる」） | 数字なし | できる | 期限は63・126・189・252日を全部の売買に同じに当てただけで、**速く上がった株だけ延ばす形は未試行**。買い増し（+10%で半分を買い足す）とも違う |
| 1-7 | **恩株の出口をATR基準の広いトレーリングにする**: 52週（または最高値）から「42日ATRの何倍」下で恩株を売る | [CXO Advisory 2025-02-07（Zarattini・Pagani・Wilcox）](https://cxoadvisory.com/momentum-investing/all-time-high-trend-following)、[Wilcox & Crittenden 2005](https://www.cis.upenn.edu/~mkearns/finread/trend.pdf) | 学術（コスト込みのバックテスト） | Russell 3000 1991〜2024年、年率15.0%（市場11.2%） | できる | 試したのは一定の率（−25〜−50%）。値動きの大きな株ほど広くなる形は未試行。ただし同じ系統が失敗しているので見込みは低め |
| 1-8 | **恩株が資産の一定割合を超えたら一部を売る**（例: 1つの恩株が資産の40%超で超えた分を売る） | [Motley Fool](https://www.fool.com/investing/how-to-know-when-to-sell-a-stock.aspx) | 主張のみ | 数字なし | できる | 値段の出口とは違う「比重」の出口。根拠がなく、当たりを削るので見込みは低い |
| 1-9 | **強気相場の初めの2年の合図だけ満額**: S&P500が−20%以上の下げの底から2年以内の合図は満額、それ以降は半分 | [TraderLion（8週ルールの条件の二次資料）](https://traderlion.com/trading-strategies/the-8-week-hold-rule/) | 主張のみ（IBD本文で未確認） | 数字なし | できる | ブレッドス・50日線乖離の形は試したが、「強気相場の経過年数」は未試行。根拠が弱い |
| （参考） | 上がり方（なめらかさ）で合図を分ける。数え方の例: FIP＝符号(6か月の上昇率)×(下げた日の割合−上げた日の割合)、直近21日の最大の1日の上げ、2倍になるまでの日数、「65日の上昇率が100%未満」 | [CFA Institute（Frog in the Pan）](https://rpc.cfainstitute.org/research/cfa-digest/2015/03/frog-in-the-pan-continuous-information-and-momentum-digest-summary)、[NBER（MAX効果）](https://nber.org/papers/w14804)、[StockCharts（Arthur Hill）](https://articles.stockcharts.com/article/articles-arthurhill-2017-08-systemtrader---reworking-the-chartcon-momentum-rotation-strategy---cut-your-profits-and-dont-worry-about-stops--/) | 学術 | 連続的 5.94% vs 離散的 −2.07% | できる | **前回の優先7と同じ**（重複のため件数に数えない）。今回は学術の数字と具体的な数え方を足した。「短期間で2倍」の探索（3か月で+50%など）とも近いので、その結果と照らす |

#### 新分析ツール（ツール2）の案

| # | 案（具体的なルール） | 出典（媒体・著者・日付） | 証拠の種類 | 示された数字 | 今のデータで検証できるか | すでに試したものとの違い |
|---|---|---|---|---|---|---|
| 2-1 | **8週ルールで順張りの売りを止める**: ミネルヴィニ・新高値V2で、買ってから15取引日以内に終値で+20%以上なら、買った週から8週（40取引日）は「反転足の半分売り・かぶせ線・50日線割れ」を使わない（損切り15%と、終値が買値を下回った場合は売る） | [IBD 8週ルール（Fool掲示板の転載, 2025-01-22）](https://discussion.fool.com/t/ibd-8-week-hold-rule/112549) | 主張のみ | 数字なし（10週線までの押しは普通） | できる（日足） | オニールのルール一式の中で8週ルールを使った（単独・追加・置き換え）が、**今の売りの合図を一定期間止める形は未試行**。順張りに売りを足す55通りは通過0で、今の売りが早すぎる可能性がある |
| 2-2 | **上抜けの失敗で早く売る**: ミネルヴィニで、上抜けから5取引日以内に終値がピボットの3%下を下回り、その間に+5%に届いていなければ翌日に売る | [ミネルヴィニの引用（TradingView）](https://www.tradingview.com/chart/GOOGL/GElXAR04-Trade-Review-Why-I-Ejected-GOOGL-Before-the-Slide)、[Bulkowski の失敗の定義（LuxAlgo）](https://www.luxalgo.com/library/concept/pattern-failure-statistics.md) | 主張のみ＋統計（逆向きの根拠もあり） | 上抜けの約58%（出来高が多いと約70%）は上抜けの水準まで戻る | できる | 損切りの幅（8・10%）は全部の売買に同じに当てただけ。**上抜け直後の期間だけの条件付きの売りは未試行**。戻りは普通に起きるので、良い売買を切る恐れ |
| 2-3 | **オニールの7週ルール**: 10日線の上を7週（35取引日）守ってきた順張りの保有だけ、10日線の割れ（10日線の下で引け、翌日に前日の安値を下回る）で売る。それ以外は今の50日線のまま | [Morales & Kacher（O'Reilly 抜粋）](https://www.oreilly.com/library/view/trade-like-an/9780470616536/9780470616536_using_moving_averages_as_sell_guides.html) | 主張のみ | 数字なし | できる | 「10日線割れ」を全部の保有に当てる形は試して悪化（年率15.7%、今のルール26.4%）。**10日線を守ってきた株だけに当てる条件付きは未試行** |
| 2-4 | **上げ始めから最大の1日の下げで売る**: 順張りの保有で、買ってからの最大の1日の下げ（率）を更新し、出来高が50日平均以上なら翌日に売る（または半分） | [IBD転載（inkl）](https://inkl.com/news/when-to-sell-top-stocks-biggest-1-day-point-loss-can-mark-the-top) | 主張＋事例 | 3D Systems −14%→8週で−42% | できる | 出来高2倍の大陰線（ATRの1.5倍）・窓を開けて下げる（2%・出来高1.5倍）は試した。**その株の上げの中での相対的な最大の下げは未試行**だが、同じ系統が通らなかったので見込みは低め |
| 2-5 | **クライマックスで半分売る**: 順張りの保有で200日線から+70%以上、かつ上昇中で最大の1日の上げが上昇中で最大の出来高、または8日中7日の上げ | [IBD 2014-04-17（Yahoo SG）](https://sg.finance.yahoo.com/news/200-day-line-serve-last-220100598.html) | 主張＋事例 | Axon −63% | できる | 「25日線乖離+20%」「出来高急増の天井」は試して通らず。200日線基準＋上げの日の条件の組み合わせは未試行だが近い |
| 2-6 | **時間の手じまい**: 順張りで買って20取引日経っても終値が+5%に届かなければ翌日に売り、空いた枠で次の合図を買う | [therighttrader](https://therighttrader.com/learn/risk-management/time-stop)、[BabyPips](https://www.babypips.com/trading/explainer-time-stops-exit-trades-not-working) | 主張のみ | 数字なし | できる | 順張りには時間の手じまいがない（50日線・かぶせ線・損切りのみ）。**未試行** |
| 2-7 | **ツール全体の値動きで金額を変える（ボラティリティ管理）**: ツールの資金の直近63〜126日の実現の値動き（またはSOXの値動き）が目標（例: 年30%）を超えたら、1銘柄の金額を25%×(目標÷実現)に下げ、残りはQQQ以外（短期国債）に置く | [Barroso & Santa-Clara（JFE 2015）](https://econpapers.repec.org/RePEc:eee:jfinec:v:116:y:2015:i:1:p:111-120)、[Alpha Architect](https://alphaarchitect.com/avoiding-momentum-crashes/)、Zarattini ほか（30%目標） | 学術（ただし後の研究で崩れた例あり） | 暴落がほぼ消え、シャープレシオがほぼ2倍 | できる（資金の日々の記録・SOX） | 試したのは銘柄ごとのATRで金額、VIX・市場の判定で買わない、3連敗で止める、損が続いたら金額を減らす。**ツール全体の値動きでの金額調整は未試行** |
| 2-8 | **2倍ETFを元の株の今の値動きで切り替える**: 買う日に元の株の直近20〜60日の値動きσから予想の目減り（σ²×保有見込み日数÷252＋資金コスト）を出し、しきい値以上なら元の株で買う。保有中にσが急に大きくなったら株に乗り換える | [arXiv 2611.01392（目減りの式）](https://arxiv.org/pdf/2611.01392)、[Yahoo/24/7 2026-05-25（NVDL）](https://finance.yahoo.com/markets/options/articles/nvdl-lost-67-percent-early-131558296.html)、[Firstlinks（Morningstar Ptak）](https://www.firstlinks.com.au/article/leveraged-single-stock-etfs-don-t-work-as-advertised) | 理論＋媒体の実測 | NVDL −68% vs NVDA −35%（2025年初め）、2倍の目減り≒σ²/年 | できる（日足・2倍ETFの実測の価格） | 今は「直近1年の実測の目減り15%未満」「上昇の局面だけ」。前回の優先6は「同じ向きに動き続けやすいとき（自己相関）」。**今の値動きで日々切り替える形は未試行** |
| 2-9 | **2倍ETFの合成の値を非対称にして点検する**: ETFがない期間の2倍の値を、上げの日×1.91・下げの日×2.12（TSLLの実測）など非対称にして、2倍ETFの効果が下げの局面で甘くないかを確かめる | [Barron's（Ian Salisbury, 2025-11-07）](https://www.itiger.com/news/2581833665)、[Firstlinks（Morningstar Ptak）](https://www.firstlinks.com.au/article/leveraged-single-stock-etfs-don-t-work-as-advertised) | 媒体の実測 | 上位10本中9本が上げの日に少なく下げの日に多い。Direxionの資金コスト約8.66% | できる | 点検（ルールは変えない）。今は実測の年の目減りを一定に引いている |
| 2-10 | **決算前のクッションで半分に**: 保有中、含み益÷その株の過去の決算日の平均の値動き＜1なら決算前日に半分売る（1以上なら持つ） | [investingLive 2026-01-22](https://investinglive.com/stocks/how-to-mitigate-risk-before-earnings-20260122)、[TraderLion](https://traderlion.com/trading-strategies/hold-through-earnings/) | 主張のみ | 残す割合＝クッション÷予想の値動き | できる（決算日・過去の決算日の値動き） | 「決算前に売る」（全部）は悪化。**クッションの小さい保有だけ減らす形は未試行**。ただし「決算をまたいだ売買の方が良い」結果があるので見込みは低め |
| 2-11 | **候補の並べ方を「上がり方のなめらかさ」にする**: 同じ日の新高値V2・ミネルヴィニの候補を、RSの高い順ではなくFIP（下げた日の割合−上げた日の割合）の小さい順に並べる | [CFA Institute（Frog in the Pan）](https://rpc.cfainstitute.org/research/cfa-digest/2015/03/frog-in-the-pan-continuous-information-and-momentum-digest-summary) | 学術 | 連続的 5.94% vs 離散的 −2.07% | できる | 並べ方は「RSの高い順」「期待値の高い順」を試した。**なめらかさの順は未試行**（恩株ツールの優先7とは使い方が違う） |
| 2-12 | **候補の並べ方を「52週高値への近さ」にする**（同じ日に候補が多いとき） | [Alpha Architect（George & Hwang）](https://alphaarchitect.com/2014/11/the-secret-to-momentum-is-the-52-week-high) | 学術 | 月0.45%の超過、長期の反転なし | できる | 未試行。ただし新高値V2は全部2年高値なので、効くのは押し目・急落の底の候補だけで、逆張りには向きが合わない可能性 |
| 2-13 | **2倍ETFの閉鎖の確認**: 週次の対応表の見直しで、ETFの閉鎖・上場廃止の告知を確かめる | [Advisor Perspectives 2026-11-17](https://www.advisorperspectives.com/commentaries/2026/11/17/leveraged-etf-math-doesnt-work-way-think?topic=income) | 媒体の集計 | 2026年に個別株レバレッジETFが63本閉鎖（前年3本） | 運用の点検（バックテストではない） | 未対応かは要確認 |
| 2-14 | **上抜けの直後に買わず、戻りを指値で待つ**（上抜けの水準まで戻ったら買う） | [Bulkowski の統計（TradingView）](https://in.tradingview.com/chart/SPX500/QitTP6fy-Probabilities-of-Retest-Bulkowski-Throwback-Theory) | 統計（二次資料） | 約58〜70%が戻る | できる | 「ピボットから離れた買いを見送る・指値で待つ」は試した。**近い（重複に近い）** |

#### 両方のツール

| # | 案 | 出典 | 証拠の種類 | 示された数字 | 検証 | 違い |
|---|---|---|---|---|---|---|
| 3-1 | **「売りを止める」方向の点検**: 両方のツールで、今の売りの合図（恩株ツールの−30%・189日、新分析ツールの順張りの売り）が、後で大きく上げた株をどれだけ早く降ろしたかを台帳で数える（8週ルール・RenMacの「大型株はゆっくり下げる」の確かめの前段） | [Motley Fool 2025-07-09](https://www.fool.com/investing/2025/07/09/motley-fool-ceo-selling-winners-too-soon-is-invest/)、IBD 8週ルール | 主張 | NVDA 2010〜14年 +12% → その後+33,000% | できる | 点検（ルールは変えない） |

### Inferences
- **件数**: 恩株ツール 9件（1-1〜1-9）、新分析ツール 14件（2-1〜2-14）、両方 1件 → 24件（参考の「上がり方」は前回の優先7と重複のため除く。2-14 は重複に近い）。
- **媒体の数字の多くは「事例」**: IBD・Fidelity・Motley Fool の売りのルールは、どれも資金で回した成績を示していない。資金ベースの数字があるのは、学術（Frog in the Pan・ボラティリティ管理・最高値のトレンド）、媒体が報じた研究（RenMac）、Arthur Hill 氏のバックテスト、Morningstar の2倍ETFの測定だけ。

#### 強い案（証拠があり、検証でき、まだ試していない）

1. **2-1 8週ルールで順張りの売りを止める（新分析ツール）** — 理由: 「売りを足す」55通りがすべて通らなかった（今の売りが早すぎる疑い）のに、「売りを止める」形はまだ試していない。IBDの長年のルールで、日足だけで判定でき、`opt2` 1本で確かめられる。8週＝40取引日、+20%＝15取引日以内、の近い値（+15〜25%、6〜10週）でも崩れないかを見る。
2. **1-3 恩株の時間の出口（恩株ツール）** — 理由: RenMac の40年（1984〜2026年）・Russell 3000 の研究が「急に2倍になった株は36か月劣る」「大型株はゆっくり下げる」と示し、恩株はまさにその株。値段の出口が失敗した原因（大きな戻りを失う）を、時間の出口なら避けられる可能性がある。台帳97件・157件と2015年以降の恩株の実例で、12・24・36か月を比べられる。少ない売買の判定手順（2026-12-07 の `robust()`）を通す。
3. **2-8 2倍ETFを元の株の今の値動きで切り替える（新分析ツール）** — 理由: 目減り≒σ²という理論と、NVDLの2025年初め（−68% vs −35%）、TSLLの非対称（1.91倍/2.12倍）、24/7の「ぎざぎざだと出血」という2025〜2026年の実測が一致する。今の決まり（過去1年の実測の目減り）は「その時の値動き」に反応しない。前回の優先6（自己相関）とは別の物差しなので、両方を比べられる。
4. **2-7 ツール全体の値動きで金額を変える（新分析ツール）** — 理由: 学術の根拠（JFE 2015、暴落がほぼ消えシャープほぼ2倍）があり、銘柄ごとのATR・VIX・連敗とは違う、まだ試していない物差し。最大下落率を下げる見込みが一番ある。ただし先読みで崩れた例があるので、前日までの資金だけで判定する。
5. **1-1＋1-2 クライマックス／最大の1日の下げで2倍前の株を売る（恩株ツール）** — 理由: 恩株ツールの出口で「上げの勢いで売る」形は未試行で、IBDが長く使う合図。2倍に届かず189日で売る・−30%で損切りする売買（台帳で多数）の損を減らせるかを見る。ただし根拠は事例のみで、2倍になる売買を切る恐れがあるので、台帳でまず向きを確かめる。
6. **1-6 3週で+20%の株は期限を延ばす（恩株ツール）** — 理由: 8週ルールと同じ考え（速く上がった株は大きな勝ち株になりやすい）で、189日で切られた後に2倍になった例があれば効く。台帳で「15日以内に+20%」の売買の、189日以降の値動きを数えれば数時間で向きが分かる。
7. **2-11 候補の並べ方を上がり方のなめらかさにする（新分析ツール）** — 理由: Frog in the Pan は学術で強い根拠があり（5.94% vs −2.07%）、恩株ツールの優先7とは別の使い方。同じ日に候補が枠を超える日だけに効くので、悪化しても影響は小さい。

#### 見込みが低い・重複に近いと判断したもの
- 1-4（+40%ごとの段階売り）・2-5（クライマックスで半分）・2-4（最大の1日の下げ）・2-10（クッションで半分）・2-14（戻りを待つ）は、同じ系統の形（利益確定・売りの合図・決算前に売る・指値で待つ）がこのリポジトリで悪化しているので、優先は下げる。
- Arthur Hill 氏の「10%の利益目標」「S&P500のトレンドで買う」、IBDの「7〜8%の損切り」「10週線の週の終値の割れ」、Fidelity の「伸びすぎたら2/3・1/3に減らす」は、それぞれ「リスクリワードの利確」「市場全体の判定」「早い損切り」「週足: 終値が10週線割れ」「乖離率で減らす」として試し済み。

### Gaps
- どの案も、このリポジトリの採用の基準（4つの期間すべてで年率と最大下落率の両方が今のルールより良い）で確かめていない。
- 恩株ツールは2015年以降の売買が約16回と少ないので、1-1〜1-9 はまず台帳（97件・157件、S&P500の外・2000〜2014年に広げた台帳）で向きを見てから資金で回す必要がある。
- 2-8・2-9 は、2倍ETFの上場前の期間の作り方（元の株の2倍を毎日つないだ値から実測の目減りを引く形）に依存する。ETFの実際の価格がある期間（多くは2022年以降）だけで比べると期間が短い。
