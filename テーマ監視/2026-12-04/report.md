# テーマ監視 2026-12-03

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -24.3%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -24.3%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 2つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -41.0% | +4.6% | **売り** | 終値 101.12 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -10.8% | +0.3% | **売り** | 損切り価格 467.47 を下回った（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） | 【未判定】（） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

- 並びは上の「買う順番」の表と同じ（RSの高い順。勝率の高い順ではない）。注文の値段・株数・逆指値は上の表を見る。勝率・1回平均は、そのルールの過去の成績（後知恵なしの監視銘柄・2015年〜の全部の合図）。
- 空き枠: 4（同時保有4銘柄まで。保有2、うちルールの売り2）。著者が【様子見】の候補を見送るかはユーザーが決める。

| 順 | 銘柄 | ルール | 過去の勝率 | 過去の1回平均 | RS | 時間外 | ルールの判定 | 著者の判定 |
|---|---|---|---|---|---|---|---|---|
| 1 | PANW（パロアルト・ネットワークス） | 順張り: ミネルヴィニ（トレンドテンプレート＋ベースの上抜け） | 42% | +0.1% | 99 | +0.4% | 買い（翌日の寄り付き）（S2なら見送る形・記録だけ） | 【様子見】（ミネルヴィニ） |
| 2 | MSI（モトローラ・ソリューションズ） | 順張り: 新高値（V2、担当: ミネルヴィニ） | 45% | +2.1% | 95 | +0.1% | 買い（翌日の寄り付き）（S2なら見送る形・記録だけ） | 【買い】（ミネルヴィニ） |

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 【ステージ3】（大上昇を経て30週移動平均線が水平化し、指数が線を下回って推移する天井圏。第2章「第3ステージ」）

2. **グループごとの局面**:
- 半導体｜ステージ3｜30週線横ばい・線の下
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜30週線下落・線の下
- AIサーバー・ストレージ・メモリ・端末｜ステージ3｜30週線横ばい・線の下
- 光・通信・ネットワーク｜ステージ4｜30週線下落・線の下
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜30週線下落・線の下
- AIプラットフォーム・クラウド｜ステージ4｜30週線下落・線の下
- AIソフト・セキュリティ・ITサービス｜ステージ2｜30週線上昇・線の上

3. **転換の兆し**: 出ている。テーマ指数の30週線水平化と下抜け（第2章）、対S&P500のレラティブ・ストレングス悪化（第4章）、7グループ中4グループが第4ステージ（下降局面）へ転落している内部崩壊（第3章・第8章）が天井・崩れの基準に該当。なお、50日線乖離・ニュース件数・マクロ経済条件による判定はマニュアルに規定なし。

4. **テーマの外**: 判定不能（ヒートマップのデータが省略されているため）

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_ミネルヴィニ_prompt_1

## MSI
1. **投資判断**: 【買い】（止める理由なし）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜第5章・第10章（第2ステージ新高値圏、禁止形状なし）
- 避けるべき時期（決算など）｜なし｜第7章（次回決算まで68日）
- 悪材料｜なし｜第8章（重大な悪材料の報道なし）
3. **現状パターンと価格**:
- 現状パターン: A（2年高値ブレイクで条件成立）
- 本日の発注: 翌日の寄り付きで成行
4. **注意点**: 寄り付き後の反落（スクワット）に備え、事前に定めた損切りラインを厳守すること。

## 1_ミネルヴィニ_prompt_2

## PANW
1. **投資判断**: 【様子見】（ピボット超過）
2. **止める理由の確認**:
- 本が禁じる形・状況｜あり｜ピボット+3%超の高値追い（第10章）[1]。
- 避けるべき時期（決算など）｜なし｜決算まで75日（第7章）。
- 悪材料｜なし｜報道なし（第8章）。
3. **現状パターンと価格**:
現状パターン: C（ピボット比+6.8%で追随）
押し目監視価格: 445.30（-3.6%）／再エントリー条件: 反発確認[2]
4. **注意点**: 追随厳禁。損切り15%は最大10%規律へ要修正（第13章）[3]。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | +14.5% | -4.1% | -2.9% | 3位 | 25% | 横ばい（-10.0%、+1.6%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | +12.3% | -5.4% | -10.6% | 6位 | 11% | 下落（-15.6%、-1.1%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | +11.2% | -7.9% | -25.3% | 7位 | 22% | 横ばい（-9.7%、+3.2%） |
| 光・通信・ネットワーク | 9 | +20.8% | +15.2% | -0.1% | 1位 | 67% | 下落（-4.1%、-0.8%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | +10.2% | -1.5% | -4.6% | 5位 | 47% | 下落（-5.0%、-1.2%） |
| AIプラットフォーム・クラウド | 11 | +6.8% | +3.2% | -0.4% | 2位 | 36% | 下落（-3.2%、-0.2%） |
| AIソフト・セキュリティ・ITサービス | 14 | +3.8% | -1.9% | -3.4% | 4位 | 36% | 上昇（+4.9%、+3.3%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **横ばい**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 739.18、100日線 756.92、20日前の線 758.61。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 10002.29、直近60取引日の最高値 13217.82 から -24.3%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-11-19〜2026-12-03）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 22件 | 28件 | 3.1 | 36件（2.2） | **悪いニュースが続いている** |
| AIサーバー・ストレージ・メモリ・端末（9） | 14件 | 13件 | 3.0 | 34件（3.8） | **良いニュースが多い** |
| AIプラットフォーム・クラウド（11） | 3件 | 3件 | 0.5 | 4件（0.4） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 1件 | 3件 | 0.4 | 4件（0.4） |  |
| AIソフト・セキュリティ・ITサービス（14） | 5件 | 1件 | 0.4 | 6件（0.4） |  |
| 光・通信・ネットワーク（9） | 1件 | 1件 | 0.2 | 1件（0.1） |  |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 2件 | 2件 | 0.2 | 4件（0.2） |  |

