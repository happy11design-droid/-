# テーマ監視 2026-12-01

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -25.2%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -25.2%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 2つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -45.2% | -2.3% | **売り** | 終値 93.87 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -15.7% | -0.9% | **売り** | 終値 463.7 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

候補なし

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 【ステージ3】（30週線が横ばいで、指数が線の下に位置する天井圏 [1, 2]、第2章・第8章）

2. **グループごとの局面**:
- 半導体｜ステージ3｜30週線横ばい・下乖離 [1, 3]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜30週線下落・下乖離 [3, 4]
- AIサーバー・ストレージ・メモリ・端末｜ステージ3｜30週線横ばい・下乖離 [1, 3]
- 光・通信・ネットワーク｜ステージ4｜30週線下落・下乖離 [3, 4]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜30週線下落・下乖離 [3, 4]
- AIプラットフォーム・クラウド｜ステージ4｜30週線下落・下乖離 [3, 4]
- AIソフト・セキュリティ・ITサービス｜ステージ2｜30週線上昇・上乖離 [3, 5]

3. **転換の兆し**:
出ている。
・テーマ指数の30週線横ばい・下乖離：第2ステージの上昇力喪失と第3ステージ天井形成（第2章 [1]、第8章 [6]）
・対S&P500の相対力（RS）悪化：市場平均に劣後する危険信号（第4章 [7, 8]）
・過半の4グループがステージ4転落：内部崩壊の進行（第3章 [9, 10]）
※なお50日線・40%警告・S2急落・マクロ条件・ニュース見出しはマニュアルに規定なし [11, 12]。

4. **テーマの外**:
判定不能（ヒートマップデータが省略されており読み取れないため [12]）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_ボリンジャー_prompt_1

## AMD
1. **投資判断**: 【保有継続】（本基準の早期手じまい理由なし）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜反転反発途上でM型トップ等の危険な天井型なし（第13章）
- 避けるべき時期（決算など）｜なし｜マニュアルに規定なし（次回決算は2027-02-02）
- 悪材料｜なし｜マニュアルに規定なし（ニュースに該当なし）
3. **現状パターンと価格**:
- 現状パターン: 該当なし（保有中）
- 売りの予約注文: 〈指値売り〉579.71（現在値比 +25.0%）
4. **注意点**: 本の早期手じまい理由は皆無のため、スクリプト固有の損切り等の判定に従って管理すること。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | +4.8% | -4.9% | -0.3% | 2位 | 31% | 横ばい（-10.8%、+2.0%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | +2.6% | -6.8% | -10.5% | 6位 | 11% | 下落（-16.3%、-0.9%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | +4.7% | -9.8% | -16.8% | 7位 | 22% | 横ばい（-10.1%、+3.4%） |
| 光・通信・ネットワーク | 9 | +8.2% | -1.5% | -9.4% | 4位 | 44% | 下落（-8.5%、-0.8%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | +4.5% | -3.3% | -5.1% | 3位 | 37% | 下落（-6.5%、-1.0%） |
| AIプラットフォーム・クラウド | 11 | +6.0% | -1.9% | +0.4% | 1位 | 36% | 下落（-4.3%、-0.0%） |
| AIソフト・セキュリティ・ITサービス | 14 | +4.9% | -10.5% | -10.1% | 5位 | 29% | 上昇（+2.1%、+3.4%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **横ばい**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 739.05、100日線 757.12、20日前の線 758.12。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 9883.19、直近60取引日の最高値 13217.82 から -25.2%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-11-17〜2026-12-01）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| AIサーバー・ストレージ・メモリ・端末（9） | 21件 | 10件 | 3.4 | 26件（2.9） | **悪いニュースが続いている**・**良いニュースが多い** |
| 半導体（16） | 25件 | 17件 | 2.6 | 8件（0.5） |  |
| AIプラットフォーム・クラウド（11） | 7件 | 2件 | 0.8 | 6件（0.5） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 1件 | 3件 | 0.4 | 9件（1.0） |  |
| 光・通信・ネットワーク（9） | 1件 | 3件 | 0.4 | 7件（0.8） |  |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 1件 | 2件 | 0.2 | 3件（0.2） |  |
| AIソフト・セキュリティ・ITサービス（14） | 0件 | 2件 | 0.1 | 7件（0.5） |  |

印のグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-01 Seagate Is Much Cheaper But The Upcycle Has A Timeline Now (Rating Downgrade) (STX)（Seeking Alpha）／2026-11-30 Apple new (RED) lineup includes AirPods, HomePod and AirTag - but the iPhone misses out（ZDNET）／2026-11-30 Popular Apple Watch SE tumbles to its lowest price in Amazon Cyber Monday deal（PC Guide）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-01 HDR-loving British Apple TV 4K owners are getting a big free upgrade this month（What Hi-Fi?）／2026-12-01 HomePod Mini 2 Gets Apple’s Upgraded Siri AI With iOS 27.3 Beta 3（The Mac Observer）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -25.2%（−15%以下が条件）、●A 前の1年の上げ +102.0%（+80%以上）、・B 雇用の伸び 137千人/月（2026-10まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝2つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -5.2%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 31%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | +11.3% | +56.9% | +27.1% | -20.3% | -21.8% |
| 2 | Lodging | +2.4% | +6.6% | +21.7% | +12.9% | +32.1% |
| 3 | Textile Manufacturing | +3.2% | -0.1% | +19.5% | +2.4% | +36.1% |
| 4 | Discount Stores | -0.7% | +5.2% | +18.0% | +15.3% | +19.5% |
| 5 | REIT - Hotel & Motel | +2.0% | +2.2% | +16.3% | +18.1% | +50.3% |
| 6 | Broadcasting | +11.0% | +24.4% | +14.7% | +15.0% | -1.2% |
| 7 | Furnishings, Fixtures & Appliances | +3.9% | +6.5% | +14.5% | +32.1% | +19.9% |
| 8 | Luxury Goods | +4.4% | +9.1% | +13.6% | -0.2% | +13.4% |
| 9 | Apparel Manufacturing | +3.1% | +4.4% | +13.6% | +2.3% | +7.7% |
| 10 | Auto Manufacturers | +8.1% | +5.3% | +13.5% | +0.1% | -2.4% |
| 11 | Home Improvement Retail | +3.2% | +9.2% | +12.8% | +14.0% | -1.3% |
| 12 | Insurance - Diversified | +0.1% | +4.5% | +12.2% | +19.5% | +11.2% |
| 13 | Rental & Leasing Services | +6.9% | +0.2% | +11.6% | +9.2% | +23.8% |
| 14 | Household & Personal Products | +1.6% | +4.3% | +11.3% | +20.1% | +12.4% |
| 15 | Diagnostics & Research | +0.7% | -2.9% | +10.9% | +36.1% | +13.7% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 129位、Semiconductor Equipment & Materials 133位、Computer Hardware 134位、Communication Equipment 115位、Electronic Components 111位、Software - Infrastructure 95位、Software - Application 108位、Internet Content & Information 98位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| COHR | 光・通信・ネットワーク | +9.6% | 1.1倍 | 265.86 | 上 | 44 | 上げ |
| PWR | データセンターの電力・冷却・部品・受託製造・建設 | +9.4% | 1.1倍 | 652.43 | 上 | 68 | レンジ |
| GLW | 光・通信・ネットワーク | +8.8% | 1.2倍 | 118.17 | 下 | 14 | 下落相場 |
| NBIS | AIプラットフォーム・クラウド | +8.7% | 1.1倍 | 103.64 | 下 | 3 | 下落相場 |
| AMD | 半導体 | +8.4% | 0.9倍 | 463.70 | 下 | 98 | 下げ |
| MPWR | 半導体 | +8.4% | 0.9倍 | 1425.77 | 上 | 85 | 上げ |
| DDOG | AIソフト・セキュリティ・ITサービス | +8.2% | 1.9倍 | 184.87 | 下 | 45 | 下げ |
| VRT | データセンターの電力・冷却・部品・受託製造・建設 | +7.9% | 0.9倍 | 202.65 | 下 | 8 | 下落相場 |
| SMCI | AIサーバー・ストレージ・メモリ・端末 | +7.8% | 0.7倍 | 25.62 | 下 | 3 | 下げ |
| DELL | AIサーバー・ストレージ・メモリ・端末 | +7.5% | 1.2倍 | 353.01 | 下 | 98 | 下げ |
| FLEX | データセンターの電力・冷却・部品・受託製造・建設 | +7.5% | 0.7倍 | 80.89 | 下 | 20 | 下落相場 |
| ANET | 光・通信・ネットワーク | +7.5% | 1.1倍 | 195.71 | 上 | 90 | レンジ |
| PLTR | AIプラットフォーム・クラウド | +7.2% | 1.1倍 | 180.55 | 下 | 63 | 下げ |
| CIEN | 光・通信・ネットワーク | +7.1% | 1.2倍 | 296.11 | 下 | 14 | 下落相場 |
| CRWV | AIプラットフォーム・クラウド | +6.4% | 0.9倍 | 51.03 | 下 | 1 | 下落相場 |
| ETN | データセンターの電力・冷却・部品・受託製造・建設 | +6.3% | 1.1倍 | 351.36 | 下 | 20 | 下落相場 |
| NTAP | AIサーバー・ストレージ・メモリ・端末 | +6.2% | 1.6倍 | 179.74 | 下 | 95 | 下げ |
| ON | 半導体 | +6.0% | 0.7倍 | 72.42 | 下 | 44 | 下げ |
| MRVL | 半導体 | +6.0% | 1.9倍 | 153.67 | 下 | 71 | 下げ |
| MU | 半導体 | +6.0% | 1.2倍 | 731.58 | 下 | 98 | 下げ |
| CEG | データセンターの電力・冷却・部品・受託製造・建設 | +5.7% | 0.8倍 | 253.43 | 下 | 9 | 下げ |
| APH | データセンターの電力・冷却・部品・受託製造・建設 | +5.7% | 1.3倍 | 83.81 | 上 | 71 | レンジ |
| NRG | データセンターの電力・冷却・部品・受託製造・建設 | +5.7% | 0.9倍 | 101.53 | 上 | 5 | レンジ |
| INTC | 半導体 | +5.6% | 0.8倍 | 62.54 | 下 | 33 | 下落相場 |
| AVGO | 半導体 | +5.4% | 1.0倍 | 341.86 | 上 | 15 | レンジ |
| LITE | 光・通信・ネットワーク | +5.4% | 0.9倍 | 580.35 | 下 | 15 | 下落相場 |
| STX | AIサーバー・ストレージ・メモリ・端末 | +5.3% | 0.9倍 | 593.65 | 下 | 81 | 下落相場 |
| ADI | 半導体 | +5.2% | 1.2倍 | 369.19 | 下 | 61 | 下げ |
| JBL | データセンターの電力・冷却・部品・受託製造・建設 | +5.1% | 0.9倍 | 258.54 | 下 | 20 | 下落相場 |
| TER | 半導体製造装置・材料・設計ソフト・計測 | +5.1% | 0.8倍 | 248.67 | 下 | 10 | 下落相場 |
| JCI | データセンターの電力・冷却・部品・受託製造・建設 | +2.5% | 2.5倍 | 143.21 | 下 | 55 | 下げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

