# 大勝ち銘柄（モメンタム・52週高値・売上成長）とレバレッジETFスイングの具体的な売買ルール（実績のあるトレーダー・学術研究・発信者の検証、2020〜2026）

調査日: 2026-12-07。証拠の種類は次の記号で区別する。
- 【実績】本人の実口座の成績（大会の口座照合・インタビュー本での申告。監査済みかどうかも書く）
- 【学術】学術論文のバックテスト
- 【発信者】ブログ・Substack・TradingView・Reddit・GitHub などの個人のバックテスト
- 【解説】二次情報（まとめ記事・要約）。原典で未確認

注意: 検索結果の要約を経由した数字は、原典の表を自分で確認できていないものがある。その場合は本文に「原文未確認」と書いた。

---

## 1. 大勝ち銘柄の利確・手仕舞い（2倍で一部売り vs 移動平均トレール vs 強さの中で売る vs 時間切れ）

### Takeaway
実績のあるモメンタム系トレーダー（Kullamägi、Minervini）は「早めに一部を売って損益分岐に逃げ、残りは10日・20日移動平均の終値割れで手仕舞う」形で、「残りを永久に持つ」形の人はいない。学術面では「52週高値に近いこと」による上昇は長期で反転しないが、過去リターン（6か月+100%のような）による上昇は長期で反転する、という結果があり、恩株ツールの「残りを永久保有」は「52週高値から大きく離れたら売る」形の出口と比べる価値がある。

### Cited Findings

