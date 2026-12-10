# テーマ監視 2026-12-10

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -33.5%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -33.5%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 3つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -50.2% | +0.0% | **売り** | 終値 85.43 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -25.9% | +0.6% | **売り** | 終値 407.45 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

- 並びは上の「買う順番」の表と同じ（RSの高い順。勝率の高い順ではない）。注文の値段・株数・逆指値は上の表を見る。勝率・1回平均は、そのルールの過去の成績（後知恵なしの監視銘柄・2015年〜の全部の合図）。
- 空き枠: 4（同時保有4銘柄まで。保有2、うちルールの売り2）。著者が【様子見】の候補を見送るかはユーザーが決める。

| 順 | 銘柄 | ルール | 過去の勝率 | 過去の1回平均 | RS | 時間外 | ルールの判定 | 著者の判定 |
|---|---|---|---|---|---|---|---|---|
| 1 | ALAB（アステラ・ラボ） | 逆張り: 急落の底（担当: コナーズ）（指値の3日目） | 65% | +2.1% | 15 | +0.7% | 買い（指値 177.58、3取引日まで） | 【様子見】（コナーズ） |

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 【ステージ3】（30週線横ばいだがRS弱化と4群下降から第3相当。チャート未提示で厳密には判定不能。第2・4章）[1, 2]
2. **グループごとの局面**:
- 半導体｜ステージ1/3｜線横ばい・下20.5%[1, 3]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜線下かつ下降[4]
- AIサーバー・ストレージ・メモリ・端末｜ステージ1/3｜線横ばい・下18.3%[1, 3]
- 光・通信・ネットワーク｜ステージ4｜線下かつ下降[4]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜線下かつ下降[4]
- AIプラットフォーム・クラウド｜ステージ4｜線下かつ下降[4]
- AIソフト・セキュリティ・ITサービス｜ステージ1/3｜線横ばい・付近[1, 3]
3. **転換の兆し**: テーマ・S&P500の30週線横ばい（第3兆し、第2・8章）[1, 5]、NASDAQ100・4群の線下降（第4、第2・3・8章）[4, 6, 7]、RS弱化（第1・4章）[2, 8]が該当。50日線・割合・20週線・S2・ニュース等はマニュアルに規定なし。
4. **テーマの外**: 判定不能（ヒートマップ省略のため）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_コナーズ_prompt_1

## ALAB
1. **投資判断**: 【様子見】（200日線下）
2. **止める理由の確認**:
- 本が禁じる形・状況｜あり｜第4章（200日線下）
- 避けるべき時期（決算など）｜なし｜マニュアルに規定なし（11章月初外）
- 悪材料｜判定不能｜ニュース省略（規定なし）
3. **現状パターンと価格**:
- 現状パターン: A（条件成立）
- 本日の発注: 翌日の寄り付きで成行
4. **注意点**: 損切り15%は第6章と相違。

## 1_ボリンジャー_prompt_1

## AMD（AMD）
1. **投資判断**: 【保有継続】（早期手じまい理由なし）
2. **止める理由の確認**:
   - 本が禁じる形・状況｜なし｜M型トップ等に非該当（第13・17章）[1, 2]
   - 避けるべき時期（決算など）｜なし｜マニュアルに規定なし[3]
   - 悪材料｜判定不能｜ニュース省略・規定なし（23_用語集）[4]
3. **現状パターンと価格**:
   - 現状パターン: 保有中（+2σ未到達）[2]
   - 売りの予約注文: 指値売り 558.83（現在値比 +37.2%）[2]
4. **注意点**: スクリプト上の損切り・手じまい条件は既に成立済み。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | -11.6% | -8.8% | -19.0% | 5位 | 6% | 横ばい（-20.5%、+0.4%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | -11.7% | -13.8% | -24.5% | 6位 | 0% | 下落（-23.3%、-1.8%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | -10.0% | -1.8% | -33.6% | 7位 | 0% | 横ばい（-18.3%、+2.4%） |
| 光・通信・ネットワーク | 9 | -6.5% | +3.3% | -5.9% | 3位 | 44% | 下落（-10.0%、-0.9%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | -9.5% | -7.5% | -11.2% | 4位 | 5% | 下落（-13.7%、-1.6%） |
| AIプラットフォーム・クラウド | 11 | -5.5% | -7.7% | -4.8% | 2位 | 18% | 下落（-9.3%、-0.8%） |
| AIソフト・セキュリティ・ITサービス | 14 | -4.2% | -5.2% | +8.7% | 1位 | 29% | 横ばい（-0.2%、+3.1%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **下落**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 703.50、100日線 755.64、20日前の線 758.69。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 8794.95、直近60取引日の最高値 13217.82 から -33.5%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-11-27〜2026-12-10）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 61件 | 23件 | 5.2 | 39件（2.4） | **悪いニュースが続いている** |
| AIプラットフォーム・クラウド（11） | 16件 | 5件 | 1.9 | 3件（0.3） |  |
| AIサーバー・ストレージ・メモリ・端末（9） | 7件 | 9件 | 1.8 | 24件（2.7） | **良いニュースが多い** |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 23件 | 7件 | 1.6 | 4件（0.2） |  |
| AIソフト・セキュリティ・ITサービス（14） | 8件 | 4件 | 0.9 | 15件（1.1） |  |
| 光・通信・ネットワーク（9） | 6件 | 1件 | 0.8 | 6件（0.7） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 4件 | 1件 | 0.6 | 11件（1.2） |  |