印のグループ（半導体）の最近の見出し: 2026-12-03 Micron upgraded, Instacart downgraded: Wall Street's top analyst calls（Yahoo Finance）／2026-12-03 Goldman Sachs downgrades NXP Semiconductors to Neutral from Buy, lowers price target to $300 from $325（TradingView）／2026-12-03 NXP Semiconductors downgraded to Neutral from Buy at Goldman Sachs（TipRanks）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-03 OpenAI, Microsoft, Apple tell firms nextgen security upgrade cannot wait（upi）／2026-12-03 Amazon, Apple, OpenAI and Anthropic Issue Encryption Warning: Why the World Must Upgrade Cybersecurity Now（theopenpress.in）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -24.3%（−15%以下が条件）、●A 前の1年の上げ +100.3%（+80%以上）、・B 雇用の伸び 137千人/月（2026-10まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝2つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -3.0%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 36%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | +4.8% | +42.7% | +20.7% | -18.6% | -29.9% |
| 2 | Lodging | +1.6% | +2.8% | +20.0% | +10.1% | +31.4% |
| 3 | REIT - Hotel & Motel | +2.9% | +1.5% | +17.0% | +15.5% | +53.5% |
| 4 | Discount Stores | -2.5% | +4.3% | +17.0% | +11.9% | +18.0% |
| 5 | Furnishings, Fixtures & Appliances | +4.7% | +9.3% | +15.7% | +36.8% | +23.5% |
| 6 | Rental & Leasing Services | +11.1% | +2.1% | +14.6% | +6.5% | +28.4% |
| 7 | Home Improvement Retail | -1.1% | +7.6% | +13.0% | +14.4% | -0.8% |
| 8 | Beverages - Wineries & Distilleries | +2.0% | +8.3% | +12.8% | +7.8% | -5.7% |
| 9 | Household & Personal Products | +0.6% | +6.3% | +12.8% | +23.3% | +16.0% |
| 10 | Security & Protection Services | +2.8% | +5.0% | +11.5% | +27.5% | +20.5% |
| 11 | Luxury Goods | +1.1% | +3.5% | +11.1% | -2.7% | +13.2% |
| 12 | Diagnostics & Research | +2.5% | -1.3% | +10.8% | +34.9% | +17.8% |
| 13 | Apparel Manufacturing | -1.3% | +0.3% | +10.8% | +2.8% | +6.0% |
| 14 | Insurance - Diversified | -1.0% | +2.2% | +10.8% | +18.1% | +12.8% |
| 15 | Broadcasting | +4.0% | +16.8% | +9.9% | +11.6% | -1.4% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 130位、Semiconductor Equipment & Materials 129位、Computer Hardware 135位、Communication Equipment 87位、Electronic Components 110位、Software - Infrastructure 91位、Software - Application 103位、Internet Content & Information 112位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| FFIV | 光・通信・ネットワーク | +18.1% | 3.4倍 | 391.90 | 上 | 81 | 上げ |
| PANW | AIソフト・セキュリティ・ITサービス | +14.2% | 3.0倍 | 461.91 | 上 | 99 | 上げ |
| CRWD | AIソフト・セキュリティ・ITサービス | +13.5% | 2.3倍 | 271.62 | 上 | 99 | レンジ |
| NBIS | AIプラットフォーム・クラウド | +12.2% | 1.2倍 | 114.85 | 下 | 6 | 下落相場 |
| FTNT | AIソフト・セキュリティ・ITサービス | +11.3% | 2.1倍 | 164.58 | 上 | 97 | 上げ |
| NXPI | 半導体 | +8.8% | 1.1倍 | 286.82 | 上 | 88 | 上げ |
| IBM | AIプラットフォーム・クラウド | +8.7% | 2.7倍 | 274.67 | 上 | 51 | 上げ |
| MCHP | 半導体 | +8.1% | 1.1倍 | 66.83 | 下 | 23 | 下落相場 |
| CSCO | 光・通信・ネットワーク | +7.5% | 1.7倍 | 109.06 | 上 | 70 | レンジ |
| AMD | 半導体 | +7.1% | 0.9倍 | 490.43 | 下 | 98 | 下げ |
| SNDK | AIサーバー・ストレージ・メモリ・端末 | +7.1% | 1.8倍 | 101.12 | 下 | 86 | 下げ |
| AKAM | 光・通信・ネットワーク | +6.8% | 1.3倍 | 101.44 | 上 | 21 | 上げ |
| MPWR | 半導体 | +6.3% | 0.8倍 | 1458.09 | 上 | 88 | 上げ |
| ACN | AIソフト・セキュリティ・ITサービス | +6.1% | 1.0倍 | 249.70 | 上 | 88 | 上昇相場 |
| SWKS | 半導体 | +6.0% | 0.8倍 | 81.94 | 下 | 82 | 下げ |
| LRCX | 半導体製造装置・材料・設計ソフト・計測 | +5.9% | 1.0倍 | 210.94 | 下 | 13 | 下落相場 |
| MU | 半導体 | +5.8% | 1.1倍 | 761.10 | 下 | 97 | 下げ |
| TER | 半導体製造装置・材料・設計ソフト・計測 | +5.8% | 1.0倍 | 254.92 | 下 | 11 | 下落相場 |
| DELL | AIサーバー・ストレージ・メモリ・端末 | +5.3% | 0.9倍 | 376.18 | 下 | 98 | 下げ |
| APP | AIプラットフォーム・クラウド | -5.1% | 0.8倍 | 400.83 | 上 | 19 | 上げ |
| CRM | AIソフト・セキュリティ・ITサービス | -4.9% | 3.2倍 | 182.88 | 下 | 7 | 下げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

