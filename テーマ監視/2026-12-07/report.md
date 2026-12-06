# テーマ監視 2026-12-04

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -29.2%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -29.2%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 2つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -40.2% | -4.0% | **売り** | 終値 102.46 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -18.0% | -2.1% | **売り** | 終値 451.14 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

- 並びは上の「買う順番」の表と同じ（RSの高い順。勝率の高い順ではない）。注文の値段・株数・逆指値は上の表を見る。勝率・1回平均は、そのルールの過去の成績（後知恵なしの監視銘柄・2015年〜の全部の合図）。
- 空き枠: 4（同時保有4銘柄まで。保有2、うちルールの売り2）。著者が【様子見】の候補を見送るかはユーザーが決める。

| 順 | 銘柄 | ルール | 過去の勝率 | 過去の1回平均 | RS | 時間外 | ルールの判定 | 著者の判定 |
|---|---|---|---|---|---|---|---|---|
| 1 | REGN | 順張り: 新高値（V2、担当: ミネルヴィニ） | 45% | +2.1% | 96 | -0.4% | 買い（翌日の寄り付き）（S2なら見送る形・記録だけ） | 【買い】（ミネルヴィニ） |
| 2 | MSI（モトローラ・ソリューションズ） | 順張り: 新高値（V2、担当: ミネルヴィニ） | 45% | +2.1% | 94 | -0.0% | 買い（翌日の寄り付き）（S2なら見送る形・記録だけ） | 【買い】（ミネルヴィニ） |

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 【ステージ3】（大上昇を経て30週線が横ばい化し天井圏の保ち合いにあるため、第2章・第8章 [1, 2]）

2. **グループごとの局面**:
- 半導体｜ステージ3｜30週線横ばい（第2章 [1]）
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜30週線下落・線の下（第2章 [3, 4]）
- AIサーバー・ストレージ・メモリ・端末｜ステージ3｜30週線横ばい（第2章 [1]）
- 光・通信・ネットワーク｜ステージ4｜30週線下落・線の下（第2章 [3, 4]）
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜30週線下落・線の下（第2章 [3, 4]）
- AIプラットフォーム・クラウド｜ステージ4｜30週線下落・線の下（第2章 [3, 4]）
- AIソフト・セキュリティ・ITサービス｜ステージ2｜30週線上向き・線の上（第2章 [5, 6]）

3. **転換の兆し**: 出ている。テーマ指数の30週線横ばい化（第2章 [1]・第8章 [2]）、S&P500に対する相対的な強さ（RS）の悪化（第4章 [7]・第7章 [8, 9]）、7群中4群の30週線下落（第3章 [10]・第7章 [9]のステージ4入り）が該当する [11, 12]。※50日線、40%閾値、急落S2、ニュース件数等はマニュアルに規定なし [13]。

4. **テーマの外**: 判定不能（ヒートマップがデータ上で省略されているため判定不能、該当候補なし）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_ボリンジャー_prompt_1

## AMD
1. **投資判断**: 【保有継続】（早期撤退理由なし）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜天井形なし（第13章）[1]
- 避けるべき時期（決算など）｜なし｜決算2027-02-02（規定なし）[2]
- 悪材料｜なし｜規定なし（用語集）[3]
3. **現状パターンと価格**:
- 保有中: `売りの予約注文: 指値売り 576.48（現在値比 +27.8%）`
4. **注意点**: スクリプトの手じまい条件に従い執行すること。

## 1_ミネルヴィニ_prompt_1

## MSI
1. **投資判断**: 【買い】（止める理由なし）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜第5・10章（第2ステージ適合）[1, 2]
- 避けるべき時期（決算など）｜なし｜第7章（決算まで67日）[3]
- 悪材料｜判定不能｜ニュース記載省略
3. **現状パターンと価格**:
- 現状パターン: A（20日高値ブレイク）
- 本日の発注: 翌日の寄り付きで成行
4. **注意点**: 上ヒゲ（スクワット）後のため逆指値損切りを厳守[4]。

## 1_ミネルヴィニ_prompt_2

## REGN
1. **投資判断**: 【買い】（第2ステージの新高値ブレイク、止める理由なし）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜第5章・第10章（トレンドテンプレート適合・新高値）
- 避けるべき時期（決算など）｜なし｜第7章（次回決算発表まで55日）
- 悪材料｜なし｜第7章・第8章（直近EPS+35%・売上+36%と好調）
3. **現状パターンと価格**:
- 現状パターン: A（直前2年最高値を上抜け条件成立）
- 本日の発注: 翌日の寄り付きで成行
4. **注意点**: 本の最大損失ルールは上限10%（第13章）。スクリプトの15%ではなく買値から10%以内にストップを設定すること。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | +1.5% | -6.8% | -10.7% | 5位 | 12% | 横ばい（-15.5%、+1.4%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | +2.1% | -11.1% | -21.4% | 6位 | 0% | 下落（-20.0%、-1.2%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | +6.6% | -4.6% | -32.1% | 7位 | 22% | 横ばい（-12.5%、+3.0%） |
| 光・通信・ネットワーク | 9 | +12.2% | +9.8% | +0.6% | 1位 | 56% | 下落（-6.2%、-0.8%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | +4.2% | -1.3% | -6.9% | 4位 | 32% | 下落（-8.0%、-1.2%） |
| AIプラットフォーム・クラウド | 11 | +2.7% | -1.0% | -1.5% | 2位 | 27% | 下落（-7.7%、-0.2%） |
| AIソフト・セキュリティ・ITサービス | 14 | +2.7% | -4.4% | -2.4% | 3位 | 36% | 上昇（+5.5%、+3.3%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **横ばい**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 728.08、100日線 756.68、20日前の線 758.43。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 9362.48、直近60取引日の最高値 13217.82 から -29.2%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-11-20〜2026-12-04）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 47件 | 21件 | 4.2 | 37件（2.3） | **悪いニュースが続いている** |
| AIサーバー・ストレージ・メモリ・端末（9） | 15件 | 3件 | 2.0 | 38件（4.2） | **良いニュースが多い** |
| AIプラットフォーム・クラウド（11） | 6件 | 4件 | 0.9 | 4件（0.4） |  |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 12件 | 1件 | 0.7 | 4件（0.2） |  |
| AIソフト・セキュリティ・ITサービス（14） | 5件 | 1件 | 0.4 | 11件（0.8） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 1件 | 2件 | 0.3 | 3件（0.3） |  |
| 光・通信・ネットワーク（9） | 0件 | 3件 | 0.3 | 4件（0.4） |  |