印のグループ（半導体）の最近の見出し: 2026-12-10 Broadcom Inc. Stock 12‑Month Price Target Cut to $511.3, Implies 62% Upside（TradingView）／2026-12-10 Broadcom Inc. Stock 12‑Month Price Target Cut to $505.67, Implies 60% Upside（TradingView）／2026-12-10 Broadcom Inc. Stock 12‑Month Price Target Cut to $504.86, Implies 60% Upside（TradingView）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-09 Apple iPhone Shipments Fall 1%, but Revenue Surges 17%（The Mac Observer）／2026-12-09 Super Micro Computer: This Is Getting Utterly Ridiculous (Rating Upgrade) (SMCI)（Seeking Alpha）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -33.5%（−15%以下が条件）、●A 前の1年の上げ +85.6%（+80%以上）、●B 雇用の伸び 47千人/月（2026-11まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝3つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -9.6%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 14%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | +6.6% | +8.6% | +28.2% | -1.8% | -31.5% |
| 2 | Lodging | -0.6% | -1.5% | +22.1% | +7.4% | +37.1% |
| 3 | Consulting Services | +4.0% | +3.9% | +19.0% | +21.5% | -1.0% |
| 4 | Discount Stores | -1.8% | +0.4% | +17.1% | +7.6% | +14.9% |
| 5 | Medical Distribution | +1.7% | -0.3% | +16.6% | +29.1% | +25.6% |
| 6 | Furnishings, Fixtures & Appliances | -5.2% | +0.4% | +16.4% | +21.9% | +18.0% |
| 7 | Beverages - Wineries & Distilleries | -2.1% | -1.2% | +15.8% | +3.0% | -4.5% |
| 8 | REIT - Hotel & Motel | -1.2% | -1.4% | +15.5% | +11.9% | +53.0% |
| 9 | Household & Personal Products | -1.7% | +0.2% | +14.3% | +14.6% | +17.0% |
| 10 | Home Improvement Retail | -3.1% | -1.7% | +12.7% | +4.9% | -2.0% |
| 11 | Insurance Brokers | -2.8% | -0.4% | +12.6% | +18.6% | +6.3% |
| 12 | Drug Manufacturers - General | -1.4% | -3.4% | +11.0% | +14.3% | +27.9% |
| 13 | Broadcasting | -0.0% | +2.7% | +10.7% | +15.5% | -6.5% |
| 14 | Security & Protection Services | -1.8% | +1.0% | +10.6% | +23.0% | +18.9% |
| 15 | Information Technology Services | -1.5% | +1.4% | +10.3% | +7.5% | -16.9% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 139位、Semiconductor Equipment & Materials 141位、Computer Hardware 142位、Communication Equipment 102位、Electronic Components 133位、Software - Infrastructure 97位、Software - Application 79位、Internet Content & Information 115位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| CIEN | 光・通信・ネットワーク | -11.6% | 2.1倍 | 233.57 | 下 | 5 | 下落相場 |
| NBIS | AIプラットフォーム・クラウド | -9.9% | 0.9倍 | 90.23 | 下 | 2 | 下落相場 |
| AMAT | 半導体製造装置・材料・設計ソフト・計測 | -8.9% | 1.2倍 | 296.90 | 下 | 7 | 下落相場 |
| SNDK | AIサーバー・ストレージ・メモリ・端末 | -8.6% | 1.0倍 | 85.43 | 下 | 62 | 下落相場 |
| VRT | データセンターの電力・冷却・部品・受託製造・建設 | -7.9% | 0.9倍 | 170.46 | 下 | 4 | 下げ |
| TER | 半導体製造装置・材料・設計ソフト・計測 | -7.5% | 0.9倍 | 211.44 | 下 | 3 | 下落相場 |
| INTC | 半導体 | -7.4% | 0.7倍 | 53.28 | 下 | 9 | 下落相場 |
| LRCX | 半導体製造装置・材料・設計ソフト・計測 | -7.2% | 1.2倍 | 177.87 | 下 | 5 | 下落相場 |
| HPE | AIサーバー・ストレージ・メモリ・端末 | -7.2% | 0.7倍 | 43.76 | 下 | 88 | 下げ |
| FLEX | データセンターの電力・冷却・部品・受託製造・建設 | -7.0% | 0.5倍 | 66.63 | 下 | 4 | 下げ |
| AMD | 半導体 | -6.9% | 0.8倍 | 407.45 | 下 | 90 | 下げ |
| Q | 半導体製造装置・材料・設計ソフト・計測 | -6.9% | 0.9倍 | 103.38 | 下 | 21 | 下げ |
| GLW | 光・通信・ネットワーク | -6.9% | 0.9倍 | 101.04 | 下 | 5 | 下落相場 |
| DELL | AIサーバー・ストレージ・メモリ・端末 | -6.8% | 0.8倍 | 329.99 | 下 | 95 | 下げ |
| GEV | データセンターの電力・冷却・部品・受託製造・建設 | -6.7% | 1.1倍 | 691.76 | 下 | 11 | 下落相場 |
| ALAB | 半導体 | -6.6% | 0.8倍 | 179.50 | 下 | 15 | 下落相場 |
| CDW | AIソフト・セキュリティ・ITサービス | -6.6% | 0.9倍 | 171.60 | 上 | 90 | 上げ |
| PWR | データセンターの電力・冷却・部品・受託製造・建設 | -6.5% | 0.8倍 | 598.57 | 下 | 44 | 下げ |
| CRWV | AIプラットフォーム・クラウド | -6.4% | 0.7倍 | 43.93 | 下 | 0 | 下げ |
| SMCI | AIサーバー・ストレージ・メモリ・端末 | -6.3% | 0.9倍 | 22.37 | 下 | 3 | 下落相場 |
| STX | AIサーバー・ストレージ・メモリ・端末 | -6.2% | 0.8倍 | 504.57 | 下 | 37 | 下落相場 |
| MCHP | 半導体 | -6.1% | 0.9倍 | 57.20 | 下 | 9 | 下落相場 |
| WDC | AIサーバー・ストレージ・メモリ・端末 | -5.8% | 0.5倍 | 296.74 | 下 | 29 | 下落相場 |
| MRVL | 半導体 | -5.7% | 0.8倍 | 145.17 | 下 | 41 | 下げ |
| HPQ | AIサーバー・ストレージ・メモリ・端末 | -5.7% | 1.0倍 | 29.35 | 下 | 74 | 下げ |
| DDOG | AIソフト・セキュリティ・ITサービス | -5.6% | 1.2倍 | 174.41 | 下 | 32 | 下げ |
| ARM | 半導体 | -5.6% | 1.4倍 | 152.12 | 下 | 9 | 下落相場 |
| QCOM | 半導体 | -5.6% | 0.8倍 | 151.96 | 下 | 20 | 下げ |
| CARR | データセンターの電力・冷却・部品・受託製造・建設 | -5.5% | 0.9倍 | 51.20 | 下 | 19 | 下げ |
| NVDA | 半導体 | -5.5% | 1.1倍 | 125.57 | 下 | 2 | 下落相場 |
| HUBB | データセンターの電力・冷却・部品・受託製造・建設 | -5.4% | 0.8倍 | 418.48 | 下 | 24 | 下げ |
| EMR | データセンターの電力・冷却・部品・受託製造・建設 | -5.3% | 1.3倍 | 152.84 | 下 | 62 | 下げ |
| TEL | データセンターの電力・冷却・部品・受託製造・建設 | -5.3% | 0.9倍 | 198.97 | 下 | 27 | 下げ |
| APH | データセンターの電力・冷却・部品・受託製造・建設 | -5.3% | 0.9倍 | 73.26 | 下 | 34 | 下げ |
| TXN | 半導体 | -5.2% | 0.9倍 | 269.79 | 下 | 81 | 下げ |
| LITE | 光・通信・ネットワーク | -5.2% | 0.7倍 | 552.60 | 下 | 14 | 下げ |
| AKAM | 光・通信・ネットワーク | -5.1% | 0.8倍 | 107.94 | 上 | 46 | 上げ |
| DLR | データセンターの電力・冷却・部品・受託製造・建設 | -5.1% | 1.1倍 | 161.80 | 下 | 22 | 下落相場 |
| KLAC | 半導体製造装置・材料・設計ソフト・計測 | -5.1% | 1.0倍 | 136.25 | 下 | 11 | 下げ |
| SHOP | AIソフト・セキュリティ・ITサービス | -5.1% | 1.2倍 | 146.20 | 下 | 73 | 下げ |
| ADI | 半導体 | -5.1% | 0.9倍 | 327.89 | 下 | 31 | 下げ |
| MPWR | 半導体 | -5.0% | 0.8倍 | 1289.46 | 下 | 66 | レンジ |
| AVGO | 半導体 | +2.0% | 2.1倍 | 322.66 | 下 | 18 | 下げ |
| ADBE | AIソフト・セキュリティ・ITサービス | -2.0% | 3.7倍 | 204.01 | 下 | 7 | 下げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