| 銘柄 | 種類 | 前日比 | 出来高（50日平均の倍） | RS | 終値 |
|---|---|---|---|---|---|
| BIIB | 急騰・1年の高値更新 | +18.7% | 4.8倍 | 98 | 308.25 |
| REGN | 1年の高値更新 | +0.3% | 0.7倍 | 95 | 1001.37 |
| CPAY | 1年の高値更新 | +0.1% | 0.9倍 | 94 | 463.55 |
| ALLE | 1年の高値更新 | +0.5% | 0.9倍 | 93 | 192.74 |
| EXPD | 1年の高値更新 | +0.3% | 0.8倍 | 93 | 207.94 |

- ほかに1銘柄: WAT（1年の高値更新、RS 92）

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 101.12 | -41.0% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 490.43 | -10.8% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 578.87（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-02の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

パターン: A＝最新の足で採用ルールの条件が成立（押し目・ミネルヴィニ・新高値V2は翌日の寄り付きで成行、急落の底は合図の日の終値の2%下に指値で3取引日待つ。2026-11-03 ユーザー採用）。条件の成立が目前の銘柄（B）は、予約の注文をやめたので節6-3に参考として出す（2026-10-25 ユーザー決定）。

| 銘柄 | グループ | パターン | 種類 | ルールの過去の成績 | 終値 | 前日比 | RS | 50日線の傾き | 局面 | 当てはまった条件 | 次回決算予定日 | 注文の目安 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MSI | 光・通信・ネットワーク | A | 順張り: 新高値（V2、担当: ミネルヴィニ） | 1位（勝率45%・1回平均+2.1%） | 565.67 | +1.0% | 95 | +5.5% | 上昇相場 | 監視銘柄のRS上位10以内（9位）、トレンドテンプレート8条件、RS 95（≧90）、終値が直前20日の最高値（終値）560.12を上回る、上げ下げの出来高比（50日）1.61（≧1.3）、終値が直前2年の最高値560.90以上（上値のレジスタンスなし） | 2027-02-09（68日後） | 翌日の寄り付きで買い。損切り: 買値の15%下。手じまい: 引けで50日線を割った翌日の寄り付き。**株数の目安: 4株**（2,384ドル÷565.67。今日の終値。寄り付きの値段で変わる）、購入金額 約2,263ドル |
| PANW | AIソフト・セキュリティ・ITサービス | A | 順張り: ミネルヴィニ（トレンドテンプレート＋ベースの上抜け） | 4位（勝率42%・1回平均+0.1%） | 461.91 | +14.2% | 99 | -0.8% | 上げ | ピボット（ベースの高値、2026-10-06）432.33を出来高3.0倍で上抜け、ベース41日・調整幅30% | 2027-02-16（75日後） | 翌日の寄り付きで買い。ただし寄り付きが445.30（ピボット+3%）を超えたら見送り。損切り: 買値の15%下。手じまい: 引けで50日線を割った翌日の寄り付き。**元の株で買う**（2倍ETF PALU のある銘柄だが、S&P500が20週線で「下落」の局面のため。案1）。**株数の目安: 5株**（2,384ドル÷461.91。今日の終値。寄り付きの値段で変わる）、購入金額 約2,310ドル |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

- 2倍ETF: 2倍ETFがある銘柄（ユーザーがムームー証券で買えることを確認した38銘柄のうち、目減りが年15%未満のもの）は、株の代わりに2倍ETFを買う（2026-10-04 ユーザー決定。`バックテスト結果/2倍ETFを使う決まり.md`。年率 約27%→約33%、確定した損益だけの最大下落率 約30%→約31%、含み損込みは約33%→約45%）。買う金額は株と同じ（資金の25%）。合図・損切り（元の株の買値の15%下＝ETFでは約30%下）・手じまいはすべて元の株の値段で判定する。指値・逆指値はETFの値段に直して置く。どのETFかは `新分析ツール/2倍ETFの対応表.json`（売買代金が1日500万ドル以上で、直近1年の目減りが一番小さいもの）。**2倍ETFで買うのは、S&P500が20週線（100日線）で「上昇」の局面のときだけ。横ばい・下落の局面では元の株で買う**（案1、2026-10-13 ユーザー採用。買う日に決め、買った後は局面が変わってもそのまま持つ。`バックテスト結果/流れ（市場の局面）を使う形.md`）。