印のグループ（半導体）の最近の見出し: 2026-12-05 What Nvidia said after Jensen Huang ‘misses’ one of the biggest ‘chip events’ in America attended by CEOs of AMD, Apple and other tech companies（شبكة تواصل الإخبارية）／2026-12-05 Nvidia misses SEC deadline for quarterly report as it probes Jensen Huang's affairs（electronics.economictimes.indiatimes.com）／2026-12-05 Advanced Micro Devices (AMD) Grapples With AI Demand Questions After A Major Customer Misses By 20%（Yahoo Finance）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-04 All You Need to Know About Dell Technologies (DELL) Rating Upgrade to Strong Buy（Yahoo Finance）／2026-12-04 Goldman Buys the Micron Dip, Cools on Seagate's Rally（TradingView）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -29.2%（−15%以下が条件）、●A 前の1年の上げ +93.7%（+80%以上）、・B 雇用の伸び 111千人/月（2026-10まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝2つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -6.0%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 26%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Lodging | +0.4% | +0.0% | +20.4% | +8.4% | +30.7% |
| 2 | Discount Stores | -2.6% | +1.6% | +19.0% | +12.1% | +17.5% |
| 3 | Advertising Agencies | -1.6% | +29.3% | +17.7% | -19.5% | -31.8% |
| 4 | REIT - Hotel & Motel | +3.0% | +1.3% | +17.5% | +15.9% | +53.9% |
| 5 | Beverages - Wineries & Distilleries | +3.5% | +5.2% | +16.4% | +9.0% | -4.6% |
| 6 | Furnishings, Fixtures & Appliances | +4.0% | +4.9% | +16.1% | +40.2% | +23.3% |
| 7 | Household & Personal Products | +1.2% | +3.2% | +13.9% | +19.4% | +16.2% |
| 8 | Consulting Services | +1.5% | +2.1% | +13.4% | +16.1% | -2.6% |
| 9 | Diagnostics & Research | +3.1% | -1.2% | +12.9% | +38.9% | +18.8% |
| 10 | Insurance - Diversified | -0.2% | -0.3% | +12.6% | +17.1% | +14.6% |
| 11 | Home Improvement Retail | -0.8% | +1.3% | +12.5% | +14.3% | -1.4% |
| 12 | Medical Distribution | -1.1% | +1.0% | +12.5% | +33.0% | +24.8% |
| 13 | Information Technology Services | +4.5% | +1.7% | +11.4% | +5.9% | -14.8% |
| 14 | Drug Manufacturers - Specialty & Generic | +1.4% | +2.8% | +11.2% | +15.9% | +18.9% |
| 15 | Auto Manufacturers | +1.8% | +4.6% | +10.9% | +4.7% | -7.0% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 138位、Semiconductor Equipment & Materials 139位、Computer Hardware 141位、Communication Equipment 91位、Electronic Components 121位、Software - Infrastructure 95位、Software - Application 85位、Internet Content & Information 110位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| CRWV | AIプラットフォーム・クラウド | -12.2% | 0.9倍 | 47.94 | 下 | 1 | 下落相場 |
| NBIS | AIプラットフォーム・クラウド | -11.5% | 1.1倍 | 101.65 | 下 | 3 | 下落相場 |
| ARM | 半導体 | -10.2% | 1.5倍 | 161.39 | 下 | 12 | 下落相場 |
| COHR | 光・通信・ネットワーク | -9.5% | 1.1倍 | 244.30 | 下 | 28 | 下げ |
| ORCL | AIプラットフォーム・クラウド | -9.4% | 1.6倍 | 97.52 | 下 | 1 | 下げ |
| FTNT | AIソフト・セキュリティ・ITサービス | +8.3% | 1.9倍 | 178.25 | 上 | 98 | 上げ |
| MPWR | 半導体 | -8.1% | 0.9倍 | 1339.74 | 上 | 74 | 上げ |
| AMD | 半導体 | -8.0% | 1.1倍 | 451.14 | 下 | 97 | 下げ |
| AVGO | 半導体 | -7.8% | 1.1倍 | 317.18 | 下 | 14 | 下げ |
| NVDA | 半導体 | -7.8% | 1.6倍 | 138.81 | 下 | 3 | 下落相場 |
| FLEX | データセンターの電力・冷却・部品・受託製造・建設 | -7.7% | 0.7倍 | 73.98 | 下 | 12 | 下げ |
| TER | 半導体製造装置・材料・設計ソフト・計測 | -7.6% | 0.9倍 | 235.60 | 下 | 7 | 下落相場 |
| ALAB | 半導体 | -7.4% | 1.2倍 | 201.43 | 下 | 32 | 下げ |
| AKAM | 光・通信・ネットワーク | +7.3% | 1.4倍 | 108.82 | 上 | 40 | 上げ |
| INTC | 半導体 | -7.2% | 0.9倍 | 58.51 | 下 | 16 | 下落相場 |
| ON | 半導体 | -7.2% | 1.2倍 | 66.39 | 下 | 20 | 下げ |
| LRCX | 半導体製造装置・材料・設計ソフト・計測 | -6.8% | 0.9倍 | 196.50 | 下 | 9 | 下落相場 |
| VRT | データセンターの電力・冷却・部品・受託製造・建設 | -6.8% | 0.9倍 | 191.54 | 下 | 5 | 下げ |
| GEV | データセンターの電力・冷却・部品・受託製造・建設 | -6.7% | 1.0倍 | 785.17 | 下 | 27 | 下落相場 |
| STX | AIサーバー・ストレージ・メモリ・端末 | -6.6% | 0.7倍 | 543.12 | 下 | 64 | 下落相場 |
| AMAT | 半導体製造装置・材料・設計ソフト・計測 | -6.5% | 0.9倍 | 321.60 | 下 | 12 | 下落相場 |
| MCHP | 半導体 | -6.5% | 1.1倍 | 62.50 | 下 | 14 | 下落相場 |
| NXPI | 半導体 | -6.4% | 1.3倍 | 268.60 | 上 | 75 | 上げ |
| MRVL | 半導体 | -5.9% | 1.1倍 | 151.91 | 下 | 42 | 下げ |
| CEG | データセンターの電力・冷却・部品・受託製造・建設 | -5.9% | 0.8倍 | 248.05 | 下 | 8 | 下げ |
| LITE | 光・通信・ネットワーク | -5.7% | 0.7倍 | 577.87 | 下 | 31 | 下落相場 |
| GLW | 光・通信・ネットワーク | -5.6% | 0.6倍 | 112.93 | 下 | 13 | 下落相場 |
| KLAC | 半導体製造装置・材料・設計ソフト・計測 | -5.6% | 1.2倍 | 145.65 | 下 | 19 | 下げ |
| DELL | AIサーバー・ストレージ・メモリ・端末 | -5.6% | 0.8倍 | 355.17 | 下 | 98 | 下げ |
| SMCI | AIサーバー・ストレージ・メモリ・端末 | -5.4% | 0.7倍 | 24.53 | 下 | 2 | 下げ |
| CIEN | 光・通信・ネットワーク | -5.2% | 1.0倍 | 278.01 | 下 | 20 | 下落相場 |
| Q | 半導体製造装置・材料・設計ソフト・計測 | -5.1% | 0.9倍 | 115.47 | 下 | 46 | 下げ |
| FFIV | 光・通信・ネットワーク | +1.0% | 2.5倍 | 395.90 | 上 | 83 | 上げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