| 銘柄 | 種類 | 前日比 | 出来高（50日平均の倍） | RS | 終値 |
|---|---|---|---|---|---|
| DIS | 1年の高値更新 | +1.9% | 1.7倍 | 91 | 130.98 |

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 93.87 | -45.2% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 463.70 | -15.7% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 579.71（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-11-30の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

保有中のため候補から外した銘柄（合図は出ている）: SNDK

本日は該当なし（著者への送信は不要）。


## 6-3. 参考: 条件の成立が目前の銘柄（予約は注文しない・著者には送らない）

2026-10-25 ユーザー決定: 予約（逆指値・指値）の注文はやめ、参考の表示だけにする。毎朝のツールと同じ条件・値段で予約の約定をバックテストに入れると、どの形も年率が下がった（後知恵なし 35.7%→30.7〜34.2%、87銘柄 45.6%→34.2〜42.6%。`バックテスト結果/点検_2026-10-25/`）。引けで条件がそろえば、翌朝の節6に買いの候補（A）として出る。各ルールでRSの高い順に2件まで。

| 参考の銘柄 | グループ | 種類 | 終値 | 前日比 | RS | 当てはまった条件 | 条件がそろう目安の価格（注文はしない） |
|---|---|---|---|---|---|---|---|
| EMR | データセンターの電力・冷却・部品・受託製造・建設 | ミネルヴィニ（ピボットの手前） | 170.20 | +4.6% | 84 | ピボット（ベースの高値、2026-11-04）171.39まで0.7%、ベース18日・調整幅12% | 171.39（この値を上回って引け、ほかの条件もそろうと翌朝の買いの候補（A）。目安） |


# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-01の引け時点／事実と出典のみ。売買の判断はしない）
調査方法: headlines.md の見出しを先に確認。Web検索は ALAB・NTAP・MRVL・SNDK の4件のみ実施したが、12/1 引け後の材料は検索では確認できなかった（古い四半期の記事のみ）。見出しにない銘柄は「取得不可」。

## 引け後・時間外の材料
- ALAB: 時間外 -10.4%。原因の見出しは見つからなかった（headlines.md の見出しは 11/30 Scanx「決算前に7.8%下落」のみ。直近の決算は11/3発表。検索でも12/1の材料は確認できず）。
- MRVL: 時間外 -4.0%。決算発表を控えた日（12/1 Benzinga「Marvell ... Heading Into Tuesday」、Motley Fool 12/1「決算前に6%上昇」）。12/1 Bloomberg 見出し「Marvell Raises Revenue Outlook as AI Chip Stocks Extend Three-Day Rally」。決算内容の詳細は取得不可。
- LITE: 時間外 -3.3%。原因の見出しは見つからなかった。
- NTAP: 時間外 -3.2%。12/1 Investing.com「NetApp株、好調な第2四半期決算と業績見通し引き上げにもかかわらず小幅下落」「NetApp株が時間外取引で下落した理由とは」。
- SNDK（保有）: 時間外 -2.3%。原因の見出しは見つからなかった。
- AMD（保有）: 時間外 -0.9%。原因の見出しは見つからなかった。
- 参考（監視外・見出しのみ）: Rubrik 時間外 -15%（好決算・ガイダンス上方でも。Yahoo Finance 12/1）、Vicor +10%（ハイパースケーラーと特許ライセンス契約。24/7 Wall St. 12/1）、Cerebras +18%（株探 12/1）、Credo 時間外急落（好決算後。Investing.com 12/1）。

## テーマ全体のニュース（上げの背景。12/1 は半導体・AI株が続伸）
- 市場: Nasdaq・S&P500が2週間ぶり高値、AI関連の持ち直し（Reuters 12/1）。11月は2008年以来の悪い11月、半導体指数は2か月連続で10%超下落（24/7 Wall St. 12/1）。
- きっかけ候補: NVIDIAのフアンCEOの米議会出席（Yahoo Finance・Benzinga 12/1）、NVIDIAへの米政府出資検討の報道（International Business Times 12/1）。半導体は5%上昇・時価総額5,000億ドル増（BigGo 12/1）。
- 信用: WSJ 12/1「債券市場がAIへの新たな警告」、Yahoo Finance 12/1「Googleの信用リスク上昇と利益予想の低下」。一方 Traders Union 12/1「AIの信用スプレッドは安定（SMHは安値から15%上昇）」。
- 関税: 11/29 Simply Wall St.「新関税がArista・HPE・Super Microに影響しうる」。
- 「〇〇ショック」の呼び名: 見つからなかった（検索語: `ショック 株`）。
- 12/1 に大きく動いた別業界: Bloom Energy +17%（Benzinga 12/1）。

## 値動きの大きかった銘柄（見出しにあるもの）
## COHR（+9.6%）
- 光学株が水曜の売りから反発、COHR +12%（24/7 Wall St. 11/27）、+14%（Coinpedia 11/30）。
- 原因となる個別ニュースは見つからなかった（業界の反発）。
- 悪材料: 確認できず
## CIEN（+7.1%）
- 光学株の反発に連動（StockStory 11/30）。11/25 は急落銘柄に（TradingView）。
- 悪材料: 確認できず
## ANET（+7.5%）
- 11/27 Zacks Rank 上方修正（Yahoo Finance）。11/29 新関税の影響の記事（Simply Wall St.）。11/30 インサイダー売却 約218万ドル（MT Newswires）。
- 悪材料: あり（インサイダー売却の届出のみ）
## PLTR（+7.2%）
- 伊製薬会社と5年のAI契約、株価6%上昇（GuruFocus 12/1）。Bernstein・Stifelが強気で調査開始（CNBC・GuruFocus 12/1）。
- 悪材料: 確認できず
## AMD（保有、+8.4%）
- Waymoとの提携の記事（Investing.com 12/1）。「Why AMD Stock Is Up Today」（Yahoo Finance 12/1、内容は未確認）。11月は下落（24/7 Wall St. 12/1）。
- 悪材料: 確認できず
## SNDK（保有、-0.6%、1週 -15.1%）
- 11/27 に+10%超で反発（Benzinga・24/7 Wall St. 11/27、メモリ株の売られすぎの反発）。TrendForceのDRAM警告（24/7 Wall St. 11/27）。
- 12/1 に SK Hynix について「2028年までのメモリ価格上昇」を見る分析（24/7 Wall St. 12/1）。
- 悪材料: あり（TrendForce DRAM警告の報道 11/27）
## STX
- 12/1 Seeking Alpha「Seagate: 格下げ（Rating Downgrade）、上昇サイクルに期限」。
- 悪材料: あり（格下げ 12/1 Seeking Alpha）
## ALAB
- 11/25「1社が売上の53%」（Yahoo Finance）。11/27 +9%（Seeking Alpha）。
- 悪材料: あり（顧客集中の報道 11/25）
## APP・TSLA（監視外ではなく見出しにあったもの）
- APP: 11/25 AI株の弱さと取引観測で下落（Quiver）。12/1 の1か月で+60%（24/7 Wall St.）。
- TSLA: SpaceXとの合併報道で上昇（Barron's・LA Times 11/30）。