- ルールの過去の成績: 今の売りのルールで、後知恵なしの監視銘柄・2015年〜の全部の合図の1回ごとの成績（2026-10-02計算、`新分析ツール/バックテスト結果/ルールごとの成績.md`）。順位は1回平均（1回の売買で平均いくら増えるか）の順。表はパターン（A→B）ごとに、この順位の良い順に並べた（表示の順番だけ。買う順番・件数の上限は変えていない。候補の選び方を変えても成績は変わらなかったため。2026-10-02 ユーザーの指示）。著者には渡さない。

- 悪いニュースが続いているグループ（半導体）の候補（記録だけ。売買のルールは変えない。著者には渡さない）: なし

- 候補の数: 空き枠4（同時保有4銘柄まで。保有2、うち今日ルールの売りが成立2）＋予備2件まで表に出した（2026-10-25 ユーザー決定）。省いた候補はない。

- テーマの外の候補（グループが「テーマの外」）: 監視銘柄の候補で枠が埋まらないときに使う（監視銘柄の候補を先に買う）。S&P500の今の構成銘柄のうち監視銘柄でない銘柄から、RS≧90・30週線が上向きで終値がその上・業種の3カ月の強さが上位20%の12銘柄を調べ、空き枠2つ分まで出した。バックテストでは、テーマの外の強い銘柄で空き枠を埋めると、テーマが弱い時期の成績が支えられた（`バックテスト結果/半導体・AIに特化した場合.md`。2026-10-01 ユーザー決定）。

- RS≧80の押し目（ボリンジャーIII）は、バックテストで成績がより安定していた（PF3.27、最大下落20%）。

## 6-3. 参考: 条件の成立が目前の銘柄（予約は注文しない・著者には送らない）

2026-10-25 ユーザー決定: 予約（逆指値・指値）の注文はやめ、参考の表示だけにする。毎朝のツールと同じ条件・値段で予約の約定をバックテストに入れると、どの形も年率が下がった（後知恵なし 35.7%→30.7〜34.2%、87銘柄 45.6%→34.2〜42.6%。`バックテスト結果/点検_2026-10-25/`）。引けで条件がそろえば、翌朝の節6に買いの候補（A）として出る。各ルールでRSの高い順に2件まで。

| 参考の銘柄 | グループ | 種類 | 終値 | 前日比 | RS | 当てはまった条件 | 条件がそろう目安の価格（注文はしない） |
|---|---|---|---|---|---|---|---|
| EMR | データセンターの電力・冷却・部品・受託製造・建設 | ミネルヴィニ（ピボットの手前） | 169.50 | +1.0% | 80 | ピボット（ベースの高値、2026-11-04）171.39まで1.1%、ベース20日・調整幅12% | 171.39（この値を上回って引け、ほかの条件もそろうと翌朝の買いの候補（A）。目安） |


# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-03の引け時点。出典は headlines.md の見出し。検索で日付確認できたものだけ検索と明記）

## テーマ全体の下げの原因
- 当日は下げではなく反発日（1週で+5%以上のグループが6つ、−5%以下はなし）。ただし2節の早めの警告・S2は出ているため5観点を確認。
- 市場全体: 米国株はまちまち、サイバーセキュリティが急伸、Nvidia CEOの上院証言（Reuters 12/3、WSJ 12/3、Motley Fool 12/3）。Dow 8日ぶり反落、Salesforce・Nvidiaが下げた（Kiplinger 12/3、京都新聞 12/3）。
- 下げた監視銘柄は APP -5.1%・CRM -4.9% のみ。個別の原因の見出しは見つからなかった（検索「AppLovin stock down December 3 2026」でも12/3の記事なし）。
- 信用: Oracle の5年CDSが過去最高水準（Barchart 12/3。検索で11/24に約356bpの報道）。社債・格付けのテーマ全体の新しい悪材料の見出しは見つからなかった。
- 経済指標・金利・要人発言: Bessent発言の見出し（Benzinga 12/3）、Nvidia CEOの上院証言。大手決算は引け後（下記）。
- 「〇〇ショック」の呼び名: 該当する報道は見つからなかった（検索語「ショック 株」は無関係な記事のみ）。

## 引け後・時間外の材料
- NRG: 時間外 -6.2%（102.86→96.50）。原因の見出しは見つからなかった（検索でも12/3の記事なし）。
- SNDK（保有）: 時間外 +4.6%。原因の見出しは見つからなかった（引けまでは Investing.com 12/3「surging」、24/7 Wall St. 12/3「+9〜11%、100ドルが視野」）。
- Salesforce（CRM）: 時間外 -9%（株探 12/3、Yahoo!ファイナンス 12/3）。C3.ai: 時間外 -19%、通期見通しを取り下げ（24/7 Wall St. 12/3）。Veeva -7%（Yahoo Finance 12/3）。Snowflake: 時間外で上昇、4四半期連続で成長が加速（Yahoo Finance 12/3、株探は「好決算も下落」と別の見出しあり）。
- PANW・AMD・MSI: 時間外 +0.1〜+0.4%（動きなし）。