| 銘柄 | 種類 | 前日比 | 出来高（50日平均の倍） | RS | 終値 |
|---|---|---|---|---|---|
| TGT | 1年の高値更新 | +0.5% | 0.7倍 | 96 | 176.84 |
| REGN | 1年の高値更新 | +1.7% | 1.1倍 | 96 | 1018.84 |
| A | 1年の高値更新 | +1.5% | 0.6倍 | 95 | 184.37 |
| LH | 1年の高値更新 | +1.4% | 0.7倍 | 95 | 381.83 |
| CPAY | 1年の高値更新 | +0.4% | 1.1倍 | 94 | 465.63 |

- ほかに6銘柄: WAT（1年の高値更新、RS 93）、DGX（1年の高値更新、RS 93）、MAS（1年の高値更新、RS 92）、ADP（1年の高値更新、RS 91）、AMGN（1年の高値更新、RS 91）、ROP（1年の高値更新、RS 90）

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 102.46 | -40.2% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 451.14 | -18.0% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 576.48（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-03の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

パターン: A＝最新の足で採用ルールの条件が成立（押し目・ミネルヴィニ・新高値V2は翌日の寄り付きで成行、急落の底は合図の日の終値の2%下に指値で3取引日待つ。2026-11-03 ユーザー採用）。条件の成立が目前の銘柄（B）は、予約の注文をやめたので節6-3に参考として出す（2026-10-25 ユーザー決定）。

| 銘柄 | グループ | パターン | 種類 | ルールの過去の成績 | 終値 | 前日比 | RS | 50日線の傾き | 局面 | 当てはまった条件 | 次回決算予定日 | 注文の目安 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MSI | 光・通信・ネットワーク | A | 順張り: 新高値（V2、担当: ミネルヴィニ） | 1位（勝率45%・1回平均+2.1%） | 566.97 | +0.2% | 94 | +5.8% | 上昇相場 | 監視銘柄のRS上位10以内（10位）、トレンドテンプレート8条件、RS 94（≧90）、終値が直前20日の最高値（終値）565.67を上回る、上げ下げの出来高比（50日）1.74（≧1.3）、終値が直前2年の最高値566.62以上（上値のレジスタンスなし） | 2027-02-09（67日後） | 翌日の寄り付きで買い。損切り: 買値の15%下。手じまい: 引けで50日線を割った翌日の寄り付き。**株数の目安: 4株**（2,384ドル÷566.97。今日の終値。寄り付きの値段で変わる）、購入金額 約2,268ドル |
| REGN | テーマの外（Biotechnology） | A | 順張り: 新高値（V2、担当: ミネルヴィニ） | 1位（勝率45%・1回平均+2.1%） | 1018.84 | +1.7% | 96 | +7.8% | 上昇相場 | テーマの外の強い銘柄のRS上位10以内（6位）、トレンドテンプレート8条件、RS 96（≧90）、終値が直前20日の最高値（終値）1001.37を上回る、上げ下げの出来高比（50日）1.48（≧1.3）、終値が直前2年の最高値1013.73以上（上値のレジスタンスなし） | 2027-01-28（55日後） | 翌日の寄り付きで買い。損切り: 買値の15%下。手じまい: 引けで50日線を割った翌日の寄り付き。**株数の目安: 2株**（2,384ドル÷1018.84。今日の終値。寄り付きの値段で変わる）、購入金額 約2,038ドル |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