## 取得不可（見出しになく、検索も行わなかった・確認できなかった銘柄）
ADI ALAB（12/1の材料）AVGO APH CEG CRWV DDOG DELL DIS ETN FLEX GLW INTC JBL JCI LITE MPWR MU NBIS NRG NTAP（決算数値）ON PWR SMCI TER VRT。DISは1年高値更新（scan.md）だが原因の見出しなし。ミネルヴィニの決算評価（Beat/Miss・予想修正）は取得不可（候補なし）。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: なし
- 1週で+5%以上のグループ: 光・通信・ネットワーク（+8.2%）、AIプラットフォーム・クラウド（+6.0%）

## 0. 時間外（引け後）の値動き（2026-12-01 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| ALAB | 監視 | 226.18 | 202.73（17:18 ET） | **-10.4%** |
| MRVL | 監視 | 153.83 | 147.63（17:18 ET） | -4.0% |
| LITE | 監視 | 580.37 | 561.35（17:17 ET） | -3.3% |
| NTAP | 監視 | 179.79 | 174.00（17:14 ET） | -3.2% |
| SNDK | 保有 | 93.84 | 91.72（17:18 ET） | -2.3% |
| AMD | 保有 | 463.79 | 459.63（17:17 ET） | -0.9% |

## 1. 市場全体（2026-12-01）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/1 Reuters | Nasdaq and S&P 500 hit two-week highs as bruised AI trade steadies
- 12/1 Yahoo Finance | Nasdaq and S&P 500 notch gains as bruised AI trade steadies
- 12/1 24/7 Wall St. | Stock Market Today: S&P 500 Looks to Put Worst November Since 2008 Behind It as Nvidia Surges
- 12/1 Coinpaper | Will the US Stock Market Eventually Trade 24/7 Like Bitcoin?
- 12/1 Benzinga | Nvidia Rallies, Bloom Energy Soars 17%: Stock Market Today - Palantir Technologies (NASDAQ:PLTR)

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/1 Benzinga | Stock Market Today: Dow, S&P 500 and Nasdaq 100 Futures Rise as Investors Focus on Jensen Huang Hearings
- 12/1 The Motley Fool | Stock Market Today, Dec. 1: Stocks Roar Back After a Brutal November. Is Wall Street Setting Up for a December Rally?
- 12/1 The Motley Fool | Stock Market Today, Dec. 1: Marvell Technology Surges 6% Ahead of Earnings on AI Infrastructure Demand

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/1 Reuters | 米国株式市場＝続伸、ＡＩ関連株の持ち直し続く 半導体が高い
- 12/1 外為どっとコム | 【見通し】NY株見通しーISM製造業PMIやフアンCEOの議会対応に注目
- 12/1 福井新聞社 | ＮＹ株６日続伸１１１ドル高

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/1 Yahoo Finance | Chip stocks rise amid Jensen Huang's appearance before Congress
- 12/1 Bloomberg.com | Watch Marvell Raises Revenue Outlook as AI Chip Stocks Extend Three-Day Rally | Closing Bell
- 12/1 The Globe and Mail | Semiconductor Crash: 3 AI Chip Stocks I'd Buy Instead of Nvidia
- 12/1 BigGo Finance | Chip Stocks Open December With a 5% Surge, Adding $500 Billion as Nvidia and Broadcom Lead
- 12/1 24/7 Wall St. | Chip Stocks Just Fell More Than 10% for a Second Straight Month, a First Since 2008

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/1 Traders Union | SMH gains 15% off lows with stable AI credit spreads, Craig Shapiro notes
- 12/1 Bloomberg | Rakuten Credit Concerns Spill Over to Card Arm as Spreads Soar
- 12/1 WSJ | The Bond Market Is Flashing a New Warning on AI
- 12/1 Yahoo Finance | Google has an AI problem Wall Street can't ignore: Rising credit risk and falling profit estimates
- 12/1 Invezz | SoftBank stock rallies 5% despite credit warnings: which market has it right?

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/1 日経CNBC online | 日経平均株価、終値285円10銭高の6万0355円85銭 - TOKYO CLOSING BELL 大引け解説
- 12/1 Yahoo!ファイナンス | 残念ですが「マンション価格」はそんなに下がりません。「まだ下がる」と買い控える人が知らない“リーマンショック後”との決定的な違い【沖有人が予測】(ダイヤモンド・オンライン)
- 12/1 ダイヤモンド・オンライン | マンション価格はどこまで下がる？「まだ下がる」と買い控える人が知らない“リーマンショック後”との決定的な違い【沖有人が予測！】 | ビッグデータで解明！「物件選び」の新常識
- 12/1 山陽新聞 | 投資家の桐谷さん、保有株を紹介「1000株保有で4000円のクオカード」
- 12/1 BigGo ファイナンス | ユーロ圏銀行、燃料高の打撃はこれから本格化 ECB監督委員長が警告

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/1 Yahoo Finance | Rubrik Stock Plunges 15% After Hours Despite 32% Revenue Growth and Higher Guidance
- 12/1 TradingView | Stocks to watch after hours: OKTA, MDB, and CRDO
- 12/1 24/7 Wall St. | Vicor Stock Jumped 10% After Hours. It Says Unlicensed Hyperscalers Came Knocking
- 12/1 Pluang | Vicor shares rose over 10% after hours after it announced a non-exclusive patent license with an unnamed hyperscaler.
- 12/1 Pluang | Rubrik shares fell 15% after hours despite 32% revenue growth and higher full-year guidance.
- 12/1 Benzinga | Copart, Marvell Technology And 3 Stocks To Watch Heading Into Tuesday

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/1 Yahoo!ファイナンス | ルーブリック、好決算も時間外で１５％安＝米国株個別(株探ニュース)
- 12/1 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | NetApp株が時間外取引で下落した理由とは
- 12/1 株探 | セレブラス、時間外で１８％高＝米国株個別
- 12/1 BigGo ファイナンス | ウォール街先物は小幅高、NVIDIAのフアンCEOが米議会で追及へ、Marvell決算も控える
- 12/1 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | クレド・テクノロジー株が時間外取引で急落した理由
- 12/1 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | クレド・テクノロジー株、第2四半期好決算も株価下落
- 12/1 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | NetApp株、好調な第2四半期決算と業績見通し引き上げにもかかわらず小幅下落
- 12/1 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | BoxのBOX株、好決算と堅調なガイダンスを受けて上昇

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/1 SatNews Publishers | SpaceX and Tesla Advance All-Stock Merger Talks Amid AI and Chip Push
- 12/1 Morningstar | ELECTRA AI and Iron Horse Acquisition II Corp. Announce Product Releases as Battery Operations Move Toward Deeper Integration
- 12/1 Restaurant Business | Andy Wiederhorn is getting into the AI business
- 12/1 Naval Technology | Saab bolsters maritime autonomy with Mythos AI acquisition
- 12/1 FF News | Musk’s $3.4 Trillion Space-Age Gamble: The Risks Behind a Tesla–SpaceX Merger
- 12/1 RealClearEducation | The AI Takeover Has Reached the Classroom
- 12/1 Canadian Auto Dealer | Keyloop moves to acquire AI call technology provider
- 12/1 GovCon Wire | IT, AI Central to FDA’s More Than $2 Billion in FY27 Technology Acquisitions

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-11-25〜2026-12-01 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 -0.6%、1週 -15.1%、時間外 -2.3%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/25 Benzinga | Why Is Sandisk Stock Trading Lower on Wednesday?
- 11/27 Benzinga | SanDisk Stock Jumps Double Digits as Memory Names Roar Back
- 11/27 24/7 Wall St. | SanDisk Jumps 10% as Investors Return to Beaten-Down Memory Stocks; Micron and SK Hynix Rise 6% Despite TrendForce DRAM Warning
- 11/27 StreetInsider | SanDisk stock jumps on Black Friday amid oversold bounce

