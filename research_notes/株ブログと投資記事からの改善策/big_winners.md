# 大きく上がった勝ち株（2倍株・テンバガー・100倍株）を選ぶ・持ち続ける・一部を売る・元本を回収して残りを持つ

調べた日: 2026-12-08。対象は「恩株ツール」（S&P500、6か月+100%・52週高値・売上前年比+10%で買い、2倍で55.7%を売って残り44.3%を恩株として持つ）。
すでに試した案と、`reports/AI米国株 発信者の手法と改善策.md` の優先順位の表（優先1〜9）は再提案しない。似ている案は「すでに試したものとの違い」を書いた。
長期（10〜25年）の研究を「長くても1年で2倍」に当てはめるときの注意は、各節の「Inferences」に書いた。

---

## 問1: 100倍株・10倍株の研究は、買う時点の特徴と、持ち続ける間の途中の下げについて何を示しているか。日足と売上で近い形にできる条件は何か

### Takeaway
長期の勝ち株研究（Mayer、Yartseva、Bessembinder、日本のテンバガー）がそろって示すのは「小さい・割安・現金を生む会社が、長い年月で大きくなる」と「最強の株でも途中で30〜50%以上下げる」の2点である。とくに Yartseva（2025）は、10倍株の中では「3〜6か月の上昇」と「12か月高値に近いこと」が翌年のリターンを下げるとしており、恩株ツールの合図（6か月+100%・52週高値）と正反対の向きである。ただしこの研究は「結果として10倍になった株」だけを集めた標本なので、買う銘柄を選ぶ根拠には直接ならない。日足と売上で近い形にできるのは「株価売上高倍率（P/S）」「12か月の値幅の中の位置」「3・6か月の上昇率」「金利の上げ局面」くらいで、FCF利回り・利益率・総資産の伸びは新しいデータ（SECの財務）が要る。

### Cited Findings
**Anna Yartseva「The Alchemy of Multibagger Stocks」（Birmingham City University、CAFE Working Paper 33、2025年）**（原文PDFを読んで確認）
- 標本: NYSE・NASDAQ上場で、2009-01-01〜2024-01-01に10倍以上になった464銘柄。S&P Capital IQのデータ。推定は2000〜2022年、2023〜2024年を標本外の予測に使った — [BCU Open Access PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)
- 結論の要約: 「小型・割安（高B/M）・高収益の株が上回る」「FCF利回り（FCF/株価）が最も重要な要因」「売上・EPS・粗利・営業利益・純利益・キャッシュフローの伸び（前年比も5年の年率も）は、将来のリターンの予測にすべて有意でなかった」 — [同PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)
- 投資の形: 「総資産の伸びがEBITDAの伸びを上回る年」を1とするダミーの係数は −22.789 で強く有意（翌年の超過リターンが下がる）。積極的な投資そのものは良いが、EBITDAの伸びで賄える範囲に限る — [同PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)
- 勢い: 1か月の上昇率だけが正（1つのモデルでのみ有意）、3か月・6か月の上昇率は負。「12か月の値幅の中の位置（(株価−12か月安値)/(12か月高値−12か月安値)）」は負で強く有意で、「12か月高値に近いほど翌年のリターンは低い」。結論では「買う時点で12か月安値に近く、できれば直前6か月で大きく下げていること」を勧める — [同PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)
- 金利: FRBの政策金利が上がる年は、翌年の超過リターンが約8〜12ポイント下がる（結論では10.1%）— [同PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)
- その他: 負債比率・Altmanスコア・自社株買い・R&Dの比率は有意でなかった。10倍株のうち配当を出す会社は期間の初め58%、2024年1月に78% — [同PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)