- 2倍ETF: 2倍ETFがある銘柄（ユーザーがムームー証券で買えることを確認した38銘柄のうち、目減りが年15%未満のもの）は、株の代わりに2倍ETFを買う（2026-10-04 ユーザー決定。`バックテスト結果/2倍ETFを使う決まり.md`。年率 約27%→約33%、確定した損益だけの最大下落率 約30%→約31%、含み損込みは約33%→約45%）。買う金額は株と同じ（資金の25%）。合図・損切り（元の株の買値の15%下＝ETFでは約30%下）・手じまいはすべて元の株の値段で判定する。指値・逆指値はETFの値段に直して置く。どのETFかは `新分析ツール/2倍ETFの対応表.json`（売買代金が1日500万ドル以上で、直近1年の目減りが一番小さいもの）。**2倍ETFで買うのは、S&P500が20週線（100日線）で「上昇」の局面のときだけ。横ばい・下落の局面では元の株で買う**（案1、2026-10-13 ユーザー採用。買う日に決め、買った後は局面が変わってもそのまま持つ。`バックテスト結果/流れ（市場の局面）を使う形.md`）。

- ルールの過去の成績: 今の売りのルールで、後知恵なしの監視銘柄・2015年〜の全部の合図の1回ごとの成績（2026-10-02計算、`新分析ツール/バックテスト結果/ルールごとの成績.md`）。順位は1回平均（1回の売買で平均いくら増えるか）の順。表はパターン（A→B）ごとに、この順位の良い順に並べた（表示の順番だけ。買う順番・件数の上限は変えていない。候補の選び方を変えても成績は変わらなかったため。2026-10-02 ユーザーの指示）。著者には渡さない。

- 悪いニュースが続いているグループ（半導体）の候補（記録だけ。売買のルールは変えない。著者には渡さない）: なし

- 候補の数: 空き枠4（同時保有4銘柄まで。保有2、うち今日ルールの売りが成立2）＋予備2件まで表に出した（2026-10-25 ユーザー決定）。省いた候補はない。

- テーマの外の候補（グループが「テーマの外」）: 監視銘柄の候補で枠が埋まらないときに使う（監視銘柄の候補を先に買う）。S&P500の今の構成銘柄のうち監視銘柄でない銘柄から、RS≧90・30週線が上向きで終値がその上・業種の3カ月の強さが上位20%の18銘柄を調べ、空き枠2つ分まで出した。バックテストでは、テーマの外の強い銘柄で空き枠を埋めると、テーマが弱い時期の成績が支えられた（`バックテスト結果/半導体・AIに特化した場合.md`。2026-10-01 ユーザー決定）。

- RS≧80の押し目（ボリンジャーIII）は、バックテストで成績がより安定していた（PF3.27、最大下落20%）。

## 6-2. 参考: ワインスタイン10週の合図（売買には使わない・著者には送らない）

後知恵なしのバックテストで、今の4つのルールに加えると年率が下がった（27.1%→22.9〜26.3%。`バックテスト結果/ワインスタイン10週を加えるか.md`）ため、2026-10-04 から参考の表示だけにした（ユーザー決定）。強い銘柄が10週の高値に近づいている、という事実として見る。

| 参考の銘柄 | グループ | パターン | 種類 | 終値 | 前日比 | RS | 当てはまった条件 |
|---|---|---|---|---|---|---|---|
（Bは監視銘柄を先に、RSの高い順に10件まで。ほかに2件）

| BIIB | テーマの外（Drug Manufacturers - General） | A | 順張り: ワインスタイン（10週の高値上抜け） | 301.54 | -2.2% | 98 | 週足の終値が直前10週の高値269.89を出来高2.3倍で上抜け、10週線が上向き |
| EMR | データセンターの電力・冷却・部品・受託製造・建設 | B | 予約: ワインスタイン（10週の高値の手前） | 166.98 | -1.5% | 76 | 直前10週の高値171.39まで2.6%、10週線が上向き |
| AAPL | AIサーバー・ストレージ・メモリ・端末 | B | 予約: ワインスタイン（10週の高値の手前） | 345.87 | -0.3% | 75 | 直前10週の高値360.83まで4.3%、10週線が上向き |
| NXPI | 半導体 | B | 予約: ワインスタイン（10週の高値の手前） | 268.60 | -6.4% | 75 | 直前10週の高値274.21まで2.1%、10週線が上向き |
| TSLA | AIプラットフォーム・クラウド | B | 予約: ワインスタイン（10週の高値の手前） | 410.65 | -3.3% | 51 | 直前10週の高値414.23まで0.9%、10週線が上向き |
| CRL | テーマの外（Diagnostics & Research） | B | 予約: ワインスタイン（10週の高値の手前） | 363.49 | +1.1% | 98 | 直前10週の高値379.63まで4.4%、10週線が上向き |
| A | テーマの外（Diagnostics & Research） | B | 予約: ワインスタイン（10週の高値の手前） | 184.37 | +1.5% | 95 | 直前10週の高値188.99まで2.5%、10週線が上向き |
| LLY | テーマの外（Drug Manufacturers - General） | B | 予約: ワインスタイン（10週の高値の手前） | 1424.07 | +2.4% | 94 | 直前10週の高値1475.25まで3.6%、10週線が上向き |
| PTC | テーマの外（Software - Application） | B | 予約: ワインスタイン（10週の高値の手前） | 196.50 | -0.1% | 93 | 直前10週の高値197.08まで0.3%、10週線が上向き |
| TMO | テーマの外（Diagnostics & Research） | B | 予約: ワインスタイン（10週の高値の手前） | 705.92 | +1.6% | 91 | 直前10週の高値727.56まで3.1%、10週線が上向き |
| DLTR | テーマの外（Discount Stores） | B | 予約: ワインスタイン（10週の高値の手前） | 152.82 | +3.0% | 90 | 直前10週の高値156.99まで2.7%、10週線が上向き |


# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-04 引け時点）

## テーマ全体の下げの原因
確認元: headlines.md（Reuters・株探・Yahoo 12/4）、検索「Nvidia delays 10-Q」「OpenAI revenue report」「Hunterbrook Arm」「November jobs report」。
- きっかけ1: WSJ報道（12/4）でOpenAIの売上が社内目標を約20%下回ると伝わり、取引先のORCL・CRWV・NBIS・AMD・ARMが下落（Motley Fool、24/7 Wall St. 12/4。日経は「オープンAIショック」、SKハイニックス-6%）。OpenAI側の反論は未確認。
- きっかけ2: NVDAが10-Qの提出期限に間に合わず（12/4。内部統制の弱点と、CEOを巡る取締役会調査が理由）。約8%安、1か月で約-31%（Reuters、IBTimes 12/4）。商務長官の上院証言は12/17。
- 広がり: SOX -6.4%（24/7 Wall St. 12/5）、NYダウ -396ドル（時事 12/4）。11月雇用統計は-6,000人（予想+86,000人、失業率4.0%）（CFO Dive 12/4）。FOMCは12/8-9、利上げ・利下げの見方は報道間で食い違い、取得不可。
- S&P500終値・VIX・ハイイールド債の当日数値: 取得不可。

## 信用（社債）
- CoreWeaveは「優良企業のように借り、債券は低格付け並みに取引」（TheStreet 12/4）。無担保債の利回り約17.5%、S&P格付けB+（fourweekmba、11月下旬時点。二次情報）。
- ORCLは100ドルを2023年以来初めて割った（24/7 Wall St. 12/5）。Goldman: AI債券市場は持ちこたえているが、より大きな試練に警戒（12/4）。12/4当日のCDS等の数値は取得不可。

## 引け後・時間外の材料
±5%以上の監視銘柄はなし（最大はSNDK -4.0%）。
- SNDK -4.0%、JCI -4.0%、DELL -3.9%: 原因の見出しは見つからなかった。
- NVDA -3.6%、COHR -3.4%、MRVL -3.3%、HPE -3.0%、GLW -3.0%、CRWV -3.0%: 10-Q遅延とOpenAI報道の続き。個別の新材料は見つからなかった。
- AMD -2.1%、REGN -0.4%、MSI -0.0%: 下記の各節を参照。
- 監視外: PagerDuty +12%（利益見通し引き上げ）、Guidewire -12%（弱い見通し）（Yahoo、24/7 Wall St. 12/4）。
- NasdaqとNYSE Arcaは12/6から1日23時間取引（BBC 12/4）。

## SNDK（保有、ルール外）
- 時間外 -4.0%、原因の見出しは見つからなかった。
- 12/4-5 Goldmanがマイクロンを買いに引き上げ（目標1,100ドル）、Seagateには慎重（TradingView、24/7 Wall St.）。12/2に下げた記事あり（Yahoo Finance）。
- 悪材料: 確認できず

## AMD（保有、ボリンジャーIII）
- 12/4 約-8〜9%。WSJ報道でOpenAI（6GW分のチップ供給契約先）が売上目標を約20%下回る（Motley Fool 12/4）。AMDの公式コメントは見つからなかった。
- 悪材料: あり（主要顧客OpenAIの売上未達報道）

## MSI（候補）
- 12/3 CEOとCFOが約3,100万ドルを売却、直後に52週高値（24/7 Wall St.）。事前計画かは確認できず。
- 12/2 大手ファンド6社が売却、8社が買い（TIKR）。
- 次回決算は scan.md の2027-02-09。公式発表は未確認。
- 悪材料: あり（経営陣の大口売却）

## REGN（候補、テーマの外）
- 12/4 Q3の好決算と機関投資家の買いで上昇（FX Empire）。12/3 Dupixent販売が過去最高（Simply Wall St.）。11/17 Libtayo EU承認（Regeneron）。
- 決算: 直近のBeat/Miss・ガイダンスは取得不可。予想の修正（直近30日）: 確認できず
- 悪材料: 確認できず