該当なし

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 85.43 | -50.2% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 407.45 | -25.9% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 558.83（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-09の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

パターン: A＝最新の足で採用ルールの条件が成立（押し目・ミネルヴィニ・新高値V2は翌日の寄り付きで成行、急落の底は合図の日の終値の2%下に指値で3取引日待つ。2026-11-03 ユーザー採用）。条件の成立が目前の銘柄（B）は、予約の注文をやめたので節6-3に参考として出す（2026-10-25 ユーザー決定）。

| 銘柄 | グループ | パターン | 種類 | ルールの過去の成績 | 終値 | 前日比 | RS | 50日線の傾き | 局面 | 当てはまった条件 | 次回決算予定日 | 注文の目安 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ALAB | 半導体 | A | 逆張り: 急落の底（担当: コナーズ）（指値の3日目） | 2位（勝率65%・1回平均+2.1%） | 179.50 | -6.6% | 15 | -14.6% | 下落相場 | 2026-12-08の合図: 直前5日の最高値（終値）から-19.9%下落（−15%以上）、RSI(2)=9.2（≦10）、急落の前は50日線＞200日線。市場全体の局面: S&P500 横ばい／NASDAQ100 下落。その後まだ指値に届かず、終値は5日線以下 | 2027-02-09（61日後） | 指値買い 177.58（合図の日 2026-12-08 の終値 181.20 の2%下。今日が最後の日。届かなければ見送り、途中で終値が5日線を上回ったら取り消す）。損切り: 約定した値段の15%下。手じまい: 終値が5日線（今日 188.18）を上回った翌日の寄り付き（コナーズ）。**株数の目安: 13株**（2,384ドル÷177.58。注文の価格）、購入金額 約2,309ドル |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

- 2倍ETF: 2倍ETFがある銘柄（ユーザーがムームー証券で買えることを確認した38銘柄のうち、目減りが年15%未満のもの）は、株の代わりに2倍ETFを買う（2026-10-04 ユーザー決定。`バックテスト結果/2倍ETFを使う決まり.md`。年率 約27%→約33%、確定した損益だけの最大下落率 約30%→約31%、含み損込みは約33%→約45%）。買う金額は株と同じ（資金の25%）。合図・損切り（元の株の買値の15%下＝ETFでは約30%下）・手じまいはすべて元の株の値段で判定する。指値・逆指値はETFの値段に直して置く。どのETFかは `新分析ツール/2倍ETFの対応表.json`（売買代金が1日500万ドル以上で、直近1年の目減りが一番小さいもの）。**2倍ETFで買うのは、S&P500が20週線（100日線）で「上昇」の局面のときだけ。横ばい・下落の局面では元の株で買う**（案1、2026-10-13 ユーザー採用。買う日に決め、買った後は局面が変わってもそのまま持つ。`バックテスト結果/流れ（市場の局面）を使う形.md`）。

- ルールの過去の成績: 今の売りのルールで、後知恵なしの監視銘柄・2015年〜の全部の合図の1回ごとの成績（2026-10-02計算、`新分析ツール/バックテスト結果/ルールごとの成績.md`）。順位は1回平均（1回の売買で平均いくら増えるか）の順。表はパターン（A→B）ごとに、この順位の良い順に並べた（表示の順番だけ。買う順番・件数の上限は変えていない。候補の選び方を変えても成績は変わらなかったため。2026-10-02 ユーザーの指示）。著者には渡さない。

- 悪いニュースが続いているグループ（半導体）の候補（記録だけ。売買のルールは変えない。著者には渡さない）: ALAB

- 候補の数: 空き枠4（同時保有4銘柄まで。保有2、うち今日ルールの売りが成立2）＋予備2件まで表に出した（2026-10-25 ユーザー決定）。省いた候補はない。

- テーマの外の候補（グループが「テーマの外」）: 監視銘柄の候補で枠が埋まらないときに使う（監視銘柄の候補を先に買う）。S&P500の今の構成銘柄のうち監視銘柄でない銘柄から、RS≧90・30週線が上向きで終値がその上・業種の3カ月の強さが上位20%の21銘柄を調べ、空き枠2つ分まで出した。バックテストでは、テーマの外の強い銘柄で空き枠を埋めると、テーマが弱い時期の成績が支えられた（`バックテスト結果/半導体・AIに特化した場合.md`。2026-10-01 ユーザー決定）。

- RS≧80の押し目（ボリンジャーIII）は、バックテストで成績がより安定していた（PF3.27、最大下落20%）。