## 急騰・急落銘柄（前日比±5%以上）
- FFIV +18.1%: ポスト量子セキュリティの動きで16%上昇（Seeking Alpha 12/3）。PANW・Rapid7・Tenable・F5・Fastlyがそろって急騰（StockStory 12/3）。
- PANW +14.2%、CRWD +13.5%、FTNT +11.3%: サイバーセキュリティ株の急伸（Reuters 12/3、Motley Fool 12/3）。AIがサイバーセキュリティを不要にするとの見方が行き過ぎとするBarron's 12/3の記事あり。
- NXPI +8.8%: Goldmanが中立に格下げ、目標株価300ドルへ（TradingView 12/3）。上昇との関係は見出しでは不明。
- MU +5.8%: Goldmanが格上げ（Barron's 12/3、Yahoo Finance 12/3）。MRVL +4.9%、AMD +7.1%: 半導体の反発（24/7 Wall St. 12/3）。
- LRCX +5.9%・TER +5.8%: Applied Materialsの2027年見通し（24/7 Wall St. 12/3）がチップ装置株に追い風。
- MCHP +8.1%、IBM +8.7%、CSCO +7.5%、NBIS +12.2%、AKAM +6.8%、ACN +6.1%、SWKS +6.0%、DELL +5.3%、MPWR +6.3%: 原因の見出しは見つからなかった。
- APP -5.1%、CRM -4.9%（出来高3.2倍。引け後に決算）: 原因の見出しは見つからなかった。

## 監視外の注目銘柄
- BIIB +18.7%（出来高4.8倍）: 原因の見出しは見つからなかった（検索でも12/3の記事なし）。バイオ・医薬でテーマ外。
- REGN・CPAY・ALLE・EXPD: 1年の高値更新。原因の見出しは見つからなかった（業種: バイオ・決済・建材セキュリティ・物流）。

## PANW（候補）
- 11/30 急騰（Benzinga、Investing.com）。12/1 Michael Burryが売りを仕掛ける計画で3%下落（24/7 Wall St.）。12/3 +14.2%（上記）。
- 決算: 直近の発表分は取得不可。予想の修正（直近30日）: 確認できず。
- 悪材料: あり（Burryの空売り計画の報道 12/1）。

## MSI（候補）
- 12/2 CEO・CFOが約3,100万ドルの株を売却（TradingView 12/2、24/7 Wall St. 12/3）。12/2 CFOがBarclays技術会議に参加（Business Wire）。
- 決算: 直近の発表分は取得不可。予想の修正（直近30日）: 確認できず。次回決算日の公式発表は確認できず。
- 悪材料: あり（役員の大口売却）。

## SNDK（保有）
- 11/27 +10%（24/7 Wall St.）。12/2 下落（Yahoo Finance）。12/3 急騰（Investing.com）。
- 12/3 Bridgewaterが保有を317株から66,756株に増加（24/7 Wall St.）。
- 悪材料: 確認できず。

## AMD（保有）
- 12/1 上昇（Yahoo Finance）。12/3 +6%、Intel +4%（24/7 Wall St.）。
- 悪材料: 確認できず。

## テーマ全体の大きなニュース（直近1週間）
- Marvell: Lumentum買収（全株式、約1,150億ドル）の詳細が出て決算後に下落（Barron's 12/2、Yahoo Finance 12/2）。MPWRなどAI関連にも波及（Startup Fortune 12/1）。
- STMicroelectronicsがPICadvancedを買収、シリコンフォトニクス強化（Hackster.io 12/3）。LITE・AAOIが+6%。
- Nvidia CEOの上院証言（Reuters 12/3）。11/26頃の光通信株のAI関連の売り（24/7 Wall St. 11/27）。
- TrendForceのDRAM警告（24/7 Wall St. 11/27）。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: なし
- 1週で+5%以上のグループ: 光・通信・ネットワーク（+20.8%）、半導体（+14.5%）、半導体製造装置・材料・設計ソフト・計測（+12.3%）、AIサーバー・ストレージ・メモリ・端末（+11.2%）、データセンターの電力・冷却・部品・受託製造・建設（+10.2%）、AIプラットフォーム・クラウド（+6.8%）

## 0. 時間外（引け後）の値動き（2026-12-03 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| NRG | 監視 | 102.86 | 96.50（17:18 ET） | **-6.2%** |
| SNDK | 保有 | 101.17 | 105.83（17:18 ET） | +4.6% |
| PANW | 候補 | 461.96 | 463.57（17:18 ET） | +0.4% |
| AMD | 保有 | 490.29 | 491.89（17:18 ET） | +0.3% |
| MSI | 候補 | 565.40 | 565.67（16:05 ET） | +0.1% |