#### Yahooファイナンス
検索語: `SNDK`
- 12/1 24/7 Wall St. | SK Hynix Had a Negative November, but One Analyst Sees a Big Memory Price Rally Into 2028
- 12/1 Associated Press | BC-Most Active Stocks
- 12/1 Motley Fool | Sandisk vs. Micron: Which Artificial Intelligence (AI) Memory Stock Would I Buy for 2027?

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 +8.4%、1週 +2.3%、時間外 -0.9%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/25 Benzinga | AMD, Micron, Nvidia Lead AI Stocks Lower as Market Tumbles Into Thanksgiving
- 12/1 Yahoo Finance | Why AMD Stock Is Up Today
- 12/1 24/7 Wall St. | AMD Had a Negative November but It's Up 8% Today: Can the Buyers Get AMD Stock to $600 This Year?

#### Yahooファイナンス
検索語: `AMD`
- 12/1 International Business Times | Stocks Climb Buoyed By AI Trade as Nvidia Gains on Report of Trump Admin Considering a Stake in the Company
- 12/1 Investing.com | AMD’s Waymo deal: strategic credibility win but limited near-term earnings impact
- 12/1 MT Newswires | Update: US Equity Indexes Advance as Communication Services, Technology Boost AI Trade

### ALAB（Astera Labs, Inc.、半導体、前日比 +3.2%、1週 +1.9%、時間外 -10.4%）