## 6-3. 参考: 条件の成立が目前の銘柄（予約は注文しない・著者には送らない）

2026-10-25 ユーザー決定: 予約（逆指値・指値）の注文はやめ、参考の表示だけにする。毎朝のツールと同じ条件・値段で予約の約定をバックテストに入れると、どの形も年率が下がった（後知恵なし 35.7%→30.7〜34.2%、87銘柄 45.6%→34.2〜42.6%。`バックテスト結果/点検_2026-10-25/`）。引けで条件がそろえば、翌朝の節6に買いの候補（A）として出る。各ルールでRSの高い順に2件まで。

| 参考の銘柄 | グループ | 種類 | 終値 | 前日比 | RS | 当てはまった条件 | 条件がそろう目安の価格（注文はしない） |
|---|---|---|---|---|---|---|---|
| JCI | データセンターの電力・冷却・部品・受託製造・建設 | ボリンジャー メソッドIII（%bが0.05未満に近い） | 133.64 | -4.0% | 38 | %b=0.173（0.05まであと少し）、21日II%=+0.062（>0） | 131.72（この値より下で引けると翌朝の買いの候補（A）。目安） |
| TSLA | AIプラットフォーム・クラウド | ボリンジャー メソッドIII（%bが0.05未満に近い） | 347.87 | -0.3% | 19 | %b=0.100（0.05まであと少し）、21日II%=+0.073（>0） | 343.05（この値より下で引けると翌朝の買いの候補（A）。目安） |


# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-10 の引け時点。出典は headlines.md の見出しと、Web検索の要約）

調査の範囲: headlines.md の見出しを先に読み、見出しで分かるものは検索しなかった。Web検索は7回（Nscale、FRB利上げ、Ciena、Accenture、ALAB、AMD、SNDK/YMTC）で、検索の要約だけを使った（記事本文は開いていない）。日付のある事実は見出しの媒体・日付を出典にした。ACNの決算の中身・ALAB固有の12/10の材料・YMTC4工場の記事本文は取得不可。

## テーマ全体の下げの原因
当たる日（監視銘柄の3銘柄以上が前日比−5%以下、S2あり、警告あり）。
- 見出しで確かめた内容。きっかけ（直近）: FRBの利上げ（12/9発表。BigGo 12/10「米FRB利上げ後、時間外で半導体株が軒並み下落」）と、その反応としての市場全体の急落（Kiplinger 12/10「Dow Drops 1,586 Points as Rate Hike, AI Questions Abound」、BNN Bloomberg 12/10「S&P500 -2%、ダウ -1,300ドルの急落」、Reuters 12/10「Wall St tumbles around 3% as AI fears jolt tech, more rate hikes seen」、Yahoo Finance 12/10「$1.5 trillion wiped off Wall Street、Nvidia 11月の安値まで」）。
- AI側の材料: Nscale（英AIデータセンター会社）のデータセンター一時停止・IPO延期の報道（Eurasia Business News 12/10「Nscale Pause Rattles AI Trade」、Barron's 12/10「Nscale's Data-Center Pause Spreads the AI Pain」。検索の要約: FT・Telegraphの報道として、$350億IPOの延期を検討、Microsoftの$32億の英データセンター契約の撤退。最終決定は未確認）。12/4〜: OpenAIの売上が社内目標を下回ったとの報道（Benzinga 12/4「AMD Stock Sinks as OpenAI Misses Q4 Targets」、TIKR 12/5。検索の要約: 11月の年換算売上$500億、目標比で約20%下回る。WSJ報道）。
- 信用: CNBC 12/10「Hyperscaler AI debt spreads expand」、MarketWatch 12/10「Did the Fed just go too far in hiking rates? Cracks in AI debt and riskier credit say so.」、Yahoo Finance 12/10「Oracle ... AI Financing Scare Spreads Before December 14 Earnings」。数値（スプレッドの幅）は見出しだけで取得不可。
- 同日に一緒に下げた別の業界: 光通信・電力設備・クラウドも下落（scan.md 1節）。共通の材料は上記の利上げとAI投資の信用不安。電力設備ではGEVの「過剰供給」格下げ（Yahoo Finance 12/4 Redburn）。
- 経済指標・大手の決算: 今夜の米CPIに注目（BigGo 12/10）。Broadcomの決算は引け後に上昇（株探 12/10「ブロードコム、決算受け時間外で上昇」。BigGo 12/10「ブロードコムは逆行高1%超」。AVGO 前日比+2.0%）。Ciena決算（下記）。Adobe決算で時間外−5%（Yahoo!ファイナンス 12/10 株探）。
- 呼び名: 「AI関連株ショック」（ザイFX/Yahoo!ファイナンス 12/10。「第一章は終わりか」という書き方）。Oracle決算は12/14。確定した「〇〇ショック」の名前は見つからなかった。市場全体: S&P500 約−2%、ハイイールドは数値取得不可。

## 引け後・時間外の材料
- ACN: 時間外 −6.0%（225.64）。決算の見出しは見つからなかった。検索でも12/10の決算内容は取得不可（検索の要約は過去の四半期のみ）。見出し上は12/9 Moomoo「Accenture Slides as Investors Weigh a Fresh Price-Target Update Ahead of Earnings」のみ。
- DELL: 時間外 −3.9%（329.89→316.89）。原因の見出しは見つからなかった（24/7 Wall St. 12/10「Dell Has a $132 Billion AI Backlog ... Buy the Dip?」は引け前の記事）。
- NXPI: 時間外 −3.6%。原因の見出しは見つからなかった。
- ALAB（候補）: 時間外 +0.7%。5%未満のため材料なし。
- AMD（保有）: 時間外 +0.6%。5%未満。
- SNDK（保有）: 時間外 +0.0%。5%未満。
- AVGO: 決算後の時間外 +1%超（BigGo 12/10、株探 12/10）。AVGO 12/10 の目標株価引き下げ（TradingView）が複数。
- CIEN: 引けまでに −11.6% の下げの原因（決算）は下の「CIEN」参照。