## 1. 市場全体（2026-12-03）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/3 Kiplinger | Dow Snaps Winning Streak as Salesforce, Nvidia Tumble: Stock Market Today
- 12/3 24/7 Wall St. | Stock Market Today: Dow, S&P 500, and Nasdaq in Focus in Morning Trading
- 12/3 Benzinga | Stock Market Today: Dow, S&P 500, Nasdaq Futures Fall as Scott Bessent Touts ‘Unequivocal Success’ in Ira
- 12/3 Around Prague | Stock Market Today: Dow Falls 275 Points, S&P 500 and Nasdaq Slip as Nvidia and Crypto Selloff Weigh
- 12/3 24/7 Wall St. | S&P 500 Today: What Investors Need to Know After the Stock Market Opened

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/3 The Motley Fool | Stock Market Today, Dec. 3: Wall Street's AI Trade Takes a Turn as Cybersecurity Stocks Surge and Nvidia CEO Faces Congress
- 12/3 Beinsure | Dow Jones Industrial Average (DJIA) stock market today: Seven-day winning streak under pressure

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/3 Reuters | 米国株式市場＝まちまち、サイバーセキュリティー関連は急伸
- 12/3 Yahoo!ニュース | 米国株式市場＝まちまち、サイバーセキュリティー関連は急伸（ロイター）
- 12/3 京都新聞デジタル | ＮＹ株８日ぶり反落、１００ドル安

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/3 Yahoo Finance | 3 Non U.S. AI Chip Stocks Investors May Watch As Nvidia Pressure Spreads
- 12/3 Opening Bell Daily | Boring stocks are beating the AI trade by a mile
- 12/3 24/7 Wall St. | Chip Equipment Stocks Just Got a Big 2027 Forecast From Applied Materials
- 12/3 Barron's | Lattice Semiconductor Stock Soars. Why the Chip Maker Could Cash In on a Security Overhaul of AI Data Centers.
- 12/3 WSJ | U.S. Stocks Mixed After Nvidia CEO’s Senate Testimony

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/3 Allianz Trade | The great credit divergence: How USD, EUR and GBP markets drifted apart
- 12/3 InvestmentNews | AI trade crowded? Where three strategists see 2027 returns coming from
- 12/3 Barchart.com | Oracle’s Credit Default Swap Spreads Hit Record Highs. What It Means for ORCL Stock.
- 12/3 Forbes | The Best CD Rates Of December 2026 (Up To 5.40% APY)
- 12/3 UBS | Hedge funds: The Red Thread – Alternatives

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/3 EBC Financial Group | 国家支援策が中国株の上昇を促したが、見通しは依然として不透明だ
- 12/3 ライブドアニュース | 「ヒートショック」冬場の入浴は〇〇度が適切？知っておきたい『安全な入浴法』【医師解説】 (2026年12月3日掲載)
- 12/3 ライブドアニュース | 訃報【野田義治（80歳）】イエローキャブ元社長 敗血症性ショックのため 12月10日に青山葬儀所で社葬 (2026年12月3日掲載)
- 12/3 ライブドアニュース | 【米国株】急反発から二番底は来る？過去76年のデータで判明したナスダック100・S&P500の安心できる2つの回復ライン
- 12/3 ライブドアニュース | 野田義治さん 死因は敗血症性ショック 心臓検査・処置後に肺炎で体調急変 (2026年12月3日掲載)

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/3 Yahoo Finance | Veeva Stock Falls 7% After Hours; Q4 Forecast Calls for Flat Sales: Rapid Earnings Reaction
- 12/3 24/7 Wall St. | C3.ai Stock Plunges 19% After Hours as It Pulls Its Full-Year Forecast
- 12/3 TradingView | Can Extended Trading and Treasury Clearing Boost CME Group's Growth?
- 12/3 24/7 Wall St. | American Eagle Stock Sinks 10% After Hours as Its Namesake Brand Slips
- 12/3 Yahoo Finance | Snowflake Stock Pops After Hours as Growth Speeds Up for a 4th Straight Quarter

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/3 株探 | セールスフォース、決算受け時間外で９％安＝米国株個別
- 12/3 Yahoo!ファイナンス | スノーフレイク、決算受け時間外で上昇＝米国株個別(株探ニュース)
- 12/3 Yahoo!ファイナンス | セールスフォース、決算受け時間外で９％安＝米国株個別(株探ニュース)
- 12/3 株探 | スノーフレイク、決算受け時間外で上昇＝米国株個別
- 12/3 株探 | スノーフレイク、好決算も下落 ＡＩ関連の需要拡大に依然慎重な見方が根強い＝米国株個別
- 12/3 株探 | ウィリアムズが時間外で上昇＝米国株個別
- 12/3 BigGo ファイナンス | 米ベーヴァ・システムズ、第3四半期は予想超えも第4四半期利益見通しが失望を誘い時間外で株価下落

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/3 OrangeSlices AI | When Every Proposal Is Great: VA Acquisition Chief Discusses AI and the Shift Toward Demonstrated Capability
- 12/3 Dealroom | Zeta Global to acquire Tealium for $525M to build AI data infrastructure
- 12/3 Nasdaq | Tesla-SpaceX Merger Odds on Kalshi Top 75%. Here's Why Investors Might Love It.
- 12/3 Hackster.io | STMicroelectronics Boosts Its Silicon Photonics Chops with the Acquisition of PICadvanced
- 12/3 GovCon Wire | Quantum Sky Closes Sprezzatura Acquisition
- 12/3 Pulse 2.0 | Circeus Expands AI Software Portfolio With Testersuite Acquisition
- 12/3 BigGo Finance | STMicroelectronics to Acquire Portugal's PICadvanced, Targeting AI Data Center Optics Demand
- 12/3 The Tech Buzz | Tesla-SpaceX Merger Talks Target Christmas Deal Deadline

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-11-27〜2026-12-03 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 +7.1%、1週 -8.6%、時間外 +4.6%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/27 24/7 Wall St. | SanDisk Jumps 10% as Investors Return to Beaten-Down Memory Stocks; Micron and SK Hynix Rise 6% Despite TrendForce DRAM Warning
- 12/2 Yahoo Finance | Why Sandisk Stock Is Down Today
- 12/3 Investing.com | Why is SanDisk stock surging today?