## 急騰・急落した銘柄
- CRWV -12.2%、NBIS -11.5%、ORCL -9.4%: OpenAI報道と信用不安（上記）。
- ARM -10.2%: 12/3 Hunterbrookが空売りを開示。SoftBank（約86%保有）が年約8億ドル（売上の約14%）でArmを支えていると指摘、両社は市場条件の取引と反論（24/7 Wall St.、Benzinga 12/4）。OpenAI報道も重なった。
- NVDA -7.8%、AMD -8.0%: 上記。
- AVGO、MPWR、TER、LRCX、AMAT、KLAC、MCHP、ON、INTC、ALAB、NXPI、MRVL、FLEX、VRT、GEV、CEG、STX、DELL、SMCI、LITE、GLW、CIEN: SOX全面安に連れた下げ。個別材料は見つからなかった。AVGOの決算は来週（株探 12/5）。
- COHR -9.5%: 11/30に+14%上げた後（Coinpedia）。空売り筋が設備投資に疑問（Insider Monkey 12/3）。12/4固有の原因は見つからなかった。
- FTNT +8.3%: 12/3に約12%上げ、UBS会議でプラットフォーム拡大を説明（Unusual Whales 12/3）。12/4の追加材料は見つからなかった。
- AKAM +7.3%: HSBCが買いに引き上げ（目標163ドル）（MT Newswires 12/4）。
- FFIV +1.0%: AIエージェント保安のZenityを約7億ドルで買収（MT Newswires 12/4）。

## 監視外の注目銘柄
- REGN: 上記。TGT・A・LH・CPAY: 材料は取得不可。

## 来週の予定
- FOMC（12/8-9）、Broadcom決算（株探 12/5）。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: なし
- 1週で+5%以上のグループ: 光・通信・ネットワーク（+12.2%）、AIサーバー・ストレージ・メモリ・端末（+6.6%）

## 0. 時間外（引け後）の値動き（2026-12-04 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| SNDK | 保有 | 102.50 | 98.35（19:59 ET） | -4.0% |
| JCI | 監視 | 144.24 | 138.50（18:39 ET） | -4.0% |
| DELL | 監視 | 354.98 | 341.20（19:59 ET） | -3.9% |
| NVDA | 監視 | 138.63 | 133.63（19:59 ET） | -3.6% |
| COHR | 監視 | 244.26 | 236.06（19:59 ET） | -3.4% |
| MRVL | 監視 | 151.84 | 146.80（19:59 ET） | -3.3% |
| HPE | 監視 | 46.22 | 44.82（19:48 ET） | -3.0% |
| GLW | 監視 | 112.94 | 109.53（19:58 ET） | -3.0% |
| CRWV | 監視 | 47.90 | 46.46（19:59 ET） | -3.0% |
| AMD | 保有 | 450.63 | 441.10（19:59 ET） | -2.1% |
| REGN | 候補 | 1018.88 | 1015.00（19:37 ET） | -0.4% |
| MSI | 候補 | 567.04 | 566.97（16:09 ET） | -0.0% |

## 1. 市場全体（2026-12-04）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/4 Nasdaq | Stock Market News for Dec 4, 2026
- 12/4 BBC | Wall Street to launch all-night share trading
- 12/4 Bloomberg | Stocks Slide on Tech Worries, Weak Payrolls Data: Markets Wrap
- 12/4 Nasdaq | Stock Market Today, Dec. 4: UiPath Falls After Fourth-Quarter Revenue Guidance Misses Expectations
- 12/5 Morning Brew | 23-hour-per-day stock trading starts tomorrow

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- （取得できなかった）

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/4 野村證券 | エヌビディア、好決算でも時間外で株価下落 米国株式市場への影響と今後の注目点 野村證券・村山誠
- 12/4 Reuters | 米国株式市場＝大幅安、決算書類提出延期報道でエヌビディアが急落 | ロイター
- 12/4 外為どっとコム | 【見通し】NY株見通しーオープンAIの苦戦報道で軟調か、金利見通しを巡り雇用統計に注目
- 12/4 Yahoo!ニュース | NY株続落、396ドル安 AI関連銘柄売られる（時事通信）
- 12/5 株探 | 米国株式市場見通し：来週はFOMCやブロードコムの決算が注目材料に

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- （取得できなかった）

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/4 The Dark Side Of The Boom | The AI Credit Shakeout: Goldman Finds the Bond Market Holding Up — but Warns of a Bigger Test Ahead
- 12/4 Advisor Perspectives | Can AI-Related Debt Ride Out the Blue Tsunami? - WisdomTree, Inc. - Commentaries
- 12/4 Nasdaq | Biweekly Investment Insights: A Market in Transition
- 12/4 World Gold Council | You asked, we answered — What is gold's optimal portfolio weight in various macro environments?
- 12/5 IG | AI Debt Under Pressure: What Wider Spreads Mean for Tech

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/4 野村證券 | 11月“ダブルショック”をどう見るか 日米株価急落の背景と今後の見通し 野村證券・池田雄之輔
- 12/4 日本経済新聞 | 韓国株4日 7日ぶり大幅反落 「オープンAI」ショック直撃 SKハイニックス6%安
- 12/4 Yahoo!ファイナンス | ミガロホールディングス(株)【5535】：掲示板
- 12/4 BeInCrypto | エヌビディア株、新たな市場ショック懸念で10％下落
- 12/5 note | 中東ショックで「プラから紙へ」の大移動が始まった。脱プラ・紙化シフトで業績が伸びる厳選20銘柄【2026年12月版】

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/4 The Defiant | Kraken Launches After-Hours Stock Perps for US Traders
- 12/4 Yahoo Finance | MOD Stock Soars After-Hours On $15B Samsung Buyout Report
- 12/4 24/7 Wall St. | Guidewire Stock Plunges 12% After Hours on a Soft Forecast
- 12/4 ChartMill | After-Hours Movers: MOD and JDZG Lead Postmarket Gainers; FTHM and RETO Slide
- 12/4 Investing.com | Why is Modexus Solutions stock surging after hours Friday?
- 12/4 Yahoo Finance | PagerDuty Stock Jumps 12% After Hours on a Raised Profit Forecast
- 12/5 WUSA9 | Extended trading hours for Nasdaq and NYSE Arca set to begin Sunday: Here's what changes for investors
- 12/5 CNN | AAPL Stock Quote Price and Forecast

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/4 株探 | ページャーデューティー、決算受け時間外で１３％高＝米国株個別
- 12/4 Yahoo!ファイナンス | ヴィーバ、決算受け時間外で９％安＝米国株個別(株探ニュース)
- 12/4 Reuters | エヌビディア、四半期報告提出延期か 株価9％安 | ロイター
- 12/4 株探 | ナスダック１００が大幅安 オープンＡＩの報道に敏感に反応 米雇用統計は予想外の減少も反応小幅＝米国株
- 12/4 SBI証券 | 米国株式23時間取引に関する対応について（2026/12/4更新）
- 12/4 株探 | ヴィーバ、決算受け上昇 幅広い事業で需要拡大 評価はまちまち＝米国株個別
- 12/4 BigGo ファイナンス | 米コストコ、11月売上高11.9%増 アナリストが第1四半期決算を前に目標株価引き上げ

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/4 SiliconANGLE | F5 to acquire AI agent security specialist Zenity for $700M
- 12/4 OrangeSlices AI | IRS inks contract to acquire Google Contact Center AI Support Services
- 12/4 TechTarget | Dialpad’s acquisition of Ada aims to bring UC, CX and AI together
- 12/4 CTech | F5 acquires Israeli AI security startup Zenity in $900 million deal
- 12/4 Digg | F5 to acquire AI-agent security firm Zenity for about $700 million, SecurityWeek reports
- 12/4 The Business Journals | F5 reaches $700 million deal to acquire AI cybersecurity company
- 12/4 AI Weekly | Yellow.ai, Bluerock File S-4 for $550M SPAC Merger; YAI Eyed
- 12/5 Pulse 2.0 | F5 To Acquire AI Agent Security Company Zenity For About $700 Million

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-11-28〜2026-12-04 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 +1.3%、1週 +20.0%、時間外 -4.0%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/2 Yahoo Finance | Why Sandisk Stock Is Down Today
- 12/2 Investing.com | Why is SanDisk stock sliding today?
- 12/4 Trefis | Why Is SanDisk Stock Going Up?