**Christopher Mayer『100 Baggers』（2015年）とその解説**
- 1962〜2014年に100倍以上になった米国株365銘柄を調べた。最も成績の良かったBerkshire Hathawayでも少なくとも3回は株価が半分になった。多くは100倍まで20〜25年かかった — [Matthew Harbaugh（Substack）](https://matthewharbaugh.substack.com/p/inside-chris-mayers-100-bagger-framework)、[The Investor's Podcast MI276](https://www.theinvestorspodcast.com/millennial-investing/finding-100-bagger-stocks/)
- 始めの時価総額の平均は5億ドル未満（ポッドキャストでの本人の記憶ベースの発言）。100倍株は「何年も続けて買える機会があった」（早く買う必要はない）— [The Investor's Podcast MI276](https://www.theinvestorspodcast.com/millennial-investing/finding-100-bagger-stocks/)
- 共通点として高く持続するROIC、利益の伸びとPERの上昇の両方（「twin engines」）が挙げられる — [Matthew Harbaugh（Substack）](https://matthewharbaugh.substack.com/p/inside-chris-mayers-100-bagger-framework)

**Thomas Phelps『100 to 1 in the Stock Market』（1972年）**
- 1932〜1971年に1ドルが100ドル以上になった株を350以上見つけた。売らずに持つことを勧め、小さく見過ごされている会社・新しい発明・参入障壁を重視した — [Cabot Wealth](https://cabotwealth.com/daily/stock-market/100-to-1-in-the-stock-market)

**Hendrik Bessembinder（アリゾナ州立大学）の勝ち株研究**
- 1950〜2019年の各10年で最も株主の富を増やした上位100銘柄: その10年の中での最大下落は平均 −32.5%（平均10か月）。その前の10年では平均 −51.6%（平均22か月）。次の10年の成績の違いの98%以上は、観察できる特徴で説明できなかった — [CXO Advisory](https://www.cxoadvisory.com/?p=34495)
- 「Extreme Stock Market Performers, Part IV」（1960〜2019年）: 上位の株は前の10年の最大下落が約81.16%、R&D比率4.76%、統計的に若い会社。下位の株は負債比率57.6%、値動き23.78%、利益/資産 −10.12%。83社（0.32%）が47兆ドルの超過の富の半分を作った — [The Idea Farm](https://theideafarm.com/?p=8426)。前の10年の最大下落の数字（−51.6%と−81.16%）は出典の間で合わない（測り方の違いと思われるが未確認）
- 2024年の論文「Which U.S. Stocks Generated the Highest Long-Term Returns?」: 1925〜2023年のCRSPの29,078銘柄。最も長期の複利が高かった上位17銘柄でも年率は平均13.47%で、勝ち株の正体は「並外れた率」より「長い期間」 — [Marginal Revolution](https://marginalrevolution.com/marginalrevolution/2024/09/which-u-s-stocks-generated-the-highest-long-term-returns.html)

**日本のテンバガー**
- 『トイレスマホで「無限10倍株」』（テンバガー投資家X、KADOKAWA）の抜粋: テンバガーの業種は情報通信18.4%・サービス17.2%・電気機器9.1%・小売8.2%。最安値の時点の時価総額は約7割が50億円未満、100億円未満を含めると約8割。上場20年未満が半数 — [マネーポストWEB 2025-09-27](https://www.moneypost.jp/1318215/2/)
- 共通点として「売上・利益の高い成長」「時価総額の小さい小型株」「成長を後押しする社会的なテーマ」 — [All About](https://allabout.co.jp/gm/gc/509394)

**売上の伸びの持続性（Mauboussin『The Base Rate Book』2016年、Chan・Karceski・Lakonishok 2003年）**
- 売上の伸びは年ごとの相関が低く持続しない。売上3.25億ドル未満で始まった会社でも、10年間の売上の年率が20%を超えたのは18.1%（二次の要約、原典で未確認）— [Samvit Patel（Substack）](https://samvitpatel.substack.com/p/base-rates-book)
- 長期の利益の伸びに偶然を超える持続性はない — [Chan, Karceski, Lakonishok, JF 2003](https://psc.ky.gov/pscecf/2012-00221/rateintervention@ag.ky.gov/10252012c/Chan_et_al_-_Level_and_Persistance_of_Growth_-_JF_-_2003.pdf)

### Inferences
- **長期研究の当てはめの注意（1）結果で選んだ標本**: Yartseva の464銘柄は「結果として10倍になった株」だけで、回帰は「その中で、いつ買うと翌年がよかったか」を見ている。全銘柄から10倍株を選ぶ精度は示していない。だから「3〜6か月の上昇・12か月高値に近いと翌年が悪い」は、「勝ち株でも高値で買うと次の1年は報われにくい」と読むのが安全で、恩株ツールの合図を否定する直接の証拠ではない。とはいえ、恩株ツールが買う時点（6か月+100%・52週高値）は、この研究で一番不利な入り方に当たる。
- **（2）期間の違い**: 100倍株は20〜25年、Yartseva は15年、Bessembinder は10年単位。恩株ツールの「1年で2倍」部分は、6〜12か月の勢い（モメンタム）の研究のほうが当てはまる（問2）。長期研究が当てはまるのは、2倍の後に持ち続ける恩株（44.3%）のほうである。
- **（3）規模の違い**: 日本のテンバガーは最安値時点の時価総額50億円未満が7割で、Yartseva と Mayer も小型を重視する。S&P500の銘柄（時価総額は数十億ドル以上）にはこの「小型の効果」は当てはまらない。時価総額51位以下・S&P500の外に広げる案はすでに試して見送っている。
- **途中の下げの目安**: 最強の株でも、最も良かった10年の中で平均 −32.5%、その前の10年で −50〜−80% 下げている。恩株に「52週高値から−25〜−50%で売る」出口を付けて悪くなったという、これまでの検証結果と合う。−30%の損切り（2倍前）も、勝ち株の途中の下げにかかりうる。
- **日足と売上で近い形にできる条件**: (a) P/S（時価総額÷直近4四半期の売上）を「割安さ」の代わりに使う（B/MとFCF利回りの代わり。精度は落ちる）。(b) 12か月の値幅の中の位置と3・6か月の上昇率（日足で計算できる）。(c) FRBの政策金利の向き（FRED）。(d) 上場からの年数（データの始まりの日で近い値。1999年より前の上場は区別できない）。FCF利回り・EBITDA・総資産の伸びは「新しいデータが要る」（SECのXBRLの companyfacts に Assets・営業利益・営業CF などがあり、無料で取れる見込み。未確認）。

### Gaps
- Yartseva 論文に、10倍株の「途中の最大下落」の数字はなかった。Mayer の100倍株の途中の下げの分布（中央値など）も、原典の数字を確認できなかった（Berkshire が3回半分になった例のみ）。
- Mayer の「始めの時価総額の平均5億ドル未満」は本人の記憶ベースの発言で、本の表で確認していない。
- Motley Fool のテンバガー（Stock Advisor の推奨株の保有期間・途中の下げ）について、数字のある一次資料は見つからなかった。
- 日本の「東証全銘柄で2008年〜2026年3月に安値→高値で10倍以上が31.99%」という調査が検索の要約に出たが、出典ページを開いて確認していない（安値から高値への倍率で、保有のリターンではない点にも注意）。

---

## 問2: 2倍になった後（6か月+100%の後）に、さらに上がり続ける株と崩れる株を分ける要因は何か

### Takeaway
データで示された「分ける要因」は、(1) 決算・ニュースを伴う上昇か（伴えば続きやすく、伴わない急騰は戻りやすい）、(2) 上がり方の急さ（加速・1日の大きな上げ・出来高の多さは崩れやすい）、(3) 規模と割安さ（小さく割安な勝ち株は戻らず、大きく割高な勝ち株は1〜3年で戻る）、(4) 業種全体の過熱（業種が2年で市場比+100%なら40%下落の確率54%、+150%なら81%）、(5) 52週高値に近い勝ち株は長期で戻らない、の5つである。一方「売上の伸び」は、業種単位の研究でも10倍株の研究でも、崩れるかどうかを分けなかった。

### Cited Findings
**業種のバブルと崩れ方（Greenwood・Shleifer・You「Bubbles for Fama」JFE 2019）**（ワーキングペーパー版を読んで確認）
- 1928年以降、米国の業種が2年で「生の上昇率」と「市場との差」の両方で+100%以上（かつ5年で+100%以上）になった41回を調べた。その後2年の平均リターンは市場並みで、上がり続ける業種も多い — [Greenwood, Shleifer, You (2016 WP)](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)、[JFE掲載情報](https://econpapers.repec.org/RePEc:eee:jfinec:v:131:y:2019:i:1:p:20-43)
- 一方「2年以内に40%下げる（crash）」確率は、市場との差が+50%なら19%、+100%なら54%、+150%なら81%に上がる。崩れた22回でも、見つけてから天井まで平均5.8か月・+29%上がった — [同](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)
- 崩れた回は、値動きの大きさ・株式の発行（1年で5%以上の増資かIPO）・新しい会社の上昇が古い会社より大きいこと・「加速」（2年の上昇のうち直近1年に偏っていること）・市場のPERの上昇が目立った。売上の伸びは崩れるかどうかを分けなかった。売買回転は崩れた回にも崩れなかった回にも高かった。値動き・発行・加速を条件にした戦略は、2年以上で受け身の保有を10ポイント以上上回った — [同](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)

**勢い（モメンタム）の続く株と戻る株（Conrad・Yavuz「Momentum and Reversal: Does What Goes Up Always Come Down?」Review of Finance 2016/2017）**（原文PDFで確認）
- 勝ち株のうち「小さい・B/Mが高い（割安）」ものを買う組（MAX）は、0〜6か月で月1.31%、6〜12か月で月0.49%の利益があり、その後に有意な戻りはない。「大きい・B/Mが低い（割高）」勝ち株を買う組（MIN）は勢いの利益がなく、6〜12、12〜24、24〜36か月に月 −0.66%、−0.73%、−0.33%（Fama-French調整後は12〜24、24〜36か月に −0.48%、−0.27%）の戻り — [Conrad & Yavuz PDF](https://web.ics.purdue.edu/~myavuz/conrad_yavuz_RoF_2016.pdf)
- 注: MAX・MIN は勝ち株の買いと負け株の売りを組み合わせた形で、勝ち株だけの数字ではない — [同](https://web.ics.purdue.edu/~myavuz/conrad_yavuz_RoF_2016.pdf)

**出来高（Lee・Swaminathan「Price Momentum and Trading Volume」JF 2000）**
- 過去の出来高が勢いの大きさと続く長さを予測する。勢いの効果は次の5年で戻り、出来高の多い勝ち株ほど早く戻る — [IDEAS/RePEc](https://ideas.repec.org/a/bla/jfinan/v55y2000i5p2017-2069.html)、[論文PDF](https://www.johnhcochrane.com/s/lee_swaminathan_returns_volume_JF.pdf)

**52週高値（George・Hwang「The 52-Week High and Momentum Investing」JF 2004）**
- 52週高値への近さは、過去の上昇率（銘柄・業種）より将来のリターンをよく予測し、しかも長期で戻らない（1963〜2001年、NYSE・AMEX・NASDAQ全銘柄）— [Alpha Architect](https://alphaarchitect.com/the-secret-to-momentum-is-the-52-week-high/)、[論文PDF](https://www.bauer.uh.edu/tgeorge/papers/gh5-paper.pdf)

**中期の勢い（Novy-Marx「Is Momentum Really Momentum?」JFE 2012）**
- 直近の上昇率より、12〜7か月前の上昇率に基づく戦略のほうが利益が大きく、とくに大型で流動性の高い株で目立つ — [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:103:y:2012:i:3:p:429-453)。Goyal・Wahal は国際データでこの結果に疑問を出している — [Alpha Architect](https://alphaarchitect.com/when-academics-disagree-on-momentum-investing/)

**業種の勢い（Moskowitz・Grinblatt「Do Industries Explain Momentum?」JF 1999）**
- 業種の勢いを除くと個別株の勢いの利益は大きく減る。過去に強い業種の株を買う戦略は、規模・B/M・個別の勢いを除いても利益がある（12か月の個別の勢いだけは業種で説明しきれない）— [IDEAS/RePEc](https://ideas.repec.org/a/bla/jfinan/v54y1999i4p1249-1290.html)、[AQR](https://www.aqr.com/insights/research/journal-article/do-industries-explain-momentum?aqrPDF=1)

**ニュースのある上昇・ない上昇（Chan「Stock price reaction to news and no-news」JFE 2003）**
- 会社の見出しがある月の大きな値動きは同じ向きに続き（悪いニュースで最も強い）、見出しのない極端な値動きは戻る。ただし主に小さく流動性の低い株で見られる — [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:70:y:2003:i:2:p:223-260)、[SUFE 要約](https://academicnewsletter.sufe.edu.cn/info/357702)

**決算の反応と売上のサプライズ**
- Brandt・Kishore・Santa-Clara・Venkatachalam「Earnings Announcements Are Full of Surprises」（2008年WP）: 決算発表前後の株価の反応（EAR）で作った組はその後もドリフトし、過去の上昇率の予測力を包含する — [Quantpedia](https://quantpedia.com/strategies/post-earnings-announcement-effect/)、[Quantpedia Screener](https://quantpedia.com/Screener/Details/33)
- Jegadeesh・Livnat「Revenue Surprises and Stock Returns」（JAE 2006）: 利益のサプライズを除いても、売上のサプライズの大きい株は発表後に超過リターンがある。アナリストは売上のサプライズを予想に織り込むのが遅い — [IDEAS/RePEc](https://ideas.repec.org/a/eee/jaecon/v41y2006i1-2p147-171.html)、[FAJ 2006](https://rpc.cfainstitute.org/research/financial-analysts-journal/2006/post-earnings-announcement-drift-the-role-of-revenue-surprises)

**1日の最大上昇（Bali・Cakici・Whitelaw「Maxing Out」JFE 2011）**
- 前の月の1日の最大上昇率（MAX）が最も小さい10%と最も大きい10%の差は月1%超。規模・B/M・勢い・短期の戻り・流動性・歪度を除いても残る — [NBER w14804](https://www.nber.org/papers/w14804.pdf)。後の研究は、宝くじ型の株に限らない「大きな上げの後の過剰反応」とも解釈する — [Gorman et al.](https://cfr.ivo-welch.info/published/papers/gorman2021could.pdf)

**夜間と日中（Lou・Polk・Skouras「A Tug of War: Overnight Versus Intraday Expected Returns」JFE 2019）**
- 14の戦略を調べ、勢いの戦略の利益はほぼ全部が夜間（前日の引け→寄り付き）に出て、日中は反対の符号になることが多い — [LSE PDF](https://personal.lse.ac.uk/polk/research/TugOfWar.pdf)、[Alpha Architect](https://alphaarchitect.com/2015/02/overnight-momentum-vs-intraday-momentum/)

**相場の状態（Cooper・Gutierrez・Hameed JF 2004、Daniel・Moskowitz JFE 2016）**
- 勢いの利益は、過去3年の市場が上がっている状態で大きく、下がっている状態では小さい。勢いの大崩れは、下げ相場の後で値動きが大きいときの急な戻り（リバウンド）で起き、主に「負け株の空売り」の側で生じる — [Daniel & Moskowitz NBER w20439](https://www.nber.org/papers/w20439)、[論文PDF](https://www.nber.org/system/files/working_papers/w20439/w20439.pdf)

**実例の傾向（J.P. Morgan「The Agony and the Ecstasy Part IV」2024-10-03、Michael Cembalest ほか）**（原文PDFで確認）
- 「ピークから70%下げて戻らない」大崩れの銘柄は、ピーク時に54%が黒字、63%が純有利子負債/EBITDA 2倍以下で、多くは予想PERも「妥当」だった。ピーク時のアナリストの推奨は「強い買い」に偏っていた — [J.P. Morgan PDF](https://www.jpmorgan.com/content/dam/jpmorgan/documents/wealth-management/the-agony-and-the-ecstasy-2024.pdf)

### Inferences
- 恩株ツールの合図は、Greenwood の言う「+100%の急騰」を個別株で満たしている。業種で+100%（市場比）なら2年以内に40%下げる確率は54%なので、個別株ではもっと高いと考えられる。−30%の損切りにかかる合図が多いのは、この基準率どおりと見られる（台帳で「合図から2年以内に−40%に達した割合」を数えれば確かめられる）。
- 「崩れやすい合図」の候補は、(a) 2年・12か月の上昇が直近6か月に偏っている（加速）、(b) 1日の最大上昇が大きい（MAX）、(c) 出来高が多い、(d) 業種全体も2年で大きく上がっている、(e) 増資している、(f) P/S が高い（大きく割高な勝ち株は1〜3年で戻る）。「続きやすい合図」の候補は、(g) 直近の決算の反応が良い、(h) 上昇が決算・ニュースのある日に集中している、(i) 12〜7か月前も上がっていた、(j) 業種が適度に強い。
- 売上の伸びの「水準」で絞る案（≧15%・≧20%）が効かなかったのは、Greenwood（売上の伸びは崩れを分けない）、Yartseva（伸びは有意でない）、Mauboussin（売上の伸びは持続しない）と合う。売上を使うなら「水準」より「サプライズ・加速」（Jegadeesh・Livnat）のほうが研究の裏付けがある。
- S&P500は大型株なので、Chan（2003）の「ニュースなしの戻り」は弱いかもしれない（主に小型・低流動性で見られる）。一方 Novy-Marx の中期の勢いは大型株で強いとされ、恩株ツールの対象に合う。
- 研究の多くは数千銘柄の組の平均（月0.5〜1%の差）で、恩株ツールは1銘柄・2015年以降16回ほどの売買である。差が小さい要因は、16回の売買では見分けられない可能性が高い。優先表の2（16回ほどの売買で判断する手順）を先に決めておく必要がある。

### Gaps
- 個別株で「6か月+100%」を条件にした後のリターン・崩れの確率を直接調べた研究は見つからなかった（Greenwood は業種単位、勢いの研究は上位10%などの相対順位）。
- Daniel・Klos・Rottke の「勢いの強い株の一部が激しく崩れる」研究は、空売り残高・機関投資家の保有などを使うので、今のデータでは近い形にできない（新しいデータが要る）。
- Lou・Polk・Skouras の結果が「S&P500の大型株で、6か月+100%の銘柄」にも当てはまるかは確かめられていない。

---

## 問3: 「元本を回収して残りを持つ（house money / free ride / 恩株）」の実践と、他の売り方との比較データ、課税口座での工夫は何か

### Takeaway
「2倍で元本分を売り、残りを持つ」は実践では広く勧められているが、それを他の売り方と比べた厳密な研究は見つからなかった。比べられる証拠は間接的で、(1) 運用者の「売り」は大きく動いた銘柄に偏り、ランダムに売るより成績が悪い（Akepanidtaworn ほか 2023）、(2) 損切りの規則は大型株のランダムな組で保有し続けるより悪い（Baur・Dimpfl 2023）、(3) 高値で買って値動きに合わせた広い逆指値で持つ形は、右に長い分布で利益を出す（Wilcox・Crittenden 2005、Zarattini ほか 2025）、が主な材料である。どれも「勝ち株を早く売る・細かく売る」ことに否定的で、恩株を持ち続ける今の形と合う。課税口座では、年末の損出し（日本は同日の買い戻しが平均取得単価になる点に注意）が具体的な工夫になる。

### Cited Findings
**「元本を回収して残りを持つ」の実践記事**
- 2倍になったら元本分を売り、残りを「house money」として持つのはよくある方法。元本を確保すれば損をしない一方、その後の上昇は半分しか得られない。「数学的には house money は存在しない」という批判もある — [Seeking Alpha「How To Handle A Big Gain」](https://seekingalpha.com/article/2123293-how-to-handle-a-big-gain)、[Motley Fool 2017「A Few of Your Stock Holdings Double. What Now?」](https://www.fool.com/investing/2017/03/15/a-few-of-your-stock-holdings-double-what-now.aspx)
- 「sell-half rule」は主に新興・投機的な銘柄向けの規則として勧められている — [TSI Network](https://www.tsinetwork.ca/daily-advice/growth-stocks/hold-big-gains-sellhalf-rule)
- 個人のバックテスト（著者 oji、DEV Community、年は不明、自分の過去の判断から作った5,651件・26年分）: 「売らない」の倍率は中央値1.594・平均2.122・5倍を取れた割合23.6%。−30%のトレーリングは0.995・1.295・7.3%、−60%は1.251・1.776・18.9%、200日線割れは1.021・1.332・8.1%、3年で売るは1.218・1.487・10.2%。著者の「+100%で半分売り、残りを持つ」規則そのものは検証していない — [DEV Community](https://dev.to/masaoshimadaopen/when-to-sell-winning-stocks-i-backtested-my-half-profit-take-rule-against-15-exit-strategies--322g)

**売りの判断の質（Akepanidtaworn・Di Mascio・Imas・Schmidt「Selling Fast and Buying Slow」JF 2023）**
- 機関投資家の運用者の「買い」はランダムな買いより年100bp超良いが、「売り」はランダムな売りに負け続け、決算発表のない日の売りでは1年で200bp超の差がある（好ましい設定で年約80bp）。過去のリターンが極端な銘柄（大きな勝ちと負け）は、ゼロに近い銘柄より約50%売られやすい。勢いの戦略をとる運用者は売りの損が最も小さく、決算発表の前後の売りは成績が良い — [NBER w29076](https://www.nber.org/papers/w29076)、[Chicago Booth Review](https://www.chicagobooth.edu/review/money-managers-good-buying-not-so-good-selling)

**損切りと勝ち株の保有（Baur・Dimpfl「Cut your losses and let your profits run」Journal of Portfolio Management 2023年11月）**
- 米国の大型株のランダムな組で、どの損切りの規則も保有し続ける形より明らかに成績が悪かった。負け株は下がり続けず、勝ち株は上がり続ける傾向による。取引コストは入れていない — [UWA Research Repository](https://research-repository.uwa.edu.au/en/publications/cut-your-losses-and-let-your-profits-run/)（検索の要約で確認。本文は未読）
- Morningstar の Rekenthaler（2021年）は、勝ち株を持ち続けずにランダムな銘柄へ移した場合も同じくらいの成績だったというシミュレーションを示した — [Morningstar UK「Do You Need to Run Your Winners?」](https://morningstar.co.uk/uk/news/212078/do-you-need-to-run-your-winners.aspx)（検索の要約で確認。ページは移転していて本文は未読）

**高値で買って広い逆指値で持つ形（トレンドフォロー）**
- Wilcox・Crittenden「Does Trend Following Work on Stocks?」（2005年）: 上場来高値で買い、10 ATR のトレーリングで翌日の寄り付きに売る。22年で18,000件超、往復0.5%のコスト込み。勝率49.3%、平均の勝ち/負け2.56、1回あたりの期待値+15.2%、平均保有305日（ブログの集計による）— [論文PDF](https://www.cis.upenn.edu/~mkearns/finread/trend.pdf)、[Harbourfront Quant 2025-10-26](https://harbourfrontquant.substack.com/p/does-trend-following-work-on-single)
- 同ブログの読者の再現では、同じ出口でランダムに買ってもシャープ比0.50（本来0.62）で、「成績の多くは出口の作りから来る」とした。2021年以降の買いは平均+1.7%程度に落ちた（読者の計算で未検証）— [Harbourfront Quant](https://harbourfrontquant.substack.com/p/does-trend-following-work-on-single)
- Zarattini・Pagani・Wilcox「Does Trend-Following Still Work on Stocks?」（2025年1月、SSRN）: 終値が上場来高値以上で翌日の寄り付きに買い、上場来高値と42日ATRから決める逆指値（上げるだけ）で売る。42日の実現の値動きで大きさを決め、目標の値動き30%・レバレッジ上限200%。1991年1月〜2024年10月で総額の年率15.0%（時価総額加重の市場は11.2%）。コスト込みの数字は組の大きさで変わる — [CXO Advisory 2025-02-07](https://cxoadvisory.com/momentum-investing/all-time-high-trend-following)

**IBD（Investor's Business Daily）の持ち方の規則（実践の規則、検証データなし）**
- 8週間ルール: 正しいブレイクアウトから3週間以内に+20%以上上がったら、少なくとも8週間は持つ（ブレイクアウトの週を1週目と数える）。新しい上げ相場の初めの2年で最も効くとされる — [IBD University（ブログの転載）](https://juliachencoding.blogspot.com/2023/06/the-8-week-hold-rule-ibd-university.html)、[inkl（IBD記事）](https://inkl.com/news/how-to-invest-8-week-hold-rule-helps-latch-on-to-big-winners)
- クライマックス・トップ: 何か月も上げてきた主導株が、上昇の始まりから見て一番速い週の上げを見せたら、天井まで数日のことがある — [AAII](https://www.aaii.com/journal/article/when-to-sell-and-nail-down-your-profits-while-you-still-have-them)

**課税口座（日本の特定口座）での工夫**
- 損益通算は年単位で、受渡日が年内の売買が対象。2026年の年内受渡の最終売買日は12月28日（月）。NISA口座の含み損は通算に使えない — [マネックス証券 2025-12-15](https://info.monex.co.jp/news/2025/20251215_03.html)、[moomoo証券](https://www.moomoo.com/jp/learn/now-is-the-time-to-know-the-key-points-of-profit-and-loss-aggregation)
- 特定口座で売った銘柄を同じ日に買い戻すと、買いが先にあったとみなして平均取得単価が計算され、損出しの額が小さくなる（記事の例では15万円の損が7万5千円に）— [マネーポストWEB](https://www.moneypost.jp/1244910)、[jioinc](https://jioinc.jp/investleaders/?p=21027)
- 米国のウォッシュセール（売った日の前後30日以内に同じ銘柄を買うと損を認めない）の説明は金融庁の資料にある — [金融庁 資料](https://www.fsa.go.jp/common/about/research/20140507/01.pdf)
- 大きな含み益を持ち続ける最大の理由は税で、売れば含み益への税が一度にかかり、市場で働くお金が減る（tax drag）— [J.P. Morgan 2024](https://www.jpmorgan.com/content/dam/jpmorgan/documents/wealth-management/the-agony-and-the-ecstasy-2024.pdf)

### Inferences
- 55.7%は、税込みで元本を回収する比率になっている（2倍で55.7%を売ると1.114、利益0.557に20.315%の税0.113、手取り約1.000）。だから「税を考えた売る割合」はすでに入っている。
- 日本の税は保有期間で税率が変わらないので、売らずに持つ利点は「税の繰り延べ」だけである。恩株を売らないことは、この点でも筋が通る。
- Akepanidtaworn ほかの「大きく動いた銘柄の売りはランダムに負ける」と、Baur・Dimpfl の「損切りは保有に負ける」、DEV Community の「売らないが最も良い」は、すべて「勝ち株を規則で細かく売ると損」という向きで、恩株に出口を付ける案がこれまで通らなかった結果と合う。
- トレンドフォローの研究は「出口の作り」が成績の多くを決めるとしている。恩株ツールでは、2倍の前の部分（−30%の損切り・189日の期限）を、値動きの大きさに合わせた逆指値（ATR）に置き換える形が、まだ試していない出口の形になる。
- 日本では、年末に含み損の銘柄（たとえば2倍に届かず−20%の保有中の銘柄や、取得単価を割った恩株）を売って翌営業日に買い戻すと、その年に2倍で売った利益と通算できる（同日の買い戻しは平均取得単価になるので避ける）。日本に米国のようなウォッシュセールの規則があるかは、今回の資料では確かめきれなかった（下の Gaps）。

### Gaps
- 「元本を回収して残りを持つ」形を、一部ずつの利益確定・トレーリング・時間で売る・一定の比率に戻す形と同じ条件で比べた学術研究・データの集計は見つからなかった。比べられるのは個人ブログの部分的なバックテストだけ。
- Baur・Dimpfl と Rekenthaler は検索の要約での確認にとどまり、本文の数字（年率・下落率）は読めていない（Alpha Architect の解説は403で開けなかった）。
- IBD のクライマックス・トップの数値の基準（「1〜3週間で25〜50%」など）は、今回の資料では確認できなかった。
- 日本にウォッシュセールの規則がないこと、損失の3年繰越（確定申告が要る）は、今回開いた資料で明記を確認していない。

---

## 問4: 恩株が増えて1銘柄の比率が大きくなったときの扱い（比率の上限・リバランス・ヘッジ・現金化の段階）の規則と数字は何か

### Takeaway
資産運用会社の目安は「1銘柄が口座の10%を超えたら集中」で、T. Rowe Price は10%などの目標を下回るまで減らすことを勧める。リバランスの帯としては「5ポイントか25%（相対）ずれたら戻す」（Swedroe の5/25ルール）がよく引かれる。集中を避ける根拠は、米国株の約4割がピークから70%以上下げて戻らない（J.P. Morgan）というデータで、大崩れの銘柄の半分以上はピーク時に黒字で負債も少なかった。一方で、勝ち株を減らしても増やしても平均の成績はあまり変わらない、または保有し続けるほうが良いという結果もあり、「上限を付けると年率も良くなる」とは限らない。

### Cited Findings
- J.P. Morgan「The Agony and the Ecstasy」: 1980年以降、ラッセル3000の銘柄の約40%が「ピークから70%以上下げて戻らない」大崩れを経験し、テクノロジー株ではその割合がさらに高い（記事の要約では約6割）— [Irish Times（2014年の版の紹介）](https://www.irishtimes.com/business/personal-finance/extreme-winners-take-it-all-while-40-of-stocks-suffer-catastrophic-declines-1.1970035)
- 2024年版（2024-10-03）: 大崩れの銘柄の54%はピーク時に黒字、63%は純有利子負債/EBITDA 2倍以下、最も多い業種はヘルスケア・バイオ。集中株の扱いとして「売る・現金化する・分散する・寄付する・ヘッジする」を挙げ、売り方として、数量・期間・価格の条件を決めて分けて売る「段階売却」、カバードコール、「今の株価の5〜15%上の目標価格で毎日同じ量を売る」形（Target price selling strategies）、カラー・プット、交換ファンド（exchange fund）などを紹介 — [J.P. Morgan PDF](https://www.jpmorgan.com/content/dam/jpmorgan/documents/wealth-management/the-agony-and-the-ecstasy-2024.pdf)
- 集中の定義に決まりはないが、簡単な直し方は10%などの目標を下回るまで減らすこと — [T. Rowe Price](https://www.troweprice.com/en/us/insights/concentrated-company-stock-reduce-concentration-risk)
- Swedroe の5/25ルール: 目標の比率から5ポイント（絶対）か25%（相対）ずれたら、早いほうで戻す。目標10%の資産なら7.5%と12.5%で戻す — [A Wealth of Common Sense](https://awealthofcommonsense.com/larry-swedroe-525-rebalancing-rule/)、[White Coat Investor](https://www.whitecoatinvestor.com/rebalancing-the-525-rule/)
- 勝ち株を持ち続けずランダムな銘柄に移しても成績は同じくらい（Rekenthaler 2021）— [Morningstar UK](https://morningstar.co.uk/uk/news/212078/do-you-need-to-run-your-winners.aspx)（検索の要約）
- 少数の銘柄が富の大半を作る: 83社（0.32%）が超過の富の半分（Bessembinder）— [The Idea Farm](https://theideafarm.com/?p=8426)
- 大崩れの銘柄はピーク時に「強い買い」の推奨が多く、目標株価も上を向いていた（ウォール街の調査は大崩れの見分けに役立たなかった）— [J.P. Morgan PDF](https://www.jpmorgan.com/content/dam/jpmorgan/documents/wealth-management/the-agony-and-the-ecstasy-2024.pdf)

### Inferences
- 恩株ツールの文脈では、「恩株1銘柄が口座の X% を超えたら、超えた分を QQQ（待っている現金の置き場）に移す」という比率の上限が、これまで試した「値動きで出口を決める」案とは別の形になる。X は10%（T. Rowe Price）・25%、帯は5/25ルールが目安。
- ただし、J.P. Morgan のデータ（4割の大崩れ）と Bessembinder の歪み（少数の大当たり）は逆の方向を指す。上限は「大当たりの一部を手放す」ことでもあるので、最大下落率は良くなっても年率は下がる可能性が高い。採用の基準（4期間すべてで年率と最大下落率の両方が良くなる）を満たすかは、検証しないと分からない。
- 日本の課税口座では、上限で売るたびに利益に20.315%の税がかかる。上限の案は「税引き後」で比べる必要がある。J.P. Morgan の交換ファンドや先渡し（PrISMs）は米国の富裕層向けで、個人の日本の口座では使えない。
- 段階売却（5〜15%上の目標価格で毎日少しずつ売る）とカバードコールは「上昇の一部を手放して下げに備える」形で、オプションの価格データがない今のデータでは正確に再現できない（ブラック・ショールズで近い値を出すことはできる）。

### Gaps
- 「1銘柄の比率が25%を超えたら集中」とする業界の目安が検索に出たが、出典のページを確認できなかった。
- 集中した勝ち株に比率の上限を付けた場合と付けない場合の、年率・最大下落率の比較データ（税込み）は見つからなかった。
- Swedroe の集中株についての2023年の記事は会員限定で、具体的な減らす割合を確認できなかった。

---

## 問5: 恩株ツールの改善案（20件以上）と、強い案はどれか

### Takeaway
27件の案を集めた（うち、ルール変更の候補は24件、残りは点検2件と採用しない方向の知見1件）。強い案（研究の裏付けがあり、今のデータで検証でき、まだ試していない）は、決算の反応・決算日に上がった割合・業種の過熱度・中期の勢いと加速・寄り付きと引けの使い分け・P/S・恩株の比率の上限・恩株の時間の出口・ATRの逆指値の9件である。どれも、16回ほどの売買で判断するため、優先表の2（上位の当たりを除く・ランダムに同じ数・近い値・引き直し）と一緒に使う必要がある。

### Cited Findings
案ごとに「ルール（数値）／出典／証拠の種類／示された数字／今のデータで検証できるか／すでに試したものとの違い」を書く。証拠の種類は「学術」「データの集計」「実運用」「主張のみ」。

**A. 選ぶ（合図の追加条件・同じ日の順番）**

- **A1. 直近の決算の反応で選ぶ・順番を決める**
  - ルール: 合図の日より前の直近の決算日の前後3日（−1〜+1日）の、市場（S&P500）を引いた上昇率（EAR）を計算する。EAR がプラスの合図だけ買う、または同じ日の合図を EAR の大きい順にする。しきい値は0%・+5%・+10%を試す。
  - 出典: Brandt・Kishore・Santa-Clara・Venkatachalam 2008（[Quantpedia](https://quantpedia.com/strategies/post-earnings-announcement-effect/)）、Jegadeesh・Livnat 2006（[IDEAS](https://ideas.repec.org/a/eee/jaecon/v41y2006i1-2p147-171.html)）
  - 証拠: 学術（全銘柄の組の平均）
  - 数字: EAR で作った組はドリフトし、過去の上昇率の予測力を包含する（Quantpedia の要約）
  - 検証: できる（決算日と日足）
  - 違い: 試したのは「EPSの条件」で、決算の「株価の反応」は使っていない。

- **A2. 6か月の上昇のうち、決算日（ニュースのある日）に上がった割合で分ける**
  - ルール: 126取引日の上昇（対数）のうち、決算日の前後3日の上昇が占める割合を計算する。割合が高い（例: 30%以上）合図を優先し、決算日以外のじり高・急騰だけで+100%になった合図を後回しにする。Googleニュースの見出しの件数で「ニュースのある日」を広げる形も試す。
  - 出典: Chan 2003 JFE（[EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:70:y:2003:i:2:p:223-260)）
  - 証拠: 学術
  - 数字: ニュースのある大きな値動きは続き、ニュースのない極端な値動きは戻る（主に小型・低流動性株）
  - 検証: できる（決算日・日足。見出しは `tools/news_headlines.py` のキャッシュ）
  - 違い: 優先表の7「上がり方（少しずつか、数日の急騰か）」は値動きの形だけで分ける案。こちらは「材料のある日に上がったか」で分ける。

- **A3. 売上の「加速」か「サプライズ」で分ける**
  - ルール: (a) 加速: 直近四半期の売上前年比 − 1つ前の四半期の売上前年比 > 0。(b) サプライズ: (直近四半期の売上 − 4四半期前の売上 − 過去8四半期の前年比の差の平均) ÷ その標準偏差 が上位。
  - 出典: Jegadeesh・Livnat 2006（[IDEAS](https://ideas.repec.org/a/eee/jaecon/v41y2006i1-2p147-171.html)）。反対の証拠: Greenwood ほか（売上の伸びは崩れを分けない、[PDF](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)）、Yartseva（伸びは有意でない、[PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)）
  - 証拠: 学術（賛否が分かれる）
  - 検証: できる（SECの四半期売上）
  - 違い: 試したのは売上前年比の「水準」（≧15%・≧20%）。加速・サプライズは使っていない。

- **A4. 中期の勢い（12〜7か月前の上昇）と「加速」で分ける**
  - ルール: (a) 合図の日の252〜127取引日前の上昇率がプラスの合図を優先（Novy-Marx）。(b) 逆の見方として、12か月の上昇のうち直近6か月の割合が極端に高い（例: 12か月の上昇の90%以上が直近6か月）合図を後回しにする（Greenwood の「加速」）。
  - 出典: Novy-Marx 2012（[EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:103:y:2012:i:3:p:429-453)）、Greenwood・Shleifer・You 2019（[PDF](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)）
  - 証拠: 学術（Novy-Marx には反論あり）
  - 数字: 12〜7か月前の上昇の戦略は直近の上昇より利益が大きく、大型株で目立つ。業種の急騰では加速が崩れと低いリターンを予測
  - 検証: できる（日足）
  - 違い: 720通りの合図の探索に「7〜12か月前」が入っていたかは要確認。優先表の7は6か月の中の上がり方で、こちらは6か月より前の上がり方。

- **A5. 出来高（売買回転）の多すぎる合図を後回しにする**
  - ルール: 合図の日までの60日の平均出来高 ÷ その前の1年の平均出来高 が上位（例: 3倍以上）の合図を後回しにする。
  - 出典: Lee・Swaminathan 2000（[IDEAS](https://ideas.repec.org/a/bla/jfinan/v55y2000i5p2017-2069.html)）。反対: Greenwood ほか（回転は崩れた回にも崩れなかった回にも高い）
  - 証拠: 学術
  - 数字: 出来高の多い勝ち株ほど早く戻る（5年で戻る）
  - 検証: 日足に出来高があればできる（キャッシュの列の確認が要る）
  - 違い: 出来高は試した記録にない。

- **A6. 1日の最大上昇（MAX）の大きい合図を後回しにする**
  - ルール: 合図の日までの21取引日の最大の1日の上昇率が、例えば+15%以上の合図を後回しにする。
  - 出典: Bali・Cakici・Whitelaw 2011（[NBER](https://www.nber.org/papers/w14804.pdf)）
  - 証拠: 学術
  - 数字: MAX の最小10%と最大10%の差は月1%超
  - 検証: できる（日足）
  - 違い: 優先表の7（数日の急騰か）と近い。7を検証するときの1つの物差しとして入れるのがよい。「値動きの大きさで選ぶ・金額を減らす」（試した）は標準偏差で、1日の極端な上げとは別。

- **A7. 業種の勢いと過熱度で分ける**
  - ルール: (a) 同じ業種（GICSか業種ETF）の6か月の上昇率がプラス・上位の合図を優先。(b) 業種全体（業種ETFか構成銘柄の平均）が2年で市場比+100%以上なら、買わないか後回しにする（Greenwood の基準）。
  - 出典: Moskowitz・Grinblatt 1999（[IDEAS](https://ideas.repec.org/a/bla/jfinan/v54y1999i4p1249-1290.html)）、Greenwood・Shleifer・You 2019（[PDF](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)）
  - 証拠: 学術
  - 数字: 業種が2年で市場比+50%なら2年以内に40%下げる確率19%、+100%で54%、+150%で81%。崩れた回でも天井まで平均5.8か月・+29%
  - 検証: できる（業種・業種ETF・構成銘柄の日足）
  - 違い: 試したのは市場全体のブレッドス・50日線からの乖離。業種単位の勢い・過熱は試していない。

- **A8. 株価売上高倍率（P/S）の低い合図を優先する**
  - ルール: P/S = 時価総額 ÷ 直近4四半期の売上。同じ日の合図を P/S の低い順にする、または P/S が合図の中で上位（例: 30倍以上）なら見送る。
  - 出典: Conrad・Yavuz 2016（[PDF](https://web.ics.purdue.edu/~myavuz/conrad_yavuz_RoF_2016.pdf)）、Yartseva 2025（[PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)）。反対: J.P. Morgan 2024（大崩れの銘柄の多くはピーク時のPERが「妥当」、[PDF](https://www.jpmorgan.com/content/dam/jpmorgan/documents/wealth-management/the-agony-and-the-ecstasy-2024.pdf)）
  - 証拠: 学術（B/M・FCF利回りでの結果。P/S は近い形）
  - 数字: 小さく割安な勝ち株は月1.31%（0〜6か月）で戻りなし、大きく割高な勝ち株は6〜36か月に月 −0.3〜−0.7% の戻り（勝ち負けの組の数字）
  - 検証: できる（時価総額・SECの売上）。B/M・FCF利回りそのものは新しいデータが要る。
  - 違い: 試したのは「時価総額」「値動きの大きさ」「EPS」。評価（割安さ）は試していない。

- **A9. 増資（発行株数の増加）した合図を避ける**
  - ルール: 1年で発行株数が5%以上増えた合図を見送る。
  - 出典: Greenwood・Shleifer・You 2019（[PDF](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)）
  - 証拠: 学術（業種単位）
  - 検証: 新しいデータが要る（SECの発行株数。companyfacts から無料で取れる見込み）
  - 違い: 試していない。

- **A10. 総資産の伸びがEBITDAの伸びを上回る合図を避ける**
  - ルール: 直近の年の総資産の前年比 > EBITDA の前年比 なら見送る。
  - 出典: Yartseva 2025（係数 −22.789、[PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)）
  - 証拠: 学術（10倍株の中の分析。結果で選んだ標本）
  - 検証: 新しいデータが要る（SECの総資産・営業利益・減価償却）
  - 違い: 試していない。

- **A11. FCF利回りがプラスの合図だけ買う**
  - ルール: 直近4四半期の（営業CF − 設備投資）÷ 時価総額 > 0。
  - 出典: Yartseva 2025（最も重要な要因、[PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)）
  - 証拠: 学術（結果で選んだ標本）
  - 検証: 新しいデータが要る（SECの営業CF・設備投資）
  - 違い: 試していない（EPSの条件とは別）。

- **A12. 若い会社（上場からの年数）で分ける**
  - ルール: データの最初の取引日から合図の日までの年数で分け、例えば10年未満と以上で成績を比べる（向きは両方を試す）。
  - 出典: Bessembinder Part IV（上位の株は統計的に若い、[Idea Farm](https://theideafarm.com/?p=8426)）、テンバガーは上場20年未満が半数（[マネーポスト](https://www.moneypost.jp/1318215/2/)）。反対: Greenwood（新しい会社が古い会社より上がっている業種は崩れやすい）
  - 証拠: 学術（向きが分かれる）
  - 検証: 一部できる（1999年より前の上場は区別できない）
  - 違い: 試していない。

- **A13. 政策金利の上げ局面では買う金額を減らす・見送る**
  - ルール: FREDの実効FF金利（DFF）が直近12か月で上がっている（例: +0.5ポイント以上）間の合図は金額を半分にする。
  - 出典: Yartseva 2025（翌年の超過リターンが約8〜12ポイント低い、[PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)）
  - 証拠: 学術（結果で選んだ標本）
  - 検証: できる（FRED）。2015年以降の上げ局面は2015〜2018年・2022〜2023年の2回だけで、当てはめすぎに注意。
  - 違い: 試したのは「S&P500のブレッドス」「50日線からの乖離」。金利の向きは試していない。

- **A14. 過去3年の市場が下がっている状態では慎重にする**
  - ルール: S&P500の過去36か月の上昇率がマイナスの間の合図は金額を半分にする、または見送る。
  - 出典: Cooper・Gutierrez・Hameed 2004、Daniel・Moskowitz 2016（[NBER](https://www.nber.org/papers/w20439)）
  - 証拠: 学術（崩れは主に空売りの側なので、買いだけのツールには弱い）
  - 検証: できる（指数の日足）。2015年以降、36か月がマイナスの期間はほぼないので、2015年以降の4期間では差がほとんど出ない見込み。
  - 違い: 試したのはブレッドス・50日線。3年の市場の状態は試していない。

- **A15. 寄り付きと引けの使い分け（夜間と日中）**
  - ルール: (a) 合図の日の引けで買う（引け成行。翌日の寄り付きで買う今の形と比べる）。(b) 2倍・損切り・期限の売りを、条件を満たした日の引けではなく翌日の寄り付きで行う（または逆）。まず台帳の合図銘柄の夜間（前日引け→寄り付き）と日中（寄り付き→引け）のリターンを分けて数える。
  - 出典: Lou・Polk・Skouras 2019（[LSE PDF](https://personal.lse.ac.uk/polk/research/TugOfWar.pdf)）
  - 証拠: 学術
  - 数字: 勢いの戦略の利益はほぼ全部が夜間に出て、日中は反対の符号が多い
  - 検証: できる（日足の始値・終値）
  - 違い: 試したのは「1日遅れで買う」（さらに遅らせる形）。こちらは逆に早める・売りの時刻を変える形。合図の日の引けで買うには、引けの少し前の株価で合図を判定する必要がある（実運用の差は優先表の9のように記録で測る）。

- **A16. Yartseva の逆張り（12か月安値の近くで買う）は採用しない方向の知見として扱う**
  - ルール: （参考）12か月の値幅の中の位置が低く、直前6か月で下げた株を買う。
  - 出典: Yartseva 2025（[PDF](https://www.open-access.bcu.ac.uk/16180/1/The%20Alchemy%20of%20Multibagger%20Stocks%20-%20Anna%20Yartseva%20-%20CAFE%20Working%20Paper%2033%20%282025%29.pdf)）。反対: George・Hwang 2004（52週高値に近い株は長期で戻らない、[Alpha Architect](https://alphaarchitect.com/the-secret-to-momentum-is-the-52-week-high/)）
  - 証拠: 学術（結果で選んだ標本）
  - 検証: できるが、恩株ツールの趣旨（勢いで2倍を狙う）と逆で、別のツールになる。
  - 違い: 「合図の後に−5〜−40%下がるのを待って買う」（試した）とは別で、上がっていない株を買う形。

**B. 持ち続ける・一部を売る・元本を回収する**

- **B1. 2倍での売る割合・段階を変える**
  - ルール: (a) 2倍で税込みの元本だけ（55.7%）ではなく、例えば40%・33%だけ売る。(b) 2倍で1/3、3倍で1/3、残りを恩株にする段階売り。
  - 出典: Akepanidtaworn ほか 2023（大きく動いた銘柄の売りはランダムに負ける、[NBER](https://www.nber.org/papers/w29076)）、DEV Community のバックテスト（売らないが最良、[DEV](https://dev.to/masaoshimadaopen/when-to-sell-winning-stocks-i-backtested-my-half-profit-take-rule-against-15-exit-strategies--322g)）
  - 証拠: 学術（間接）＋主張・個人の集計
  - 検証: できる
  - 違い: 試したのは「2倍で全部売る」（悪化）。売る割合を減らす・段階にする形は、「買い方・売り方の探索（480通り）」に入っていたかを確認してから行う。元本を回収しない形はツールの趣旨（恩株を作る）から外れるので、(b) のほうが趣旨に合う。

- **B2. 2倍の前の出口を、値動きに合わせた逆指値（ATR）に置き換える**
  - ルール: −30%の固定の損切りと189日の期限の代わりに、「買ってからの最高値 − k × ATR(42日)」を下回ったら翌日の寄り付きで売る（k = 5・7・10）。2倍で55.7%を売るのは今のまま。
  - 出典: Wilcox・Crittenden 2005（[PDF](https://www.cis.upenn.edu/~mkearns/finread/trend.pdf)）、Zarattini・Pagani・Wilcox 2025（[CXO](https://cxoadvisory.com/momentum-investing/all-time-high-trend-following)）
  - 証拠: 学術・データの集計（実運用の会社の著者）
  - 数字: 10 ATR で勝率49.3%、勝ち/負け2.56、期待値+15.2%、平均保有305日。2025年版は年率15.0%（市場11.2%、コスト前）
  - 検証: できる（日足の高値・安値・終値）
  - 違い: 試したのは固定％の早い損切り（−8〜−15%）、+30〜+75%後の買値への引き上げ、+50%後の50日線割れ。値動きの大きさに合わせて幅を変える逆指値は試していない。

- **B3. 2倍の前の期限（189日）を、勢いの続く期間に合わせて見直す**
  - ルール: 189日を252日に伸ばす、または「189日の時点で52週高値から−10%以内なら252日まで延長」とする。
  - 出典: Conrad・Yavuz 2016（小さく割安な勝ち株は6〜12か月にも月0.49%、[PDF](https://web.ics.purdue.edu/~myavuz/conrad_yavuz_RoF_2016.pdf)）、George・Hwang 2004（52週高値の近くは戻らない）
  - 証拠: 学術（間接）
  - 検証: できる
  - 違い: 売り方の探索（480通り）に期限の長さが入っていた可能性が高い。条件付きの延長（52週高値の近くだけ）は入っていなかったかを確認する。

- **B4. 買ってから3週間以内に+20%なら、8週間は損切りしない（IBDの8週間ルール）**
  - ルール: 買ってから15取引日以内に終値で+20%以上なら、買ってから40取引日は−30%の損切りを止める。
  - 出典: IBD（[ブログの転載](https://juliachencoding.blogspot.com/2023/06/the-8-week-hold-rule-ibd-university.html)）
  - 証拠: 実運用の規則（検証データなし）
  - 検証: できる
  - 違い: 試していない。ただし−30%の損切りは幅が広く、8週間で−30%まで下がる例は少ないと見られ、効果は小さい可能性が高い。

- **B5. 恩株の一部をクライマックス（急騰の頂点）で売る**
  - ルール: 恩株になってから、5日の上昇率がその上昇の始まり以来最大で、かつ200日線からの乖離が例えば+80%以上になったら、恩株の1/3を売る。
  - 出典: IBD・AAII（[AAII](https://www.aaii.com/journal/article/when-to-sell-and-nail-down-your-profits-while-you-still-have-them)）、Greenwood（加速は崩れを予測、[PDF](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)）
  - 証拠: 実運用の規則＋学術（業種単位）
  - 検証: できる（日足）
  - 違い: 試した恩株の出口（52週高値から−25〜−50%、200日線割れ）はすべて「下げたら売る」形。こちらは「上げすぎたら一部を売る」形。

- **B6. 恩株の比率の上限（口座の X% を超えた分を QQQ へ）**
  - ルール: 恩株1銘柄の時価が口座全体の25%（または10%・15%）を超えたら、超えた分を売って QQQ に移す。確認は月1回、または5/25ルールの帯（目標25%なら31.25%で戻す）。
  - 出典: T. Rowe Price（10%、[記事](https://www.troweprice.com/en/us/insights/concentrated-company-stock-reduce-concentration-risk)）、Swedroe の5/25（[A Wealth of Common Sense](https://awealthofcommonsense.com/larry-swedroe-525-rebalancing-rule/)）、J.P. Morgan（約4割が大崩れ、[Irish Times](https://www.irishtimes.com/business/personal-finance/extreme-winners-take-it-all-while-40-of-stocks-suffer-catastrophic-declines-1.1970035)）。反対: Bessembinder（少数の大当たり）、Rekenthaler（移しても同じくらい）
  - 証拠: 主張（資産運用会社の目安）＋データの集計（J.P. Morgan）
  - 検証: できる（税込みで計算する）
  - 違い: 試した恩株の出口・恩株をETFで持つ形とは別で、「値動き」ではなく「口座の中の比率」で売る。

- **B7. 恩株に時間の出口を付ける（保有2〜3年で半分）**
  - ルール: 恩株になってから504取引日（2年）か756取引日（3年）たったら半分を売る。P/S が合図の時より上がっていたときだけ売る形も試す。
  - 出典: Conrad・Yavuz 2016（大きく割高な勝ち株は12〜36か月に戻る）、Lee・Swaminathan 2000（勢いは5年で戻る）。反対: George・Hwang 2004（52週高値の近くは戻らない）、DEV Community（3年で売るは売らないより悪い: 中央値1.218 対 1.594）
  - 証拠: 学術（賛否あり）＋個人の集計
  - 検証: できる
  - 違い: 試した恩株の出口は値動き（高値からの下落・200日線）だけで、時間の出口は試していない。

- **B8. 年末の損出し（税）**
  - ルール: 毎年12月の年内受渡の最終日（2026年は12月28日）に、取得単価を割っている保有（2倍前の銘柄・恩株）があり、その年に2倍で売った利益があれば、含み損の銘柄を売って翌営業日に買い戻し、利益と通算する。
  - 出典: [マネックス証券](https://info.monex.co.jp/news/2025/20251215_03.html)、[マネーポストWEB](https://www.moneypost.jp/1244910)
  - 証拠: 主張（制度の説明）
  - 検証: できる（バックテストの税の計算が年単位で損益通算しているかの確認が要る。翌日の寄り付きとの差を費用として入れる）
  - 違い: 試していない。

- **B9. 恩株の途中の下げの目安を記録する（ルールは変えない点検）**
  - ルール: バックテストの恩株ごとに、恩株になってからの最大下落と、そこから高値を取り戻すまでの日数を数え、Bessembinder の目安（最も良い10年でも平均 −32.5%・10か月、前の10年で −51.6%・22か月）と比べる。
  - 出典: [CXO Advisory](https://www.cxoadvisory.com/?p=34495)
  - 証拠: 学術
  - 検証: できる
  - 違い: 点検。恩株の出口の案（試して見送り）を今後また出さないための根拠になる。

- **B10. 合図の後の大崩れの基準率を数える（ルールは変えない点検）**
  - ルール: 台帳の全合図（見送った合図を含む）で、合図から2年以内に−40%に達した割合を数え、Greenwood の業種の値（市場比+100%で54%）と比べる。6か月の市場比の上昇率で区切って、+100%・+150%・+200%で割合が上がるかを見る。
  - 出典: Greenwood・Shleifer・You 2019（[PDF](https://research.njit.edu/leir/sites/research.leir/files/2016_Bubbles_Fama.pdf)）
  - 証拠: 学術
  - 検証: できる
  - 違い: 点検。上昇率が大きいほど崩れやすいなら、「6か月の上昇が大きい順」という今の順番（同じ日の合図）を見直す根拠になる。

- **B11. 恩株の一部をカバードコールで持つ**
  - ルール: 恩株の半分に、1か月先・+10%の行使価格のコールを売り続ける。
  - 出典: J.P. Morgan 2024（[PDF](https://www.jpmorgan.com/content/dam/jpmorgan/documents/wealth-management/the-agony-and-the-ecstasy-2024.pdf)）
  - 証拠: 主張（資産運用会社の紹介）
  - 検証: 新しいデータが要る（オプションの価格）。値動きからブラック・ショールズで近い値は出せるが、大きく上がる勝ち株では上値を手放すので不利になりやすい。
  - 違い: 試していない。

ここまでで A1〜A16（16件）と B1〜B11（11件）の計27件。A16 は採用しない方向の知見、B9・B10 は点検なので、ルール変更の候補は24件。

### Inferences
**強い案（研究の裏付けがあり、今のデータで検証でき、まだ試していない）と理由**

1. **A1 直近の決算の反応（EAR）**: 学術の裏付けが厚く（EAR が過去の上昇率の予測力を包含）、決算日と日足だけで計算できる。EPSの条件（試した）とは違い、市場の評価そのものを使う。
2. **A2 決算日に上がった割合**: Chan（2003）の「材料のある値動きは続き、ない値動きは戻る」をそのまま当てはめられ、決算日とニュースの見出しのキャッシュがある。S&P500では効果が弱い可能性がある点を確かめる。
3. **A7 業種の勢いと過熱度**: 業種の勢い（Moskowitz・Grinblatt）と業種の急騰の崩れの確率（54%・81%）という具体的な数字があり、業種のデータもある。市場全体の見送り（試した）とは単位が違う。
4. **A4 中期の勢いと加速**: Novy-Marx は大型株で強いとされ、S&P500 に合う。Greenwood の「加速」とあわせ、日足だけで計算できる。
5. **A15 寄り付きと引けの使い分け**: 合図を変えずに執行だけを変える案で、まず台帳で夜間・日中のリターンを数えるだけで向きが分かる。安く試せる。
6. **A8 P/S**: 「大きく割高な勝ち株は1〜3年で戻る」（Conrad・Yavuz）は恩株を長く持つ形に直接かかわる。B/M の代わりに P/S を使う点は近似。
7. **B6 恩株の比率の上限**: 問4の答えをそのまま規則にした案で、これまでの値動きの出口とは別の形。最大下落率は良くなりやすいが年率が下がるおそれがあり、税込みで比べる必要がある。
8. **B7 恩株の時間の出口**: 試した恩株の出口はすべて値動きで、時間は試していない。ただし賛否の証拠があり、年率が下がる見込みも十分ある。
9. **B2 ATR の逆指値**: トレンドフォローの研究で「出口の作りが成績の多くを決める」とされ、固定％の損切り（試した）と違って銘柄の値動きに幅を合わせる。

**強い案から外した理由**
- A9・A10・A11（増資・投資・FCF）は研究の裏付けはあるが、新しいデータ（SECの財務）が要る。データを取るなら A11 → A10 → A9 の順（Yartseva で最も強いのが FCF 利回り）。
- A13・A14（金利・3年の市場）は、2015年以降の局面の数が少なく、4期間すべてで改善を示すのは難しい。A14 は2015年以降ほぼ発動しない。
- A3（売上の加速・サプライズ）は賛否が分かれ、売上の水準の条件（試した）が効かなかったことと合わせると期待が低い。ただしデータはあり、安く試せる。
- A5（出来高）は日足のキャッシュに出来高があるかの確認が先。
- A6（MAX）は優先表の7とほぼ重なるので、7の物差しの1つとして扱う。
- B1・B3 は「買い方・売り方の探索」と重なる可能性があり、まず探索の記録を確認する。
- B4・B5・B11 は実践の規則・主張だけで、数字の裏付けがない。

**長期の研究を「1年で2倍」に当てはめるときの注意（まとめ）**
- 「選ぶ」部分（2倍まで、長くても189日）に合うのは、6〜12か月の勢いの研究（Jegadeesh・Titman 系、Novy-Marx、George・Hwang、Lee・Swaminathan、決算の反応）である。100倍株・10倍株の研究（10〜25年）は、この部分の根拠にはしにくい。
- 「持ち続ける」部分（恩株）には長期の研究が合う。最強の株でも途中で30〜80%下げる（Bessembinder・Mayer）ので、値動きの出口は勝ち株を早く手放しやすい。一方、大きく割高な勝ち株は1〜3年で戻りやすい（Conrad・Yavuz）、4割の株は戻らない大崩れになる（J.P. Morgan）という結果もあり、比率の上限・時間の出口は「下落率を下げる代わりに年率を少し手放す」形として検証する価値がある。
- 研究の多くは数千銘柄の組の平均の差で、恩株ツールは2015年以降16回ほどの売買である。合図を絞る案はどれも売買の数をさらに減らすので、優先表の2・3（16回で判断する手順、試した数の割引）を先に当てる必要がある。

### Gaps
- 「6か月+100%・52週高値」の個別株を条件にした学術研究は見つからず、どの案も「似た条件の研究」からの当てはめである。
- 恩株ツールの「買い方・売り方・現金の探索」（480通り・550通り）と「720通りの合図の探索」に、A4（7〜12か月前の上昇）・B1（売る割合）・B3（期限の長さ）が入っていたかは、このメモでは確認していない（記録のファイルで確認が要る）。
- 日足のキャッシュに出来高（A5）があるか、SECの companyfacts から発行株数・総資産・営業CF（A9〜A11）が取れるかは確認していない。