#### Yahooファイナンス
検索語: `SNDK`
- 12/3 24/7 Wall St. | Billionaire Ray Dalio’s Bridgewater Grew Its SanDisk Stake From 317 Shares to 66,756
- 12/3 24/7 Wall St. | Jim Cramer Picks Micron Over SK Hynix as Both Rise 5%; SanDisk Surges 11%
- 12/3 24/7 Wall St. | SanDisk Rallies 9% With $100 in Sight: Is SNDK the Best Value in Tech Today?

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 +7.1%、1週 +20.8%、時間外 +0.3%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/1 CNN | AMD Stock Quote Price and Forecast
- 12/1 Yahoo Finance | Why AMD Stock Is Up Today
- 12/1 Investing.com | Why is Advanced Micro Devices stock rallying today?

#### Yahooファイナンス
検索語: `AMD`
- 12/3 24/7 Wall St. | AMD Rises 6%, Intel Advances 4% as Chip Traders Pick Winners; NVIDIA Dips as Jensen Huang Faces Senate Hearing
- 12/3 Reuters | Wall Street ends mixed after US senators grill Nvidia CEO
- 12/3 Simply Wall St. | AMD (AMD) Stock Could Trade Below Fair Value As Its 292% Run Continues

### PANW（Palo Alto Networks, Inc.、候補、AIソフト・セキュリティ・ITサービス、前日比 +14.2%、1週 +29.7%、時間外 +0.4%）

#### Googleニュース
検索語: `Palo Alto Networks stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/30 Benzinga | Why Is Palo Alto Networks Stock Surging on Monday?
- 11/30 Investing.com | Why is Palo Alto Networks stock surging today?
- 12/1 24/7 Wall St. | Palo Alto Networks Falls 3% as Michael Burry Plans to Bet Against It; Zscaler Declines 3%, Fortinet Slips

#### Yahooファイナンス
検索語: `PANW`
- 12/3 Barrons.com | Investors Are Betting AI Will Make Cybersecurity Obsolete—and Overpaying for the Fix
- 12/3 Barrons.com | What the S&P 500’s Midday Comeback Says About This Market
- 12/3 Investor's Business Daily | CrowdStrike, IBD Stock Of The Day, Girds For AI Hacker Battle

### MSI（Motorola Solutions, Inc.、候補、光・通信・ネットワーク、前日比 +1.0%、1週 +4.6%、時間外 +0.1%）

#### Googleニュース
検索語: `Motorola Solutions stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/30 Investor's Business Daily | Motorola, Zscaler Among 9 Hot Prospects On Various IBD Best Stock Lists
- 12/2 MarketWatch | Motorola Solutions Inc. stock outperforms competitors on strong trading day
- 12/2 TradingView | Motorola Solutions Insiders Sold Shares Worth Over $31M
- 12/3 24/7 Wall St. | Motorola’s CEO and CFO Sold $31 Million of Stock Right Before a 52-Week High

#### Yahooファイナンス
検索語: `MSI`
- 11/27 GuruFocus.com | ETFs Are Net Sellers of Motorola Solutions (MSI) on Wednesday
- 11/27 Trefis | Is Axon Stock Priced Right Against Its Peers?
- 12/2 Business Wire | Jason Winkler, Executive Vice President and CFO, Motorola Solutions, to Participate in the 2026 Barclays Global Technology Conference

### NRG（NRG Energy, Inc.、データセンターの電力・冷却・部品・受託製造・建設、前日比 +1.1%、1週 +11.9%、時間外 -6.2%）

#### Googleニュース
検索語: `NRG Energy stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/30 Yahoo Finance | NRG Energy, Inc. (NRG) is Attracting Investor Attention: Here is What You Should Know
- 11/30 TradingView | Can CEG's Completed PJM Asset Sale Improve Financial Flexibility?
- 12/2 Yahoo Finance | Transitory Headwinds Give Way to Stronger Earnings Growth for NRG Energy (NRG)
- 12/2 Stock Traders Daily | (NRG) Price Dynamics and Execution-Aware Positioning

#### Yahooファイナンス
検索語: `NRG`
- （新しい見出しなし）

## 4. 引けまでに大きく上げた銘柄（2026-11-27〜2026-12-03 の見出し）

### COHR（Coherent Corp.、光・通信・ネットワーク、前日比 +3.6%、1週 +37.6%、時間外 +0.5%）

#### Googleニュース
検索語: `Coherent stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/27 24/7 Wall St. | Coherent Jumps 12% as Optical Stocks Rebound From Wednesday's AI Selloff; Applied Optoelectronics and Lumentum Rise 7%
- 11/30 Investing.com | Why is Coherent stock rallying today?
- 11/30 Coinpedia | Coherent Stock Soars 14% As AI Optical Chip Stocks Rally
- 11/30 Yahoo Finance | Coherent Cascaded 40% Lower Over 6 Months: This Massive Bank Predicts 96% Gains From Here