#### Yahooファイナンス
検索語: `SNDK`
- 12/5 24/7 Wall St. | Micron Is Down 11% in a Month. Goldman Sachs Just Upgraded It to Buy With a $1,100 Target. Can MU Get Back to $800?
- 12/5 Motley Fool | Here's What a $10,000 Investment in Sandisk (SNDK) Stock -- Which Recently Split 8 for 1 -- Could Be Worth in 2027, 2030, and 2035
- 12/5 TIKR | Cameron Dawson Says Micron’s Margins “Fall a Lot” in a Downturn. Analysts Already Pencil In a 22-Point Drop

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 -8.0%、1週 +6.3%、時間外 -2.1%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- （取得できなかった）

#### Yahooファイナンス
検索語: `AMD`
- 12/5 24/7 Wall St. | Chip Stocks Plunge as the SOX Falls 6.4% a Day After Topping 10,000
- 12/5 Motley Fool | AMD and Nvidia Are 2 of the Leading AI Chip Companies. Here’s the One I’d Invest in Today
- 12/5 Simply Wall St. | Advanced Micro Devices (AMD) Grapples With AI Demand Questions After A Major Customer Misses By 20%

### MSI（Motorola Solutions, Inc.、候補、光・通信・ネットワーク、前日比 +0.2%、1週 +4.1%、時間外 -0.0%）

#### Googleニュース
検索語: `Motorola Solutions stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- （取得できなかった）

#### Yahooファイナンス
検索語: `MSI`
- 12/2 Business Wire | Jason Winkler, Executive Vice President and CFO, Motorola Solutions, to Participate in the 2026 Barclays Global Technology Conference
- 12/2 TIKR | Ken Fisher and 5 Other Big Funds Sold Motorola Solutions Last Quarter, While 8 Bought. Who’s Right?
- 12/3 24/7 Wall St. | Motorola’s CEO and CFO Sold $31 Million of Stock Right Before a 52-Week High

### REGN（Regeneron Pharmaceuticals, Inc.、候補、時間外 -0.4%）

#### Googleニュース
検索語: `Regeneron Pharmaceuticals stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- （取得できなかった）

#### Yahooファイナンス
検索語: `REGN`
- 12/3 Simply Wall St. | Is Gene Editing Breakthrough Altering The Investment Case For Regeneron (REGN)?
- 12/3 Simply Wall St. | Is Regeneron Pharmaceuticals (REGN) Fully Valued Following Record Dupixent Sales And CRISPR Progress?
- 12/4 FX Empire | Regeneron Pharmaceuticals Rises on Strong Q3 Earnings and Institutional Buying

## 3. 引けまでに大きく下げた銘柄（2026-11-28〜2026-12-04 の見出し）

### CRWV（CoreWeave, Inc.、AIプラットフォーム・クラウド、前日比 -12.2%、1週 +8.6%、時間外 -3.0%）