## ALAB（候補）
- 12/5 TIKR.com: OpenAIの売上未達の報道で、Coherent −7%、Astera Labs −7%（AI光通信が下落）。
- 12/5 Investing.com: 取締役 Stefan Dyckerhoff が $256万相当の株を売却（Form 4）。
- 12/9 AskTraders / TIKR: 12/9に +4〜5%上昇（Canaccord が Buy で調査開始）。12/10 の −6.6% は市場全体の下げと同日（個別の原因の見出しは見つからなかった）。
- 12/9 Trefis: Broadcomの決算がALABに影響しうる、という記事。
- 次回決算: 2027-02-09（scan.md）。公式発表の確認は取得不可。
- 悪材料: 確認できず（取締役の売却は通常の開示）

## AMD（保有）
- 12/4 Benzinga / Fool: OpenAIの売上が目標未達との報道で AMD −8〜9%（12/4終値 約451。TIKR・Trefis 12/7）。
- 12/7 Yahoo Finance: 「Why AMD Stock Was Falling Today」（12/7も下落）。
- 12/10 24/7 Wall St.: 「AMD Has Doubled This Year but Is Still 32% Below Its Record」。12/10 の −6.9% は半導体全体・市場全体の下げと同日（個別の原因の見出しは見つからなかった）。
- 検索の要約: OpenAIの売上未達が、既存のチップ契約の縮小・取り消しを示すとは限らない、との記述あり（beinsure 12/2026）。
- 悪材料: あり（OpenAI関連の売上未達報道 12/4。契約への影響は未確認）

## SNDK（保有）
- 12/7 Benzinga: 「SanDisk Stock Drops 12% Today」（戦略家は25%の戻りを見る、という内容）。
- 12/8 Barron's: 「Sandisk Stock Tops an Unwanted List and Is Primed for More Volatility」。
- 12/10 24/7 Wall St.: 中国YMTCが新工場4つを計画との報道で SNDK −5%（新しいメモリ供給が価格を冷やす懸念）。同日 GuruFocus: ストレージ株がメモリ・トレードを手放した。検索では「4工場」の記事は確認できなかった（YMTCの増設は2026年の別報道に3工場の記述）ため、4工場の数字は見出しのみ。
- 12/10 の下げ −8.6% は市場全体の下げと同日。
- 悪材料: あり（YMTCの供給増の報道 12/10。真偽・規模は未確認）

## CIEN（急落 −11.6%、監視・非保有）
- 12/10 BigGo: Cienaは過去最高の年度だったが株価13%急落。EPSは予想を下回った（Ciena、前四半期EPSが予想を下回る）一方、自社株買いを発表し、来年度見通しを上方修正。自社株買いの額は見出しで「50億ドル」「500億ドル」と食い違う（取得不可）。
- 12/10 Moby: Ciena Q4 2026 決算コールの要約。光通信株は同日に下落（LITE −5.2%、GLW −6.9%）。

## ほか、1日で大きく下げた銘柄（見出しで分かるもの）
- AMAT −8.9%: 24/7 Wall St. 12/10「広い範囲のハイテク売りで8%安、1か月で19%安」。Barron's 12/10「TSMC Takes Swipe at Equipment Suppliers」（TSMCが装置メーカーを批判。内容は見出しのみ）。
- LRCX −7.2%: Citi が目標株価を $335 に引き下げ（GuruFocus 12/10）。Needham も目標を $230 に引き下げ（Yahoo Finance 12/9）。
- TER −7.5%: Seeking Alpha 12/10「広い市場の弱さで8%安」。
- NVDA −5.5%: IBD 12/10「リスク開示後に再び下落」、Barron's 12/10「$125の下値に迫る。Huangが新しい輸出方針を発表」。
- INTC −7.4%: 24/7 Wall St. 12/10「チップ株の売りが続き、週で10%安」。
- NBIS −9.9%: Nscale関連の新興AIクラウド不安（Barron's 12/10、見出しに基づく）。
- VRT −7.9%: TIKR 12/9「AI支出への懸念で1週12%下落、設備投資の頭打ちは織り込み済みか」。
- GEV −6.7%: Barron's 12/10「Nscaleのデータセンター一時停止がAIの痛みを広げる」。
- STX −6.2%: StreetInsider 12/4 Goldman Sachs の格下げ。

## 次回決算の公式発表・ミネルヴィニ関連
- 今回の候補・保有に「ミネルヴィニ」を含む銘柄はなし（ALAB＝コナーズ、AMD＝ボリンジャーIII、SNDK＝ルール外）。決算評価は対象外。

## テーマ全体に関わる大きなニュース（直近1週間）
- Nvidiaの輸出政策: Barron's 12/10「Huang Unveils New Export Policy」（内容は取得不可）。Nvidia（NVDA）がリスク開示を提出（IBD 12/10、みんかぶ 12/10）。
- Anthropic: 見出し（Eurasia/Telegraph系の検索要約）にIPO価格を下回ったとの記述（Nscale記事の検索要約）。出典の日付は不明のため参考扱い。
- Salesforce が Noma（セキュリティ）を最大$17億で買収協議（CTech 12/10）。
- Tesla-SpaceXの合併協議が価格で決裂（AI Insider 12/10）。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: 半導体製造装置・材料・設計ソフト・計測（-11.7%）、半導体（-11.6%）、AIサーバー・ストレージ・メモリ・端末（-10.0%）、データセンターの電力・冷却・部品・受託製造・建設（-9.5%）、光・通信・ネットワーク（-6.5%）、AIプラットフォーム・クラウド（-5.5%）
- 1週で+5%以上のグループ: なし

## 0. 時間外（引け後）の値動き（2026-12-10 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| ACN | 監視 | 240.05 | 225.64（16:52 ET） | **-6.0%** |
| DELL | 監視 | 329.89 | 316.89（17:18 ET） | -3.9% |
| NXPI | 監視 | 251.10 | 242.02（16:24 ET） | -3.6% |
| ALAB | 候補 | 179.33 | 180.59（17:17 ET） | +0.7% |
| AMD | 保有 | 407.02 | 409.36（17:18 ET） | +0.6% |
| SNDK | 保有 | 85.45 | 85.46（17:18 ET） | +0.0% |