#### Googleニュース
検索語: `Astera Labs stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/25 Yahoo Finance | What Just Went Wrong With Astera Labs (ALAB)?
- 11/25 Yahoo Finance | One Customer Accounted for 53% of Astera Labs’ Sales. Can Its New Switch Reach More Buyers?
- 11/27 Seeking Alpha | Astera Labs climbs 9% amid broad rally in technology shares (ALAB:NASDAQ)
- 11/30 scanx.trade | Astera Labs stock falls 7.8% ahead of earnings report

#### Yahooファイナンス
検索語: `ALAB`
- 11/26 Insider Monkey | Is Astera Labs, Inc. (ALAB) One of the Best Oversold AI Semiconductor Stocks to Buy?
- 11/27 TheStreet | Astera Labs is suddenly back in the AI spotlight after rough patch
- 11/27 Zacks | MRVL to Post Q3 Earnings: Time to Buy, Sell or Hold the Stock?

## 4. 引けまでに大きく上げた銘柄（2026-11-25〜2026-12-01 の見出し）

### COHR（Coherent Corp.、光・通信・ネットワーク、前日比 +9.6%、1週 +23.2%、時間外 -0.7%）

#### Googleニュース
検索語: `Coherent stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/27 24/7 Wall St. | Coherent Jumps 12% as Optical Stocks Rebound From Wednesday's AI Selloff; Applied Optoelectronics and Lumentum Rise 7%
- 11/30 Coinpedia | Coherent Stock Soars 14% As AI Optical Chip Stocks Rally
- 11/30 Yahoo Finance | Coherent Cascaded 40% Lower Over 6 Months: This Massive Bank Predicts 96% Gains From Here
- 11/30 Trefis | What Is Driving Coherent Stock?

#### Yahooファイナンス
検索語: `COHR`
- 11/30 Barrons.com | Anthropic, Sandisk, Tesla, Bloom Energy, Palo Alto, and More Stocks That Explain Today’s Market
- 11/30 GuruFocus.com | Lumentum Stocks Jump 5.40% as Optical Networking Joins AI Rebound

### CIEN（Ciena Corporation、光・通信・ネットワーク、前日比 +7.1%、1週 +11.9%、時間外 -1.2%）