**Kristjan Kullamägi（Qullamaggie）— 【実績】（インタビュー本で申告、監査なし）**
- 口座の推移（『Market Wizards: The Next Generation』Schwager & Coyle, 2026, 第1章で報告された数字。Complete Trader's Edge は口座明細を監査していないと明記）: 2011年春 約$5,000 → 2020年1月 $3.5M → 2020年12月 $36M（1年で約1,000%）→ 2021年11月 $105M → 2022年半ば 約$45M（ピークから約$60M減）。2024年の自己評価は「D-minus」 — [CTE Research Sheet (PDF)](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)
- 勝率は本人推定で25〜30%。同シートの計算では、勝率27%・損失1R固定なら平均利益が約2.7R未満だと期待値はマイナス。だから「最初の強さで売らず、移動平均でトレールする」ことが必要、と解説 — [CTE Research Sheet (PDF)](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)
- リスク管理の4つの決まり: (1) 1回のリスクは口座の0.5%以下、上限1%、(2) 損切りはエントリー日の安値、(3) その日の安値までの距離が平均の1日の値幅（ADR/ATR）1つ分より遠ければ見送る（損切り幅を広げも狭めもしない）、(4) 3〜5日目に一部利確→損切りを建値へ→残りは10日または20日移動平均の「終値割れ」で手仕舞い（どちらを使うかは株の伸び具合で決める） — [CTE Research Sheet (PDF)](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)
- 一部利確の量は「3分の1〜2分の1」と二次情報で一致（本人の一次資料での固定比率は確認できず） — [Stonks Capital (Substack, 2025-02-17)](https://stonkscapital.substack.com/p/modeling-kullamagi-part-2-momentum)、[SozAI 書き起こし](https://sozai.app/transcript/qullamaggie-swing-trading-school/index.md)
- 2022年の大きな損失は、自分の相場判定（指数の10日線が20日線より上で両方上向き＝買ってよい）を無視して買い続けたため。本人は「ルールを守っていれば損失の90%は避けられた」と推定。以後、10日線が下向きになったら、損切りを待たずに株数を減らし信用取引をやめる。また「特に良い期間の後に大きなドローダウンが来る」と自覚 — [CTE Research Sheet (PDF)](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)
- ブレイクアウトの保有期間は「3〜5日、トレール部分はそれより長い」。対象は1・3・6か月の上昇率が上位1〜2%の銘柄 — [CTE Research Sheet (PDF)](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)

**Kullamägi手法の発信者バックテスト — 【発信者】**
- Stonks Capital（Niv Goren, 2025-02-17）: 1・3・6・12か月の上昇率上位＋約30%以上の上昇＋もみ合い上放れ、SPYが140日EMAより上のときだけ買う。2007年末〜2025年、2,382回の取引で CAGR 19%、最大ドローダウン −21%。「3日後に売る」出口は成績が悪く、移動平均トレールを採用。損切りを1ATRにすると成績が悪く、もっと広くした。AI使用の記載なし — [Stonks Capital](https://stonkscapital.substack.com/p/modeling-kullamagi-part-2-momentum)
- Financial Wisdom TV（2026-11更新）: 過去12か月の上昇率上位100銘柄から58件のブレイクアウトを選び、一部利確なしで「ADR>10%なら10日EMA終値割れ、ADR<10%なら20日EMA終値割れ」で手仕舞い。平均初期リスク約3%、平均リターン約62%、平均の利益/リスク比20倍超。ただし「後から勝った銘柄だけを選んだ」生存者バイアスを本人も認めており、失敗した同型の形は数えていない — [Financial Wisdom TV](https://www.financialwisdomtv.com/post/qullamaggie-breakout-setup-case-study-what-the-top-100-winning-stocks-reveal)

**Mark Minervini — 【実績】（大会の口座照合、GIPS監査ではない）**
- U.S. Investing Championship: 1997年 +155%で優勝、2021年 $1M以上部門で +334.8%（大会記録） — [PR Newswire 2022-01](https://prnewswire.com/news-releases/stock-trader-wins-us-investing-championship-a-second-time--breaks-record-301466652.html)、[Business Wire](https://www.businesswire.com/news/home/20220124005241/en/2021-United-States-Investing-Championship-Winners-%E2%80%94-Minervini-Smashes-Record)
- この大会は「実際の資金・口座明細で照合」だが監査済みの合成成績ではない、という評価 — [CTE Research · Real-Money Records](https://completetradersedge.com/?p=234478)
- 売りの決まり（二次情報、原典未確認）: 利益/リスク比はおおむね3:1以上、初期リスクの2〜3倍の利益で一部を売る（例: リスク4%なら8〜12%で一部売り）、強さの中で一部を売る — [TradingView: Minervini's Specific Exit Criteria](https://my.tradingview.com/chart/COIN/dRQXnzm3-Minervini-s-Specific-Exit-Criteria)、[TradingView: Minervini's Trade Management and Exit Strategies](https://www.tradingview.com/ideas/exitsignals)
- 著書『Trade Like a Stock Market Wizard』に「移動平均を売りの目安に使う（Using Moving Averages as Sell Guides）」節がある（内容の具体的な日数は未確認） — [O'Reilly](https://www.oreilly.com/library/view/trade-like-an/9780470616536/9780470616536_using_moving_averages_as_sell_guides.html)
- 「20〜25%で利確」は Minervini ではなく O'Neil の決まりとする資料があり、出典が食い違う — [ChartMill: Sell Rules for Growth Stocks](https://www.chartmill.com/documentation/trading-and-investing/methodologies/524-Sell-Rules-for-Growth-Stocks-When-to-Get-Out)

**William O'Neil / IBD — 【解説】（著書『How to Make Money in Stocks』の決まりの二次情報）**
- 8週間保有ルール: 正しいブレイクアウトから3週間以内に買値から20%以上上げた銘柄は、最低8週間持つ（ブレイクアウトの週を1週目と数える）。O'Neil が1960年代初めに Certain-Teed で早売りした経験から作った。下降相場では使わない、とする解説もある — [TraderLion](https://traderlion.com/trading-strategies/the-8-week-hold-rule/)、[inkl / IBD](https://inkl.com/news/how-to-invest-8-week-hold-rule-helps-latch-on-to-big-winners)
- 通常は20〜25%で利確、損切りは最大8% — [ChartMill](https://www.chartmill.com/documentation/trading-and-investing/methodologies/524-Sell-Rules-for-Growth-Stocks-When-to-Get-Out)

**52週高値と長期の反転 — 【学術】**
- George & Hwang (2004, Journal of Finance): 52週高値への近さは、過去リターンより将来リターンをよく予測し、その上昇は長期で反転しない。過去リターン型モメンタム（Jegadeesh-Titman型）の短期の上昇と長期の反転は別の現象。52週高値への近さは、過去リターンが極端かどうかに関係なく予測力がある — [George & Hwang 論文PDF](https://www.bauer.uh.edu/tgeorge/papers/gh5-paper.pdf)
- 同著者は長期の反転を「含み益に対する課税で売れない（ロックイン）」効果で説明（5年安値比率） — [George & Hwang 論文PDF](https://www.bauer.uh.edu/tgeorge/papers/gh5-paper.pdf)
- 批判: 米国データのデータマイニングの懸念、Jegadeesh-Titman型との違いは想定より大きい — [Erasmus 修士論文](https://thesis.eur.nl/pub/35581/Staak-D.-van-der-372681-.pdf)

### Inferences
- 恩株ツールの「2倍で55.7%売って残りを永久保有」は、調べた実績者の誰とも違う。実績者は全員、残りを移動平均（10日・20日、Minervini も移動平均）でトレールしている。ただし彼らは保有数日〜数週間の短期売買で、恩株ツールは数か月〜年の保有なので、同じ10日・20日線ではなく、もっと長い線（50日線、または週足10週線）に置き換えて比べるのが妥当と考える。
- **検証案1-A（残りの出口）**: 2倍で一部売った後の残りを (a) 永久保有（今のルール）、(b) 50日線の終値割れで売る、(c) 52週高値から −X%（例 −25%/−35%/−50%）離れたら売る、(d) Financial Wisdom TV のように値動きの大きさで線を変える（ADR大なら短い線）、の4つで比べる。(c) は George & Hwang の「52週高値に近いときだけ上昇が続く」に沿った出口で、新しい組み合わせ。課税口座なので、売ると20.315%の税がかかり複利が減る点を同じ計算に入れる必要がある。
- **検証案1-B（2倍到達前のトレール）**: 今は2倍に届くまで −30%の固定損切りと189日の時間切れだけ。+50%以上まで上がった後に損切りを「建値」または「50日線割れ」に引き上げる形を試す（Kullamägi の「一部利確後に損切りを建値へ」の長期版）。2026年に半導体・メモリで多かった「上がってから −30%まで戻る」損失を減らせるかを見る。ただし過去に試して見送った「−8〜−15%のきつい損切り」とは違い、含み益がある場合だけ上げる点が新しい。
- **検証案1-C（O'Neil の8週間ルールの逆の使い方）**: 「買って3週間以内に+20%以上上げた信号は189日の時間切れを延長し、上げなかった信号は早めに切る」形。速く上がった信号ほど大勝ちしやすい、という O'Neil の主張を、恩株ツールの約16件で確かめる（件数が少ないので、S&P500全体の同条件の信号で数を増やす必要がある）。
- Kullamägi の勝率25〜30%でも勝てる理由は「平均利益が約2.7Rより大きい」こと。恩株ツールは −30%損切りに対して2倍（+100%）で一部利確なので、利益/リスク比は約3.3R。勝ち信号が「2倍で一部売ってから更に伸びる」かどうかで期待値が大きく変わるので、上の1-Aが最も影響が大きいと推測する。

### Gaps
- Kullamägi・Minervini の売りの決まりを、数か月〜年の保有期間に引き伸ばした形の検証は見つからなかった（全員が短期売買の形）。
- Minervini の売りの決まり（何%で何割売るか）を一次資料（著書の本文）で確認できなかった。二次情報どうしで食い違いがある。
- Stan Weinstein（30週線の段階分析）、Mark Ritchie、Leif Soreide の出口ルールと数字は今回の検索の範囲で確認できなかった。
- ATRシャンデリア（高値から ATR×3 など）を大勝ち銘柄の出口に使った検証の数字は見つからなかった。
- 「AIツールで検証した」と明記した発信者の、出口の比較（2倍一部売り vs トレール）は見つからなかった。Stonks Capital・Financial Wisdom TV ともにAIの使用は書いていない。

---

## 2. すでに6か月で+100%上げた銘柄のエントリー改善と、上昇が続くかの証拠（モメンタムの急落・反転・質のフィルター）

### Takeaway
学術研究では、「少しずつ毎日上げた（連続的な情報）」銘柄の勢いは続き、「数日の大きな窓開けで上げた（離散的な情報）」銘柄の勢いは続かない（Frog in the Pan）。Clenow も「直近90日に1日15%超の動きがあった銘柄は除く」というほぼ同じ除外ルールを使う。恩株ツールの「6か月+100%」の信号を、この上がり方で分けて比べるのが最も具体的な改善案。

### Cited Findings
- **Frog in the Pan（Da, Gurun & Warachka）— 【学術】**: 投資家は「頻繁で少しずつの変化」には反応が遅れ、「まれで劇的な変化」には注意を払う。情報の離散度（ID）＝過去リターンの符号 ×（下げた日の割合 − 上げた日の割合）。6か月保有のモメンタムの利益は、連続的な情報の銘柄で 5.94% から、離散的な情報の銘柄で −2.07% まで単調に下がる。連続的な情報の後の勢いはより長く（約8か月）続く（数字は Alpha Architect の要約経由、原文未確認） — [Alpha Architect: Frog in the Pan](https://alphaarchitect.com/frog-in-the-pan-identifying-the-highest-quality-momentum-stocks/)
- **Clenow『Stocks on the Move』のルール — 【解説】**: S&P500全銘柄、順位は「90日の対数回帰の傾き×R²」（値動きの大きさで調整した勢い）、100日線より下の銘柄は除外、**直近90日に1日15%超の動きがあった銘柄は除外**、S&P500が200日線より上のときだけ新規買い、毎週水曜に入れ替え（本では株数の調整は隔週）、10〜30銘柄 — [TuringTrader: Clenow's Stocks on the Move](https://turingtrader-com.web.app/portfolios/clenow-stocks-on-the-move)、[QuantConnect forum](https://www.quantconnect.com/forum/discussion/10493/andreas-clenow-momentum-strategy-using-framework-from-stocks-on-the-move-book/)
- **Kullamägi の見送りルール — 【実績者の申告】**: その日の安値までの距離が平均の1日の値幅1つ分より遠ければ見送る。ブレイクアウトは「上げ→横ばい（1〜3週間）→上げ」の階段状で、横ばいの上放れで買う — [CTE Research Sheet (PDF)](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)
- **モメンタムの急落（Daniel & Moskowitz, JFE 2016, 122(2):221-247）— 【学術】**: モメンタムの急落は「パニック状態」＝市場が下げた後で市場の変動が大きいときに起き、市場の反発と同時に起きる。原因は過去の負け組（空売り側）が持つオプションのような上昇力に高い対価が付くこと。期待リターンと変動から持ち高を動かす戦略は、静的なモメンタムのアルファとシャープ比をほぼ2倍にする。複数の期間・海外市場・他の資産でも頑健 — [NBER w20439](https://www.nber.org/papers/w20439)、[RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:122:y:2016:i:2:p:221-247)
- **2009年の急落 — 【学術の要約】**: モメンタム戦略は2009年に3か月で73%超を失った。Barroso & Santa-Clara の標本は1927〜2011年 — [UNSW BusinessThink](https://www.businessthink.unsw.edu.au/articles/next-wave-yes-momentum-investing-can-be-rewarding)
- **決算後の漂流と売上のサプライズ（Jegadeesh & Livnat, FAJ 2006, 62(2)）— 【学術】**: 利益のサプライズと売上のサプライズが同じ向きで極端な会社は、発表後の四半期に有意に高い超過リターン。売上のサプライズは利益のサプライズが続く会社を見分ける — [CFA Institute FAJ](https://rpc.cfainstitute.org/research/financial-analysts-journal/2006/post-earnings-announcement-drift-the-role-of-revenue-surprises)、[RePEc](https://ideas.repec.org/a/taf/ufajxx/v62y2006i2p22-34.html)
- 同じ著者の作業論文では、売上のサプライズ後の漂流は**小型株では有意だが大型株では有意でない**（大型株では次の決算発表のときに出る程度） — [Livnat 作業論文PDF](https://pages.stern.nyu.edu/~jlivnat/JAE%20submission.pdf)
- 季節差の粗利益のサプライズは、売上のサプライズの予測力をほぼ包含する — [Gross Profit Surprises (LMU)](https://cba.lmu.edu/media/lmucollegeofbusinessadministration/undergrad/Gross%20Profit%20Surprises.pdf)
- 決算後の漂流は、研究開発の多い会社・赤字の会社・第4四半期で弱い（Kama 2009） — [Kama (Tel Aviv Univ.)](https://en-coller.tau.ac.il/sites/coller-english.tau.ac.il/files/RP_140_Kama.pdf)
- **52週高値への近さ**は過去リターンが極端かどうかと関係なく予測力があり、長期で反転しない（上の1章を参照） — [George & Hwang 論文PDF](https://www.bauer.uh.edu/tgeorge/papers/gh5-paper.pdf)

### Inferences
- **検証案2-A（上がり方のフィルター、新しい観点）**: 恩株ツールの信号（6か月+100%・52週高値・売上+10%）を、(a) 6か月の上げのうち上位数日の寄与（または Frog in the Pan の ID 値）、(b) Clenow 型の「直近90日に1日+15%超の日があるか」で2群に分け、2倍到達率・−30%損切り率・年率・最大下落率を比べる。2026年に半導体・メモリで多かった −30%損切りの信号が「決算・ニュースの大きな窓開けで急に上がった」型に偏っていれば、このフィルターで避けられた可能性がある（推測。データで確認が必要）。見送りでなく「離散型は買う金額を半分にする」形も試す。
- **検証案2-B（買うタイミング）**: 過去に「信号後に −5〜−40%の押しを待つ」は試して見送り済み。新しい形として Kullamägi 型の「信号後の横ばい（例: 5〜15日の値幅が縮む）を上放れた日に買う」を試す。待っても押さずに上がる銘柄を取り逃がす点は押し待ちと同じなので、取り逃がし率も記録する。
- **検証案2-C（売上の条件の質）**: 今の条件は「売上の前年比 ≥10%」という水準。Jegadeesh & Livnat の「売上と利益のサプライズが同じ向き」に変えたいが、S&P500は大型株なので漂流は弱いという結果がある。むしろ粗利益の伸び（季節差）を足す方が根拠がある。ただし予想値（コンセンサス）のデータは無料で取りにくいので、実際の売上・粗利益の前年差だけで作れる形に限る。
- Daniel & Moskowitz の急落は主に「空売り側（負け組）の反発」によるもので、恩株ツールのような買いだけの形では影響は小さいと考える。ただし「市場が大きく下げた後の反発局面では、勝ち組より負け組が上がる」ことは、テーマ株の順位（相対力の高い順）で買うスイングツールの成績の悪化要因になりうる（推測）。

### Gaps
- 「6か月で+100%以上」という極端な勝ち組に限った、その後の継続・反転の学術的な数字は見つからなかった。
- 質のフィルター（収益性・アクルーアル）をモメンタムの大勝ち銘柄に組み合わせた具体的な数字は今回の検索で確認できなかった。
- 決算予想の上方修正（earnings revisions）の効果の数字は今回は調べきれなかった。
- Frog in the Pan の数字は要約サイト経由で、論文原文の表を確認していない。

---

## 3. ポジションサイズ（値動きで量を決める・ATRサイズ・ケリー分数・モメンタム枠とQQQのリスクパリティ）と年率・最大下落率への影響

### Takeaway
「直近の値動きが大きいときは持つ量を減らす」形は、モメンタムについては学術的に最も強い証拠がある（Barroso & Santa-Clara: 急落をほぼなくしシャープ比をほぼ2倍、Daniel & Moskowitz も同様）。ただし市場全体の値動き調整（Moreira & Muir）は、後の検証で実際の運用では効果が弱く、最大下落率が大きくなる例もある。モメンタムは例外的に効果が残った側。

### Cited Findings
- **Barroso & Santa-Clara「Momentum has its moments」(JFE 2015, 116(1):111-120) — 【学術】**: モメンタムのリスクは時期で変わり予測できる。直近6か月の日次リターンの実現分散で持ち高を調整すると、急落をほぼなくし、シャープ比をほぼ2倍にする — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:116:y:2015:i:1:p:111-120)、[UNSW BusinessThink](https://www.businessthink.unsw.edu.au/articles/next-wave-yes-momentum-investing-can-be-rewarding)
- 「安全な月の後」のモメンタムのシャープ比は約1.7、「危険な月の後」は0.28（Barroso 本人のCFA Institute ブログ） — [CFA Institute Enterprising Investor 2018](https://blogs.cfainstitute.org/blog/2018/01/17/timing-the-market-momentum-and-beyond)
- **Daniel & Moskowitz (2016)**: 動的に持ち高を変える戦略は、Barroso & Santa-Clara の一定の変動目標をさらに上回り、アルファとシャープ比をほぼ2倍に — [NBER w20439](https://www.nber.org/papers/w20439)
- **Moreira & Muir「Volatility-Managed Portfolios」(JF 2017, 72(4):1611-1644) — 【学術】**: 変動が大きいときにリスクを減らすと、市場・バリュー・収益性・モメンタムなどの因子で大きなアルファとシャープ比の改善 — [NBER w22208](https://www.nber.org/papers/w22208)
- 反論: 103の株式戦略で実際の時点の情報だけを使うと、値動き調整版は元の戦略を系統的には上回らない。ただし**モメンタム（MOM）・ROE・BAB は例外**で、それ以外は実際の時点の成績が大きく劣化 — [Cederburg, O'Doherty, Wang & Yan (Lehigh PDF)](https://www.lehigh.edu/~xuy219/research/COWY.pdf)
- **Clenow のATRサイズ — 【解説】**: 株数 = 口座残高 × 0.001 ÷ 20日ATR（1日の動きが口座の0.1%になるように）。値動きの大きい銘柄ほど少なく持つ — [QuantConnect forum](https://www.quantconnect.com/forum/discussion/10493/andreas-clenow-momentum-strategy-using-framework-from-stocks-on-the-move-book/)
- **Kullamägi — 【実績者の申告】**: 1回のリスクは口座の0.5%以下（上限1%）。条件が良いときは信用取引を使うが、現金から満額の信用取引へは一度に移らず数週間〜数か月かける。良い期間の後は小さくする（Schwager は Marty Schwartz も同じだと指摘） — [CTE Research Sheet (PDF)](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)

### Inferences
- **検証案3-A（恩株ツールの量を値動きで決める）**: 今は「$4,500＋利益を全額で1銘柄」。これを「信号の銘柄の直近20日（または6か月）の変動率が基準より大きいときは、買う金額を 基準変動率÷実際の変動率 に減らし、残りはQQQのまま」にする。Barroso & Santa-Clara の考え方を1銘柄に当てた形。過去に試した「見送り（買わない）」ではなく「量を減らす」なので新しい観点。2026年のメモリ株のように値動きが極端な信号で −30%に当たったときの損失を減らせるかを見る。年率は下がりうるので、年率と最大下落率の両方を必ず出す。
- **検証案3-B（スイングツールの1枠の金額）**: 4枠×$3,000の固定を、Clenow 型の「口座×一定割合÷ATR」に変える。2倍ETFを使う枠は値動きが約2倍なので、ATRで量を決めると自動的に半分前後になる。
- Kullamägi の「良い期間の後は小さく」は、複利で全額を次に回す恩株ツールとは逆の考え。年率を下げる可能性が高く、ユーザーの基準（年率と最大下落率の両方の改善）を満たしにくいと推測するので、優先度は低い。

### Gaps
- ケリー基準の分数（1/2ケリー等）をモメンタム個別株に当てた、年率と最大下落率の両方の数字は見つからなかった。
- 「モメンタム枠とQQQのリスクパリティ」の具体的な検証は見つからなかった。
- Moreira & Muir のモメンタム版のアルファ「23.39%」という数字（Alpha Architect の要約）は原典で確認できなかった。また「先読みの偏りを除くと最大下落率が68〜93%」という批判は、検索の要約で見ただけで論文名を特定できなかった。
- Clenow『Stocks on the Move』の本の中のバックテスト（第14章、1994〜2015年）の年率・最大下落率の数字は、今回取れたページに載っていなかった。

---

## 4. レバレッジETFのスイング（価値の目減り、2倍の個別株ETFが効く・効かない時、200日線ルール、レバレッジの切り替え、9-sig）

### Takeaway
指数のレバレッジは「200日線より上のときだけ持つ」で最大下落率が大きく減る（1928〜2015年、2倍: 買いっぱなし −99% → 200日線ルール −78%）が、それでも大きい。目減りは「上げ下げを繰り返す（リターンが負の自己相関）」ときにだけ起き、トレンドが続くときはむしろ得になる（Bessembinder 2025）。個別株の2倍ETFは実際の運用で元の株に大きく負けている例が多い。

### Cited Findings
- **Gayed & Bilello「Leverage for the Long Run」(2016) — 【学術（実務家の論文）】**: S&P500が200日線より上ならレバレッジで持ち、下なら短期国債。1928年10月〜2015年10月 — [CXO Advisory](https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/)
  - 買いっぱなし1倍: シャープ0.30、最大下落 −86%
  - 買いっぱなし2倍（年1%の費用）: シャープ0.27、最大下落 −99%
  - 200日線の切り替え1倍: シャープ0.60、最大下落 −50%
  - 200日線の切り替え2倍（年1%の費用）: シャープ0.51、最大下落 −78%
  - 切り替えは年約5回
  - 200日線より上の期間: 年率+14.1%、変動14.7%。下の期間: 年率 −2.3%、変動26.5%
  - 注意: 切り替えの費用は無視、指数で計算（ファンドの費用なし）、大恐慌の直前から始まる標本は移動平均ルールに有利、と著者・CXO が認めている — [CXO Advisory](https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/)
  - 景気後退期にS&P500が200日線の下にある割合は69%、拡大期は19%。移動平均ルール単体は3年の期間の49%でしか買いっぱなしに勝たない — [Leverage for the Long Run 要約 (the7circles)](https://the7circles.uk/?p=36245)、[Charlie Bilello (hvst)](https://www.hvst.com/posts/leverage-for-the-long-run-XWaT5kmZ)
- **TQQQの200日線ルールの発信者バックテスト — 【発信者】（条件・期間が違い比べられない）**
  - SPYの200日線でTQQQを売買（2010〜2024）: 累計約3,024%、比較対象（投稿では「benchmark」とだけ書かれ、何かは未確認）約11,621%、最大下落約62% — [Reddit r/LETFs](https://libreddit.app.runonflux.io/r/LETFs/comments/mdb4n4/backtesting_tqqqs_hypothetical_performance_over/l84fj27/?context=3)
  - ナスダックの50日線/200日線の交差でTQQQ（1985年〜、2010年以前は模擬）: 年率27.8%、最大下落 −87.1%。QQQ買いっぱなしは年率約15%、最大下落 −83% — [Reddit r/LETFs](https://libreddit.app.runonflux.io/r/LETFs/comments/mdb4n4/backtesting_tqqqs_hypothetical_performance_over/gt4xtgj/?context=3)
  - 200日線に「+5%上で買い・−3%下で売り」の幅を付けた形をTQQQに: 最大下落約53%（作者の自己申告） — [TradingView: TQQQ 200 SMA +5% Entry -3% Exit](https://www.tradingview.com/script/VfrwgjA6-TQQQ-200-SMA-5-Entry-3-Exit-since-2010-Metrics-by-DE)
- **9-sig（Jason Kelly）— 【発信者バックテスト】（Kelly 本人の成績ではない）**: TQQQで四半期ごとに目標成長率9%に向けて買い増し・売りを行い、残りを債券で持つ形。2016年3月〜2026年: 年率36.4%、最大下落 −61%。2021年12月の約$51,957 → 2022年12月の約$20,167 — [9sig backtest (GitHub Pages)](https://saisantosh97.github.io/9sig-strategy/TQQQ)
- TQQQは2022年に約 −81%、ナスダック100は約 −33% — [24/7 Wall St. (2026-05-25)](https://247wallst.com/investing/2026/05/25/tqqqs-3x-promise-quietly-cost-holders-81-percent-in-2022-while-the-nasdaq-fell-just-33-percent/?.tsrc=rss)
- **個別株のレバレッジETF**
  - Bessembinder「Leveraged Single-Stock ETFs」(2025年8月) — 【学術】: 仮想のバックテストでは、プラスのレバレッジの個別株ETFは全ての期間で元の株を上回った。目減りが起きるのは日次リターンに負の自己相関（上げ下げの繰り返し）があるときだけ。仮想の3倍は摩擦なしの月次で単純な基準を平均0.28%下回る（検索の要約経由、論文原文未確認） — [Alpha Architect: Leveraged Single-Stock ETFs](https://alphaarchitect.com/leveraged-single-stock-etfs/)、[IBKR Campus](https://www.interactivebrokers.com/campus/ibkr-quant-news/the-hidden-risks-of-leveraged-single-stock-etfs/)
  - TSLL（テスラ2倍）は調べた期間（2025年11月まで）で、テスラの約半分のリターンしか実現していない — [AAII](https://www.aaii.com/investor-update/article/375405-single-stock-etfs-underperform-the-stocks-they-track)
  - Morningstar（2026年）: 518本の個別株ETFの中央値は、2026年7月までの4年で −38%。手数料の合計は$500M超 — [Morningstar](https://morningstar.com/funds/these-etfs-had-one-job-they-didnt-do-it-costing-traders-billions)
  - NVDL（エヌビディア2倍）の経費率は年1.05%。エヌビディアが前の高値を26%上回った時点で、NVDLは前の高値の約4%下にあった — [ETF.com](https://www.etf.com/sections/news/nvdl-etf-explained-leveraged-nvidia-decay-risk-and-who-should-actually-own-it)、[Yahoo Finance](https://finance.yahoo.com/news/nvidia-breaks-leveraged-etf-nvdl-211500441.html)

### Inferences
- スイングツールの2倍ETFは、Bessembinder の結果からすると「トレンドが続く短い期間」には有利で、「上げ下げを繰り返す期間」と「長く持つ」ほど不利。NVDL の例（元の株が高値更新でもETFは高値に届かない）は、深い押しの後の戻りでは2倍ETFが元の株に追いつかないことを示す。
- **検証案4-A（2倍ETFを使う条件）**: 今は2倍ETFを使う場面がある。これを (a) 常に1倍の株、(b) 今のルール、(c) 「元の株の直近20日の日次リターンの自己相関がプラス（トレンド型）のときだけ2倍、マイナスなら1倍」、(d) 「保有がN日（例10日）を超えたら1倍に乗り換え」、で比べる。(c)(d) は Bessembinder の「目減りは負の自己相関のときだけ」から作った新しい形。
- **検証案4-B（2倍ETFの量）**: 2倍ETFの枠は、ATRで量を決めて元の株と同じリスクにする（3-Bと同じ）。リスクを揃えると2倍ETFの利点は「少ない資金で同じ値動き」だけになり、空いた資金をQQQに置ける。年率と最大下落率の両方で比べる。
- Gayed & Bilello の結果（2倍でも最大下落 −78%）から、レバレッジは200日線のルールだけでは大きな下落を防げない。スイングツールでレバレッジを使うなら、1銘柄ごとの損切りと量の調整の方が効くと推測する。

### Gaps
- Michael Gayed の他の切り替え戦略（公益株・木材/金の比率などでレバレッジを切り替える形）の具体的な数字は、今回の検索で確認できなかった。
- Jason Kelly 本人（Kelly Letter）の9-sig・3-sigの実際の成績（2022年を含む）は見つからなかった。上の数字は第三者のシミュレーション。
- 「AIで検証した」と明記した発信者のレバレッジETF戦略の検証は見つからなかった（GitHub Pages の9-sigレポートは作者・作り方が不明）。
- 個別株2倍ETFを「数日〜数週間のスイング」で使った場合の、元の株との比較の検証（年率・最大下落率）は見つからなかった。

---

## 5. 待機資金の置き場（QQQ vs トレンドルール付きの代わりの置き場）

### Takeaway
長期の学術的な証拠では、200日線で「上なら株・下なら国債」に切り替えると、1倍で最大下落が −86% → −50%、シャープ比が0.30 → 0.60になる（1928〜2015年、費用除く）。ただし年率で買いっぱなしに勝つのは3年の期間の約半分だけ。Antonacci のデュアルモメンタムも最大下落を大きく減らすが、本の数字は自分で選んだ期間の結果。

### Cited Findings
- **200日線の切り替え（1倍）**: シャープ0.60、最大下落 −50%（買いっぱなし0.30、−86%）、1928〜2015年、切り替えの費用なし — [CXO Advisory](https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/)
- 移動平均ルールは3年の期間の49%でしか買いっぱなしに勝たない — [the7circles (Leverage for the Long Run 要約)](https://the7circles.uk/?p=36245)
- **Antonacci のデュアルモメンタム（GEM）— 【学術寄りの本のバックテスト】**: 1974〜2013年で年17.43%（「平均年率」か「年率（CAGR）」かは資料で食い違う）、標準偏差12.64%、シャープ0.87、最大下落22.7%。同じ期間のS&P500は年率12.34% — [eInvesting for Beginners](https://einvestingforbeginners.com/?p=11641)
- 独立の再現（Engineered Portfolios）: GEM の実質年率9.1% vs S&P500 6.9%。Antonacci 本人の延長検証では、絶対モメンタムが下落を大きく減らす — [Advisor Perspectives 2019](https://api.advisorperspectives.com/articles/2019/05/06/global-equity-momentum-a-craftsmans-perspective)、[hvst: Extended backtest of GEM](https://www.hvst.com/posts/extended-backtest-of-global-equities-momentum-X34TPYzQ)
- Kullamägi の市場の判定（指数の10日線が20日線より上で両方上向き＝買ってよい）。本人の評価では「悪い相場の約80%を避け、良い相場の約80%に乗る」 — [CTE Research Sheet (PDF)](https://completetradersedge.com/wp-content/uploads/2026/09/CTE-Research-Sheet-Kristjan-Kullamagi-market-wizards-next-generation-1.pdf)
- Stonks Capital の Kullamägi 型バックテストは「SPYが140日EMAより上のときだけ買う」を入れて年率19%・最大下落 −21%（2007年末〜2025年） — [Stonks Capital](https://stonkscapital.substack.com/p/modeling-kullamagi-part-2-momentum)

### Inferences
- 過去に「QQQの損切り」は試して見送っている。200日線の切り替えは「下で売る」だけでなく「上に戻ったら買い戻す」決まりと、幅（+5%で買い・−3%で売り）でだましを減らす点が違う。ただし年率で勝つのは約半分の期間だけなので、2015年以降の期間で年率と最大下落率の両方が良くなるかは疑わしい（2015年以降は上昇相場が長く、200日線ルールは取り逃がしが多い期間と推測）。優先度は中〜低。
- **検証案5-A（待機資金）**: (a) QQQ（今のルール）、(b) QQQ＋200日線（±幅付き、下は短期国債/現金）、(c) Antonacci 型の「QQQの12か月リターンが短期国債より上ならQQQ、下なら国債」、を2015年以降で比べる。(b)(c) は売る回数が年数回あり課税口座では税の繰り延べが失われるので、税込みで計算する。
- **検証案5-B（指数の判定を「見送り」ではなく「量」に使う）**: 過去に「VIX・信用・マクロで買いを見送る」は見送り済み。Kullamägi・Clenow・Stonks Capital の指数の移動平均判定は、買いを止めるのではなく「指数が判定で悪いときは個別株の量を半分にし残りはQQQ（または国債）」とする形なら新しい。ただし過去に試した市場環境フィルターと重なる可能性があるので、実行前に `新分析ツール/バックテストによる改善のまとめ.md` で指数の移動平均判定が試されていないかを確認する必要がある。

### Gaps
- QQQ（ナスダック100）に限った200日線ルールの、2015年以降の学術的・信頼できる検証の数字は見つからなかった（Reddit・TradingView の数字は期間・条件がばらばら）。
- GEM の公表後（2014年以降）の本当の運用外の成績は確認できなかった。
- 待機資金を2倍のQQQ（QLD）に置いて200日線で切り替える形の、2015年以降の年率・最大下落率の信頼できる数字は見つからなかった。