#### Googleニュース
検索語: `CoreWeave stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- （取得できなかった）

#### Yahooファイナンス
検索語: `CRWV`
- 12/4 Insider Monkey | CoreWeave (CRWV) Faces Wall Street Reality Check
- 12/4 TheStreet | CoreWeave borrows like a blue chip as its bonds trade like junk
- 12/5 Insider Monkey | CoreWeave’s $132.5 Billion Backlog Comes With a Cost Already Showing Up in Earnings

### NBIS（Nebius Group N.V.、AIプラットフォーム・クラウド、前日比 -11.5%、1週 +13.6%、時間外 -2.9%）

#### Googleニュース
検索語: `Nebius stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- （取得できなかった）

#### Yahooファイナンス
検索語: `NBIS`
- 12/4 24/7 Wall St. | IREN Just Plunged 10% as OpenAI’s Revenue Report Hits AI Cloud Stocks. Here’s What It Means for a 66-Year-Old With $100,000 in IREN
- 12/4 Insider Monkey | Nebius Group (NBIS) is Losing Big Ahead of This Crucial Event
- 12/4 MT Newswires | Sector Update: Tech Stocks Fall Late Afternoon

### ARM（Arm Holdings plc、半導体、前日比 -10.2%、1週 -5.9%、時間外 -1.9%）

#### Googleニュース
検索語: `Arm stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Yahoo Finance | Why Arm Holdings Stock Was Falling Today
- 12/4 Benzinga | Why Is Arm Stock Sinking Friday?
- 12/4 Investing.com | Why is Arm stock sliding today?
- 12/4 Crypto Briefing | Arm Holdings stock falls amid Hunterbrook short report

#### Yahooファイナンス
検索語: `ARM`
- 12/4 TipRanks | Nvidia Stock (NVDA) Dives over 7% Despite Praise from Goldman Sachs
- 12/5 Insider Monkey | 10 High-Flying Stocks That Can’t Risk an Earnings Miss

### COHR（Coherent Corp.、光・通信・ネットワーク、前日比 -9.5%、1週 +9.2%、時間外 -3.4%）

#### Googleニュース
検索語: `Coherent stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/30 Investing.com | Why is Coherent stock rallying today?
- 11/30 Coinpedia | Coherent Stock Soars 14% As AI Optical Chip Stocks Rally
- 11/30 Yahoo Finance | Coherent Cascaded 40% Lower Over 6 Months: This Massive Bank Predicts 96% Gains From Here
- 11/30 Trefis | What Is Driving Coherent Stock?

#### Yahooファイナンス
検索語: `COHR`
- 12/3 Insider Monkey | Short Sellers Doubt Coherent’s (COHR) Spending Spree. Will AI Optics Demand Pay Off?
- 12/3 TIKR | Roth MKM’s $200 Target Says Credo’s Selloff Went Too Far
- 12/4 24/7 Wall St. | Fear of Missing Out Is Building Around POET Technologies

### ORCL（Oracle Corporation、AIプラットフォーム・クラウド、前日比 -9.4%、1週 -9.0%、時間外 -1.2%）

#### Googleニュース
検索語: `Oracle stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- （取得できなかった）

#### Yahooファイナンス
検索語: `ORCL`
- 12/5 24/7 Wall St. | ‘One of the Worst Decisions in Business History,’ Says ‘Big Short’ Investor Steve Eisman of What Oracle’s Bet on OpenAI Could Prove to Be. The Stock Just Closed Below $100 for the First Time Since 2023
- 12/5 Simply Wall St. | 3 Large Cap Growth Stocks for a Fed Pivot Watchlist
- 12/5 Simply Wall St. | Bank of America Stock And 2 Other Undervalued Stocks

### MPWR（Monolithic Power Systems, Inc.、半導体、前日比 -8.1%、1週 +5.9%、時間外 -1.4%）

#### Googleニュース
検索語: `Monolithic Power Systems stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- （取得できなかった）

#### Yahooファイナンス
検索語: `MPWR`
- 12/1 Trefis | Is Monolithic Power Stock Too Dependent On One Big Bet?
- 12/2 TIKR | Navitas Soars 28% in a Week With Chip Stocks, but It’s Still Down 76% From Its June High
- 12/2 Zacks | Why Is ON Semiconductor Corp. (ON) Down 0.3% Since Last Earnings Report?

## 4. 引けまでに大きく上げた銘柄（2026-11-28〜2026-12-04 の見出し）

### FFIV（F5, Inc.、光・通信・ネットワーク、前日比 +1.0%、1週 +22.6%、時間外 -0.1%）

#### Googleニュース
検索語: `F5 stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- （取得できなかった）

#### Yahooファイナンス
検索語: `FFIV`
- 12/4 MT Newswires | F5 to Acquire AI Agent Security Firm Zenity for $700 Million
- 12/4 Trefis | What Does F5 Stock's Gain Rest On?
- 12/4 Trefis | Why Is F5 (FFIV) Stock Going Up?

### AKAM（Akamai Technologies, Inc.、光・通信・ネットワーク、前日比 +7.3%、1週 +20.1%、時間外 -1.7%）

#### Googleニュース
検索語: `Akamai stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- （取得できなかった）

#### Yahooファイナンス
検索語: `AKAM`
- 12/4 Barrons.com | Akamai’s Anthropic Deal Made It an AI Stock, Encryption Panic Made It a Buy
- 12/4 MT Newswires | Akamai Technologies Shares Rise After HSBC Upgrade
- 12/4 MT Newswires | HSBC Upgrades Akamai Technologies to Buy From Hold, Price Target is $163