#### Googleニュース
検索語: `Ciena stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/25 TradingView | Ciena, Nokia, Infleqtion, BigBear.ai, and Fabrinet shares plummet, what you need to know
- 11/25 MarketBeat | Ciena (CIEN) Short Interest & Short Float | Updated Nov 2026
- 11/30 StockStory | NextNav, Keel Infrastructure, Coherent, Everpure, and Ciena stocks trade up, what you need to know
- 12/1 Trefis | Is Ciena Stock’s Slide A Bargain Or A Warning?

#### Yahooファイナンス
検索語: `CIEN`
- 11/25 Trefis | What Are Ciena Investors Betting On?
- 11/26 Insider Monkey | Morgan Stanley’s 8 Best Networking & Optical Communications Stocks to Buy for 2027
- 11/26 Zacks | Can Optical Circuit Switching Become Fabrinet's Next Growth Driver?

### ANET（Arista Networks, Inc.、光・通信・ネットワーク、前日比 +7.5%、1週 +9.8%、時間外 -0.6%）

#### Googleニュース
検索語: `Arista Networks stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/27 Yahoo Finance | Arista Networks (ANET) Upgraded to Strong Buy: Here's What You Should Know
- 11/30 Traders Union | Arista Networks stock gains while buyers seize control despite weak momentum
- 12/1 Yahoo Finance | Arista Networks, Inc. (ANET) is Attracting Investor Attention: Here is What You Should Know
- 12/1 The Globe and Mail | Arista Networks (ANET): New Buy Recommendation for This Technology Giant

#### Yahooファイナンス
検索語: `ANET`
- 11/29 Simply Wall St. | How New Tariffs Could Hit Arista, HPE, And Super Micro Stock
- 11/29 TIKR | Steve Eisman: A Slowdown Could Return Hyperscalers “to Positive Cash Flow by the End of 2027.” Good News for Meta
- 11/30 MT Newswires | Arista Networks Insider Sold Shares Worth $2,182,627, According to a Recent SEC Filing

### APP（AppLovin Corporation、AIプラットフォーム・クラウド、前日比 +4.6%、1週 +14.4%、時間外 -0.2%）

#### Googleニュース
検索語: `AppLovin stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/25 Quiver Quantitative | AppLovin Falls as AI-Sector Weakness and Deal Speculation Pressure Shares
- 12/1 24/7 Wall St. | AppLovin Fell 40% in 2026 But is Up 60% Over a Month: This Well-Known Wall Street Pro Sees Another 45% Gains Ahead
- 12/1 ETF Database | GTA VI Sparks Gaming Stock Rally as Nvidia Slides
- 12/1 Investing.com India | Why is Applovin stock slipping today? By Investing.com

#### Yahooファイナンス
検索語: `APP`
- 11/30 Barrons.com | The Nasdaq Had a Terrible November. How This Tech Stock Bucked the Trend.
- 11/30 Business Wire | AppLovin to Participate at the UBS Global Technology and AI Conference

### PLTR（Palantir Technologies Inc.、AIプラットフォーム・クラウド、前日比 +7.2%、1週 +13.3%、時間外 +0.2%）

#### Googleニュース
検索語: `Palantir stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/25 Benzinga | Why Is Palantir Stock Falling on Wednesday?
- 11/27 Yahoo Finance | Why Palantir Popped on Friday
- 11/30 Barron's | Why Palantir Stock Just Caught 2 More Bullish Calls
- 12/1 CNBC | Bernstein says Palantir is primed to jump 60%. Here's why

#### Yahooファイナンス
検索語: `PLTR`
- 12/1 24/7 Wall St. | If Palantir Maintains Its Growth, Here’s What Its Stock Could Be Worth in 2030
- 12/1 GuruFocus.com | Bernstein and Stifel Start Palantir With Bullish Calls
- 12/1 GuruFocus.com | Palantir Stock Jumps 6% on Five-Year AI Deal With Italian Drugmaker

### TSLA（Tesla, Inc.、AIプラットフォーム・クラウド、前日比 +2.6%、1週 +10.1%、時間外 -0.5%）

#### Googleニュース
検索語: `Tesla stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/25 Traders Union | Tesla stock falls amid weak momentum and uncertainty over major corporate developments
- 11/30 Yahoo Finance | Was Tesla Stock's Friday Rise Mostly Tesla's Own?
- 11/30 Barron's | Tesla and SpaceX Stocks Rise on Merger Chatter. Be Careful What You Wish For.
- 11/30 Los Angeles Times | Tesla jumps on report of closer SpaceX tie-up, but deal risks remain

#### Yahooファイナンス
検索語: `TSLA`
- 12/1 Barrons.com | Stock ‘Perps’ Are Simple to Use. They Pose New Risks to Traders.
- 12/1 Barrons.com | Will Tesla Stock Hit $500 in December? Here Are the Odds.
- 12/1 GuruFocus.com | BofA Drops Blunt Verdict on Eli Lilly, Tesla, JPMorgan