## 1. 市場全体（2026-12-10）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/10 Bloomberg | Stocks Fall as Fed Bets, AI Jitters Rattle Trading: Markets Wrap
- 12/10 Kiplinger | Dow Drops 1,586 Points as Rate Hike, AI Questions Abound: Stock Market Today
- 12/10 24/7 Wall St. | Stock Market Today: The Fed, Inflation, NVIDIA, and Jensen Huang Set to Make For a Volatile Morning
- 12/10 Benzinga | Nasdaq 100 Melts Down as Wall of Worry Builds — Only These 6 Stocks Are Green
- 12/10 BNN Bloomberg | The S&P 500 tumbles 2%, and the Dow drops 1,300 points in a near wipeout on Wall Street

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/10 Eurasia Business News | Stock Market Today, December 10, 2026: Stocks Set to Open Lower as Nscale Pause Rattles AI Trade
- 12/10 Yahoo Finance | How the Fed just crushed the stock market
- 12/10 Stocks Down Under | US Stock Market Crash Today: Dow Jones Plunges 1,300 Points
- 12/10 Yahoo Finance | Stock market sell-off wipes $1.5 trillion off Wall Street as Nvidia sinks to November low

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/10 Reuters | 米国株式市場・午前＝ダウ一時1000ドル超下落、ハイテク・ＡＩ株に売り
- 12/10 Yahoo!ニュース | NY株、一時1000ドル超安（時事通信）
- 12/10 トウシル | 2026年11月の米国株式市場の振り返り
- 12/10 時事ドットコム | ＮＹ株大幅下落、１５８６ドル安 ＡＩインフラ整備の先行き懸念
- 12/10 47NEWS | 【速報】NY株、一時1100ドル超安

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/10 Yahoo Finance | 3 AI Chip Stocks With Earnings Growth Over 27%
- 12/10 Barron's | Buy Broadcom and 4 Other Chip Stocks for 2027, According to Citi
- 12/10 Reuters | Wall St tumbles around 3% as AI fears jolt tech, more rate hikes seen
- 12/10 24/7 Wall St. | Intel Slides 5% as Chip Stocks Extend Their Selloff, Leaving It Down 10% for the Week but Still Up 48% This Year
- 12/10 CBS News | Stocks tumble as investors fret over stubborn inflation and rising interest rates

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/10 CNBC | Hyperscaler AI debt spreads expand
- 12/10 Goldman Sachs Asset Management | Fixed Income Outlook 1Q 2027
- 12/10 MarketWatch | Did the Fed just go too far in hiking rates? Cracks in AI debt and riskier credit say so.
- 12/10 Yahoo Finance | Oracle Stocks Climb 3.02% as AI Financing Scare Spreads Before December 14 Earnings
- 12/10 The Dark Side Of The Boom | Triple-C Contagion Is on Everyone's Mind — and If It Isn't, It Should Be

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/10 日本経済新聞 | 米物価、年明けに迫る「価格改定ショック」 インフレ高止まりの公算
- 12/10 Yahoo!ファイナンス | 米ドル/円は160円台をていねいに拾い、161円台後半を狙う戦略で！ AI関連株ショックの第一章は終わりか。日銀会合もサプライズは期待しづらく、年末までは膠着相場へ(ザイＦＸ！)
- 12/10 ザイFX！ | 欧州マーケットダイジェスト・10日 株安・金利低下・ユーロ安｜FX・為替ニュース
- 12/10 BigGo ファイナンス | ウォーシュFRB議長「株価の変動に集中せず」…ウォール街の「FRBプット」期待に歯止め
- 12/10 ｄメニューニュース | ソフトバンクグループ株は「割安」なのか？ バフェットのパートナー金言「酒と女とレバレッジ」が示す怖さの深層

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/10 Yahoo Finance | Frequency Electronics Stock Soars 22% After Hours on Record Margins
- 12/10 TradingView | Stocks to watch after hours: PL, SFIX, and MITK
- 12/10 24/7 Wall St. | Oxford Industries Stock Sinks 19% After Hours on a Surprise Holiday-Quarter Loss Forecast
- 12/10 Pro Farmer | After the Bell | Corn futures under pressure after USDA raises ending stocks
- 12/10 Seeking Alpha | Stitch Fix climbs 15% after hours amid Q1 earnings beat and Q2 guidance (SFIX:NASDAQ)
- 12/10 Seeking Alpha | RH sheds 11% after hours as Q3 results miss estimates (RH:NYSE)
- 12/10 Seeking Alpha | Quanex Building Products adds 7% after hours, Q4 revenue rises nearly 5% (NX:NYSE)

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/10 株探 | ブロードコム、決算受け時間外で上昇＝米国株個別
- 12/10 Yahoo!ファイナンス | アドビ、決算受け時間外で５％安＝米国株個別(株探ニュース)
- 12/10 Yahoo!ファイナンス | ブロードコム、決算受け時間外で上昇＝米国株個別(株探ニュース)
- 12/10 BigGo ファイナンス | 米フリークエンシー・エレクトロニクス、過去最高利益率と受注残50%増で株価急騰
- 12/10 BigGo ファイナンス | 米FRB利上げ後、時間外で半導体株が軒並み下落 ブロードコムは逆行高1%超、今夜の米CPIに注目
- 12/10 BigGo ファイナンス | 米国シエナ、26年度は過去最高も株価13%急落 50億ドル自社株買い発表も材料出尽くし
- 12/10 BigGo ファイナンス | Ciena、前四半期EPSが予想を下回るも500億ドルの自社株買いを発表、来年度見通しを上方修正
- 12/10 みんかぶ FX/為替 | アジア株 エヌビディア提出とAVGO決算が市場心理押し上げ 香港は米CPI次第か -

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/10 Fast Company | 2,778 researchers predicted the date AI will take over. Don’t wait it out
- 12/10 TradingView | Goodvision AI Holding Limited Completes SPAC Merger, Trading Starts Dec. 11
- 12/10 Yahoo Finance | GridAI Power's (GRDX) Pronghorn Acquisition Opens a New Route Into the AI Data Center Energy Market
- 12/10 TLNT | How Did My 2026 Talent Acquisition Predictions Hold Up?
- 12/10 AI Insider | Tesla-SpaceX Merger Talks Collapse Over Price, but AI and Chip Collaboration Continues
- 12/10 StockTitan | GoodVision AI Completes SPAC Merger With Calisa
- 12/10 The Tennessean | PROX.SUPPORT SIGNS AGREEMENT TO GO PUBLIC THROUGH MERGER WITH PUBLICLY TRADED COMPANY
- 12/10 CTech | Salesforce in talks to acquire Israeli cybersecurity startup Noma for up to $1.7 billion

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-12-04〜2026-12-10 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 -8.6%、1週 -15.5%、時間外 +0.0%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/7 Benzinga | SanDisk Stock Drops 12% Today — And Why Some Strategists See 25% Rebound
- 12/7 Yahoo Finance | SanDisk (SNDK) Lost its Steam. Here’s What to Expect in The Next Few Months
- 12/8 Barron's | Sandisk Stock Tops an Unwanted List and Is Primed for More Volatility