#### Yahooファイナンス
検索語: `COHR`
- 12/2 TIKR | Lumentum Ends Higher With Marvell After a Premarket Slide. Marvell’s CEO Is “Increasingly Optimistic” the Deal Closes by 2027
- 12/3 24/7 Wall St. | Lumentum and Applied Optoelectronics Rise 6% as STMicroelectronics Buys a Photonics Startup; Coherent Climbs 5%
- 12/3 24/7 Wall St. | Marvell ‘s  22% Month Long Down Turn: This Wall Street Investment Bank Remains Resolute That 125% Gains Will Come Even After Earnings and All-Stock Lumentum Deal

### LITE（Lumentum Holdings Inc.、光・通信・ネットワーク、前日比 +4.3%、1週 +28.5%、時間外 +1.2%）

#### Googleニュース
検索語: `Lumentum stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/1 MarketWatch | Marvell’s stock falls as pending Lumentum deal clouds over upbeat earnings
- 12/2 Yahoo Finance | Marvell stock tumbles following Q3 results as Lumentum deal concerns worry investors
- 12/2 Barron's | Marvell Stock Falls After Earnings as Details of $115 Billion Lumentum Bet Emerge
- 12/3 Investing.com | Why is Lumentum stock surging today?

#### Yahooファイナンス
検索語: `LITE`
- 12/3 24/7 Wall St. | Millennium Added $1B+ to Broadcom While Dalio Cut Marvell Again—Why Hedge Funds Favor Broadcom’s Scale

### FFIV（F5, Inc.、光・通信・ネットワーク、前日比 +18.1%、1週 +23.6%、時間外 +0.0%）

#### Googleニュース
検索語: `F5 stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/1 MarketWatch | F5 Inc. stock outperforms competitors on strong trading day
- 12/3 Seeking Alpha | F5 shares surge 16% amid post-quantum security push (FFIV:NASDAQ)
- 12/3 StockStory | Palo Alto Networks, Rapid7, Tenable, F5, and Fastly shares skyrocket, what you need to know
- 12/3 Yahoo Finance | Why Is Toast (TOST) Down 0.8% Since Last Earnings Report?

#### Yahooファイナンス
検索語: `FFIV`
- 12/1 Business Wire | F5 and SCX.ai Partner to Deliver Secure, Sovereign AI Inference Across Australia and New Zealand
- 12/1 MT Newswires | F5 Teams Up With SCX.ai to Provide Sovereign AI Inference in Australia, New Zealand
- 12/1 Zacks | Cloudflare Surges 21% in 3 Months: Should You Hold or Fold the Stock?

### MU（Micron Technology, Inc.、半導体、前日比 +5.8%、1週 +26.6%、時間外 +1.1%）

#### Googleニュース
検索語: `Micron stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/27 Yahoo Finance | Why Is Micron Technology Stock Surging Today?
- 12/3 Barron's | Micron Stock Gets an Upgrade From Goldman. Why the Memory Boom Will Roll On.
- 12/3 Nasdaq | Why Micron Stock Is Up Today
- 12/3 The Motley Fool | Prediction: Micron Technology Stock Will Go Parabolic After Dec. 17

#### Yahooファイナンス
検索語: `MU`
- 12/3 Investor's Business Daily | Tariff Refunds 'Flatter' U.S. Earnings Growth. But Just How Much?

### MRVL（Marvell Technology, Inc.、半導体、前日比 +4.9%、1週 +23.3%、時間外 +0.9%）

#### Googleニュース
検索語: `Marvell stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/1 Investor's Business Daily | Marvell Technology Edges Above Q3 Estimates, Tops Views With Outlook

#### Yahooファイナンス
検索語: `MRVL`
- 12/3 24/7 Wall St. | Marvell Rallies 6% as Chip Stocks Rebound During Huang’s Senate Testimony; Arm and Applied Materials Gain 5%

### MPWR（Monolithic Power Systems, Inc.、半導体、前日比 +6.3%、1週 +22.1%、時間外 -0.0%）

#### Googleニュース
検索語: `Monolithic Power Systems stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/1 Startup Fortune | Monolithic Power Systems slides after hours as Marvell's selloff reaches AI suppliers
- 12/1 StockInvest.us | Monolithic Power Systems Stock Price Forecast. Should You Buy MPWR?
- 12/1 MarketWatch | Monolithic Power Systems Inc. stock outperforms competitors on strong trading day
- 12/3 Investing.com South Africa | Monolithic Power Systems CFO sells $28,000 in stock By Investing.com

#### Yahooファイナンス
検索語: `MPWR`
- 12/1 Kiplinger | 5 Stocks to Buy Now, According to Wall Street Experts
- 12/1 Trefis | Is Monolithic Power Stock Too Dependent On One Big Bet?
- 12/2 TIKR | Navitas Soars 28% in a Week With Chip Stocks, but It’s Still Down 76% From Its June High