#### Yahooファイナンス
検索語: `SNDK`
- 12/10 24/7 Wall St. | SanDisk Slides 5% as a Report Says China’s YMTC Plans 4 New Factories, Adding to Fears That a Wave of New Memory Supply Could Cool Prices
- 12/10 GuruFocus.com | SanDisk Stocks Fall 4.2% as Storage Names Give Back the Memory Trade
- 12/10 Insider Monkey | Rule of 72 Explained: 5 Stocks to Double Your Money in 4 Years

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 -6.9%、1週 -16.9%、時間外 +0.6%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Benzinga | AMD Stock Sinks as OpenAI Misses Q4 Targets
- 12/7 Yahoo Finance | Why Advanced Micro Devices Stock Was Falling Today
- 12/7 Seeking Alpha | Advanced Micro Devices: 3 Reasons Why This Is My Top 2027 Long Idea (NASDAQ:AMD)

#### Yahooファイナンス
検索語: `AMD`
- 12/10 24/7 Wall St. | AMD Has Doubled This Year but Is Still 32% Below Its Record. Is the Pullback a Gift?
- 12/10 24/7 Wall St. | Intel’s 45% Drop Over 3 Months: Why One Analyst Still Sees 145% Gains Within a Year After Its Recent Troubles

### ALAB（Astera Labs, Inc.、候補、半導体、前日比 -6.6%、1週 -17.5%、時間外 +0.7%）

#### Googleニュース
検索語: `Astera Labs stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/5 TIKR.com | Coherent Sinks 7%, Astera Labs Down 7% as OpenAI Revenue Shortfall Report Hits AI Optics
- 12/5 Investing.com | Astera Labs director Stefan Dyckerhoff sells $2.56 million in stock
- 12/9 AskTraders.com | Astera Labs Shares Rise 5.4% in Today’s US Session
- 12/9 Trefis | Own Astera Labs? Broadcom’s Results May Move Your Shares

#### Yahooファイナンス
検索語: `ALAB`
- 12/9 24/7 Wall St. | This Stock Has a Realistic Path to 100% Upside. Here’s the Case
- 12/9 Stocktwits | NBIS Stock Could Double On AI Demand Being 'Real And Still Compounding,' Canaccord Says
- 12/9 TIKR | Astera Labs Rises 4% as Canaccord Starts It at Buy, Says “Fear Is a Poor Appraiser”

### ACN（Accenture plc、AIソフト・セキュリティ・ITサービス、前日比 -1.5%、1週 -3.9%、時間外 -6.0%）

#### Googleニュース
検索語: `Accenture stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Trefis | Why Did Accenture Stock Jump?
- 12/7 MarketWatch | Accenture PLC Cl A stock underperforms Monday when compared to competitors
- 12/9 Yahoo Finance | Is Accenture (ACN) Undervalued As Leadership Changes And The Share Price Jumps?
- 12/9 Moomoo | Accenture Slides as Investors Weigh a Fresh Price-Target Update Ahead of Earnings

#### Yahooファイナンス
検索語: `ACN`
- 12/9 Business Wire | ServiceNow releases open-source Craft Sharing Protocol that enables enterprises to get smarter as their people and AI agents solve problems
- 12/9 GlobeNewswire | AI Engineering Market Forecast to Grow from $18.9 Billion (2025) to $140.1 Billion by 2032, Profiling Amazon Web Services, IBM, NVIDIA, Intel, Accenture & 5 Other Key Players
- 12/9 PR Newswire | Stellantis Transforms Global HR with Workday and Accenture

## 3. 引けまでに大きく下げた銘柄（2026-12-04〜2026-12-10 の見出し）

### TER（Teradyne, Inc.、半導体製造装置・材料・設計ソフト・計測、前日比 -7.5%、1週 -17.1%、時間外 +0.1%）

#### Googleニュース
検索語: `Teradyne stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Nasdaq | Teradyne is Overvalued at 21.34X P/E: Should You Still Buy the Stock?
- 12/7 Traders Union | Why is Teradyne stock down 5.7% today?
- 12/8 Yahoo Finance Australia | Teradyne (TER) Stock Slides as Market Rises: Facts to Know Before You Trade
- 12/10 Seeking Alpha | Teradyne slides 8% amid broad market weakness (TER:NASDAQ)

#### Yahooファイナンス
検索語: `TER`
- 12/4 Simply Wall St. | 3 AI Stocks With Revenue Growth Over 14%
- 12/4 Zacks | Here's How Much a $1000 Investment in Teradyne Made 10 Years Ago Would Be Worth Today

### LRCX（Lam Research Corporation、半導体製造装置・材料・設計ソフト・計測、前日比 -7.2%、1週 -15.7%、時間外 +0.7%）

#### Googleニュース
検索語: `Lam Research stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Investing.com | Why is Lam Research stock sliding today?
- 12/9 TIKR.com | Lam Research Keeps Sliding: Why New Street Sees 43% Upside
- 12/9 Yahoo Finance | Needham Cut Its Lam Research Target to $230 From $290. It Still Sees 20% Upside
- 12/9 Zacks Investment Research | Lam Research Plunges 41% in Six Months: Buy, Sell or Hold the Stock?

#### Yahooファイナンス
検索語: `LRCX`
- 12/10 24/7 Wall St. | Applied Materials Tumbles 8% as a Broad Tech Selloff Deepens, Leaving the Chip Equipment Maker Down 19% in a Month
- 12/10 Barrons.com | SpaceX Gets a Gift as TSMC Takes Swipe at Equipment Suppliers
- 12/10 GuruFocus.com | Lam Research Stocks Fall 4.13% as Citi Cuts Its Target to $335

### Q（Qnity Electronics, Inc.、半導体製造装置・材料・設計ソフト・計測、前日比 -6.9%、1週 -15.0%、時間外 -0.0%）

#### Googleニュース
検索語: `Qnity Electronics stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/5 Investing.com UK | Qnity Electronics VP Michael Goss sells $269,348 in company stock By Investing.com
- 12/5 Investing.com Canada | Form 4 Qnity Electronics Inc: Michael G. Goss (VP, Finance & Controllership) For: 2 December
- 12/7 Investing.com | Qnity Electronics CEO Jon D. Kemp sells $909,472 in stock
- 12/9 Quantisnow | Modexus stock stops short of Samsung's cash price as traders weigh a mid-2027 close

#### Yahooファイナンス
検索語: `Q`
- 12/4 Simply Wall St. | 3 Semiconductor Stocks Riding TSMC Arizona Spending Including Lam Research Stock
- 12/7 MT Newswires | Qnity Electronics Insider Sold Shares Worth $462,480, According to a Recent SEC Filing
- 12/7 MT Newswires | Qnity Electronics Insider Sold Shares Worth $909,473, According to a Recent SEC Filing

### NVDA（NVIDIA Corporation、半導体、前日比 -5.5%、1週 -16.6%、時間外 +0.5%）

#### Googleニュース
検索語: `NVIDIA stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Yahoo Finance | Why Nvidia Stock Just Dropped Again
- 12/5 CNBC | Cybersecurity stocks surge, Nvidia sinks, and Salesforce fails to impress
- 12/7 Barron's | Nvidia Stock Falls as Jensen Huang’s Return Is Proving Costly
- 12/10 Investor's Business Daily | Nvidia Stock Falls Anew After Disclosure Of Risks

#### Yahooファイナンス
検索語: `NVDA`
- 12/10 CorpGov.com | Nvidia as a Board Issue: Vinson & Elkins Partner Zach Swartz, Live at Nasdaq
- 12/10 Investor's Business Daily | Dow Jones Futures: Market Dives In Ugly Day Two Fed Reaction; Nvidia Nears Lows As Recent Buys Buckle
- 12/10 Moby | Ciena Corporation Q4 2026 Earnings Call Summary

### SMCI（Super Micro Computer, Inc.、AIサーバー・ストレージ・メモリ・端末、前日比 -6.3%、1週 -13.7%、時間外 +0.2%）

#### Googleニュース
検索語: `Super Micro Computer stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/7 Benzinga | Why Did Super Micro Computer Stock Fall on Monday?
- 12/7 Nasdaq | SMCI Plunges 31% in a Year: Should You Buy, Sell or Hold the Stock?
- 12/8 Yahoo Finance | Why Super Micro Computer Stock Slumped Today
- 12/9 Trefis | Should You Sell Super Micro Computer Stock Now?

#### Yahooファイナンス
検索語: `SMCI`
- 12/10 24/7 Wall St. | Dell Has a $132 Billion AI Backlog and Trades at 10 Times Forward Earnings. Buy the Dip?
- 12/10 Barrons.com | Nvidia Stock Is a Hair From Key $125 Floor as Huang Unveils New Export Policy

### STX（Seagate Technology Holdings plc、AIサーバー・ストレージ・メモリ・端末、前日比 -6.2%、1週 -13.3%、時間外 -0.5%）

#### Googleニュース
検索語: `Seagate stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 StreetInsider | Seagate stock drops after Goldman Sachs downgrade
- 12/4 24/7 Wall St. | A 63-Year-Old Who Bought 1,000 Seagate Shares at $257 Just Watched the AI Selloff Send It Down 6%. Here's What's Left of Her $292,000 Gain
- 12/7 Investing.com | Why is Seagate Technology stock sliding today?
- 12/8 Yahoo Finance | Wall Street Is Losing Confidence in Seagate Stock. How You Should Play It Here

#### Yahooファイナンス
検索語: `STX`
- 12/10 GlobeNewswire | Network-Attached Storage (NAS) Market: Global Forecast to 2032 Featuring Profiles of Everpure, Seagate Technology, IBM, Synology & Other Key Players
- 12/10 Investing.com | Forget 90x Chip Stocks: Western Digital Is Growing Sales 64% at 11x

### GEV（GE Vernova Inc.、データセンターの電力・冷却・部品・受託製造・建設、前日比 -6.7%、1週 -17.8%、時間外 +0.3%）

#### Googleニュース
検索語: `GE Vernova stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Barron's | GE Vernova Stock Drops as Analyst Cuts Price Target by More Than Half
- 12/4 Yahoo Finance | GE Vernova Sinks 7% on Redburn Downgrade: Analyst Sees “Substantial Oversupply”
- 12/7 The Motley Fool | Why GE Vernova Stock Got Mashed on Monday
- 12/7 Investing.com | Why is GE Vernova stock sliding today?

#### Yahooファイナンス
検索語: `GEV`
- 12/10 Barrons.com | Nscale’s Data-Center Pause Spreads the AI Pain
- 12/10 GlobeNewswire | Microgrid Controller Market Forecast to Grow from $9.85 Billion (2026) to $27.10 Billion by 2032, Profiling Schneider Electric, Siemens, ABB, Eaton, GE Vernova & 21 Other Key Players
- 12/10 GuruFocus.com | GE Vernova Stocks Fall 3.33% as GuruFocus Scores the Business 24 Out of 100

### VRT（Vertiv Holdings Co、データセンターの電力・冷却・部品・受託製造・建設、前日比 -7.9%、1週 -17.1%、時間外 +0.4%）

#### Googleニュース
検索語: `Vertiv stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/7 Investing.com Canada | Why is Vertiv stock sliding today? By Investing.com
- 12/8 Trefis | Can Vertiv Stock Double From Here?
- 12/8 Yahoo Finance | Investors Heavily Search Vertiv Holdings Co. (VRT): Here is What You Need to Know
- 12/9 TIKR.com | Vertiv Sinks 12% in a Week on AI Spending Fears. Is a Capex “Plateau” Already in the Price?

#### Yahooファイナンス
検索語: `VRT`
- 12/9 GlobeNewswire | Data Center Cooling Market Forecast to Grow from $19.78 Billion (2026) to $38.83 Billion by 2032, Profiling Schneider Electric, Vertiv, Johnson Controls, STULZ, Rittal & 38 Other Key Players
- 12/9 Simply Wall St. | Vertiv Holdings Co (VRT) Opens Second UAE Plant, Is The Pullback A Valuation Opportunity?
- 12/9 TIKR | Modexus Soars 24% on All-Cash $14.5 Billion Samsung Buyout: “A Significant Step”
