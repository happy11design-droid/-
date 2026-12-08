# テーマ監視 2026-12-08

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -32.4%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -32.4%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 2つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -47.7% | -0.2% | **売り** | 終値 89.6 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -23.8% | +0.0% | **売り** | 終値 418.96 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

- 並びは上の「買う順番」の表と同じ（RSの高い順。勝率の高い順ではない）。注文の値段・株数・逆指値は上の表を見る。勝率・1回平均は、そのルールの過去の成績（後知恵なしの監視銘柄・2015年〜の全部の合図）。
- 空き枠: 4（同時保有4銘柄まで。保有2、うちルールの売り2）。著者が【様子見】の候補を見送るかはユーザーが決める。

| 順 | 銘柄 | ルール | 過去の勝率 | 過去の1回平均 | RS | 時間外 | ルールの判定 | 著者の判定 |
|---|---|---|---|---|---|---|---|---|
| 1 | REGN | 順張り: 新高値（V2、担当: ミネルヴィニ） | 45% | +2.1% | 97 | +0.2% | 買い（翌日の寄り付き）（S2なら見送る形・記録だけ） | 【買い】（ミネルヴィニ） |
| 2 | CBOE | 順張り: 新高値（V2、担当: ミネルヴィニ） | 45% | +2.1% | 97 | +0.1% | 買い（翌日の寄り付き）（S2なら見送る形・記録だけ） | 【買い】（ミネルヴィニ） |
| 3 | ALAB（アステラ・ラボ） | 逆張り: 急落の底（担当: コナーズ） | 65% | +2.1% | 16 | +0.4% | 買い（指値 177.58、3取引日まで） | 【様子見】（コナーズ） |

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 判定不能（第2章）。30週線は横ばいだが株価との位置や先行局面、支持線割れが不明でステージ1と3を判別できない [1-3]。
2. **グループごとの局面** [3-5]:
- 半導体｜判定不能｜30週線横ばい・先行不明
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜下降30週線下
- AIサーバー・ストレージ・メモリ・端末｜判定不能｜30週線横ばい・先行不明
- 光・通信・ネットワーク｜ステージ4｜下降30週線下
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜下降30週線下
- AIプラットフォーム・クラウド｜ステージ4｜下降30週線下
- AIソフト・セキュリティ・ITサービス｜ステージ2｜上昇30週線上
3. **転換の兆し**: 4群の30週線下での下降は崩れの兆し（第3・7章）[6, 7]。RS弱化も弱気兆候（第1・4章）[8, 9]。50日線・20週線・警告・S2・ニュース件数はマニュアルに規定なし [10, 11]。
4. **テーマの外**: 判定不能（ヒートマップ省略でデータなし）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_コナーズ_prompt_1

## ALAB（ALAB）
1. **投資判断**: 【様子見】（200日線下）
2. **止める理由の確認**:
- 本が禁じる形・状況｜あり｜200日線下は買い禁止（第4章）[1, 2]
- 避けるべき時期（決算など）｜なし｜規定なし（63日後）[3]
- 悪材料｜なし｜規定なし（第2・3章）[4, 5]
3. **現状パターンと価格**:
- 現状パターン: A（条件成立）
- 本日の発注: 翌日の寄り付きで成行（見送り）
4. **注意点**: 200日線上まで買い不可[2]。

## 1_ボリンジャー_prompt_1

## AMD（AMD）
1. **投資判断**: 【保有継続】（早期手じまい理由なし）
2. **止める理由の確認**:
   - 本が禁じる形・状況｜なし｜上部バンド反転形に非該当（第13・17・20章）[1, 2]
   - 避けるべき時期（決算など）｜なし｜マニュアルに規定なし（2027-02-02）[3]
   - 悪材料｜なし｜マニュアルに規定なし（12/4報道）[3]
3. **現状パターンと価格**:
   - 売りの予約注文: なし
4. **注意点**: 11月に既存ルールの手じまい条件が成立済み。

## 1_ミネルヴィニ_prompt_1

## REGN
1. **投資判断**: 【買い】（第2ステージ・許容内[1, 2]）
2. **止める理由の確認**:
   - 本が禁じる形・状況｜なし｜3%超追随等に非該当[1-3]
   - 避けるべき時期（決算など）｜なし｜51日後(第7章[4])
   - 悪材料｜判定不能｜ニュース省略
3. **現状パターンと価格**:
   - 現状パターン: A（2年高値上抜け）
   - 本日の発注: 翌日の寄り付きで成行
4. **注意点**: 損切り15%は本の上限10%(第13章[5])超。ニュース要確認。

## 1_ミネルヴィニ_prompt_2

## CBOE（CBOE）
1. **投資判断**: 【買い】（高値更新[1]）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜ピボット+1.3%（5・10章[1, 2]）
- 避けるべき時期（決算など）｜なし｜59日後・規定なし[3]
- 悪材料｜判定不能｜ニュース省略[4]
3. **現状パターンと価格**:
- 現状パターン: A（最高値更新）
- 本日の発注: 翌日の寄り付きで成行
4. **注意点**: 383.80の+3%超は追随禁止[5]。本の損切り上限10%[6]。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | -9.0% | -1.7% | -14.2% | 5位 | 6% | 横ばい（-19.8%、+0.9%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | -8.3% | -4.8% | -23.0% | 6位 | 0% | 下落（-20.8%、-1.5%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | -3.1% | +4.2% | -36.0% | 7位 | 22% | 横ばい（-15.6%、+2.8%） |
| 光・通信・ネットワーク | 9 | -1.1% | +13.4% | +0.4% | 2位 | 56% | 下落（-6.9%、-0.8%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | -4.7% | +1.2% | -7.8% | 4位 | 11% | 下落（-10.9%、-1.4%） |
| AIプラットフォーム・クラウド | 11 | -1.2% | +0.1% | -0.8% | 3位 | 45% | 下落（-7.0%、-0.5%） |
| AIソフト・セキュリティ・ITサービス | 14 | +3.4% | +1.3% | +16.2% | 1位 | 36% | 上昇（+6.3%、+3.2%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **横ばい**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 724.36、100日線 756.23、20日前の線 758.47。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 8933.82、直近60取引日の最高値 13217.82 から -32.4%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-11-24〜2026-12-08）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 67件 | 19件 | 5.4 | 30件（1.9） | **悪いニュースが続いている** |
| AIサーバー・ストレージ・メモリ・端末（9） | 12件 | 11件 | 2.6 | 25件（2.8） | **良いニュースが多い** |
| AIプラットフォーム・クラウド（11） | 13件 | 4件 | 1.5 | 2件（0.2） |  |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 24件 | 1件 | 1.3 | 4件（0.2） |  |
| 光・通信・ネットワーク（9） | 6件 | 2件 | 0.9 | 4件（0.4） |  |
| AIソフト・セキュリティ・ITサービス（14） | 7件 | 4件 | 0.8 | 8件（0.6） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 4件 | 1件 | 0.6 | 9件（1.0） |  |

印のグループ（半導体）の最近の見出し: 2026-12-08 S&P rating agency warns of Nvidia downgrade — CNBC（UA.NEWS）／2026-12-08 Micron Price Target Cut to $1,000 by Stifel（TradingView）／2026-12-08 Broadcom Price Target Cut to $425 From $545 Amid AI Funding Concerns（TradingView）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-08 Apple Hospitality REIT, Inc. Stock 12‑Month Price Target Raised to $19.61, Implies 3% Downside（TradingView）／2026-12-08 Apple Hospitality REIT upgraded by BofA Securities with a new price target（Quantisnow）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -32.4%（−15%以下が条件）、●A 前の1年の上げ +83.7%（+80%以上）、・B 雇用の伸び 111千人/月（2026-10まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝2つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -7.2%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 23%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | +2.4% | +11.0% | +34.1% | -7.8% | -28.8% |
| 2 | Lodging | +1.1% | +3.1% | +24.9% | +10.4% | +37.4% |
| 3 | Consulting Services | +7.0% | +5.5% | +21.0% | +20.1% | -0.7% |
| 4 | Discount Stores | -0.1% | +2.7% | +20.0% | +10.9% | +16.4% |
| 5 | Beverages - Wineries & Distilleries | +4.4% | +3.1% | +19.5% | +5.4% | -3.9% |
| 6 | Broadcasting | -1.3% | +13.7% | +19.1% | +14.8% | +0.5% |
| 7 | REIT - Hotel & Motel | +2.3% | +6.4% | +18.9% | +15.9% | +58.4% |
| 8 | Household & Personal Products | +2.5% | +4.7% | +17.6% | +18.1% | +17.9% |
| 9 | Furnishings, Fixtures & Appliances | +2.6% | +5.5% | +17.2% | +30.3% | +21.4% |
| 10 | Information Technology Services | +8.6% | +5.7% | +16.6% | +9.2% | -13.8% |
| 11 | Insurance Brokers | +1.7% | +3.8% | +16.3% | +24.5% | +9.8% |
| 12 | Diagnostics & Research | +3.7% | +2.7% | +15.9% | +36.0% | +21.0% |
| 13 | Medical Distribution | +3.6% | +2.9% | +15.9% | +31.6% | +25.1% |
| 14 | Drug Manufacturers - General | +2.4% | +1.6% | +13.4% | +18.7% | +28.3% |
| 15 | Home Improvement Retail | -2.2% | +1.6% | +13.0% | +7.6% | -3.6% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 140位、Semiconductor Equipment & Materials 138位、Computer Hardware 142位、Communication Equipment 95位、Electronic Components 128位、Software - Infrastructure 80位、Software - Application 69位、Internet Content & Information 113位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| APP | AIプラットフォーム・クラウド | +11.4% | 2.1倍 | 433.38 | 上 | 45 | 上げ |
| FTNT | AIソフト・セキュリティ・ITサービス | +9.6% | 1.9倍 | 184.55 | 上 | 98 | 上げ |
| DDOG | AIソフト・セキュリティ・ITサービス | +8.2% | 1.7倍 | 188.88 | 下 | 50 | 下げ |
| HPE | AIサーバー・ストレージ・メモリ・端末 | +7.3% | 1.0倍 | 47.18 | 下 | 96 | 下げ |
| IBM | AIプラットフォーム・クラウド | +6.8% | 1.8倍 | 286.19 | 上 | 65 | 上げ |
| AKAM | 光・通信・ネットワーク | +6.0% | 1.7倍 | 113.62 | 上 | 52 | 上げ |
| CDNS | 半導体製造装置・材料・設計ソフト・計測 | +5.8% | 1.2倍 | 307.00 | 下 | 30 | 下げ |
| CSCO | 光・通信・ネットワーク | +5.8% | 1.7倍 | 117.01 | 上 | 84 | 上げ |
| FFIV | 光・通信・ネットワーク | +4.2% | 2.2倍 | 412.53 | 上 | 84 | 上げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

| 銘柄 | 種類 | 前日比 | 出来高（50日平均の倍） | RS | 終値 |
|---|---|---|---|---|---|
| REGN | 1年の高値更新 | +2.4% | 1.3倍 | 97 | 1060.48 |
| CBOE | 1年の高値更新 | +1.4% | 1.0倍 | 97 | 388.74 |
| PTC | 1年の高値更新 | +0.4% | 0.2倍 | 96 | 196.90 |
| ADP | 1年の高値更新 | +0.4% | 0.6倍 | 94 | 321.71 |
| DGX | 1年の高値更新 | +0.4% | 1.0倍 | 93 | 271.62 |

- ほかに4銘柄: MAR（1年の高値更新、RS 93）、DIS（1年の高値更新、RS 92）、V（1年の高値更新、RS 91）、NDAQ（1年の高値更新、RS 91）

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 89.60 | -47.7% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 418.96 | -23.8% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 574.83（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-07の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

パターン: A＝最新の足で採用ルールの条件が成立（押し目・ミネルヴィニ・新高値V2は翌日の寄り付きで成行、急落の底は合図の日の終値の2%下に指値で3取引日待つ。2026-11-03 ユーザー採用）。条件の成立が目前の銘柄（B）は、予約の注文をやめたので節6-3に参考として出す（2026-10-25 ユーザー決定）。

| 銘柄 | グループ | パターン | 種類 | ルールの過去の成績 | 終値 | 前日比 | RS | 50日線の傾き | 局面 | 当てはまった条件 | 次回決算予定日 | 注文の目安 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ALAB | 半導体 | A | 逆張り: 急落の底（担当: コナーズ） | 2位（勝率65%・1回平均+2.1%） | 181.20 | -2.9% | 16 | -13.1% | 下落相場 | 直前5日の最高値（終値）から-19.9%下落（−15%以上）、RSI(2)=9.2（≦10）、急落の前は50日線＞200日線。市場全体の局面: S&P500 横ばい／NASDAQ100 横ばい | 2027-02-09（63日後） | 指値買い 177.58（合図の日 2026-12-08 の終値 181.20 の2%下。今日から3取引日。届かなければ見送り、途中で終値が5日線を上回ったら取り消す）。損切り: 約定した値段の15%下。手じまい: 終値が5日線（今日 198.86）を上回った翌日の寄り付き（コナーズ）。**株数の目安: 13株**（2,384ドル÷177.58。注文の価格）、購入金額 約2,309ドル |
| REGN | テーマの外（Biotechnology） | A | 順張り: 新高値（V2、担当: ミネルヴィニ） | 1位（勝率45%・1回平均+2.1%） | 1060.48 | +2.4% | 97 | +8.6% | 上昇相場 | テーマの外の強い銘柄のRS上位10以内（5位）、トレンドテンプレート8条件、RS 97（≧90）、終値が直前20日の最高値（終値）1035.23を上回る、上げ下げの出来高比（50日）1.79（≧1.3）、終値が直前2年の最高値1037.96以上（上値のレジスタンスなし） | 2027-01-28（51日後） | 翌日の寄り付きで買い。損切り: 買値の15%下。手じまい: 引けで50日線を割った翌日の寄り付き。**株数の目安: 2株**（2,384ドル÷1060.48。今日の終値。寄り付きの値段で変わる）、購入金額 約2,121ドル |
| CBOE | テーマの外（Financial Data & Stock Exchanges） | A | 順張り: 新高値（V2、担当: ミネルヴィニ） | 1位（勝率45%・1回平均+2.1%） | 388.74 | +1.4% | 97 | +11.5% | 上昇相場 | テーマの外の強い銘柄のRS上位10以内（7位）、トレンドテンプレート8条件、RS 97（≧90）、終値が直前20日の最高値（終値）383.52を上回る、上げ下げの出来高比（50日）2.22（≧1.3）、終値が直前2年の最高値383.80以上（上値のレジスタンスなし） | 2027-02-05（59日後） | 翌日の寄り付きで買い。損切り: 買値の15%下。手じまい: 引けで50日線を割った翌日の寄り付き。**株数の目安: 6株**（2,384ドル÷388.74。今日の終値。寄り付きの値段で変わる）、購入金額 約2,332ドル |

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
| AAPL | AIサーバー・ストレージ・メモリ・端末 | ミネルヴィニ（ピボットの手前） | 354.05 | +1.3% | 82 | ピボット（ベースの高値、2026-11-13）360.83まで1.9%、ベース16日・調整幅6% | 360.83（この値を上回って引け、ほかの条件もそろうと翌朝の買いの候補（A）。目安） |
| TSLA | AIプラットフォーム・クラウド | ボリンジャー メソッドIII（%bが0.05未満に近い） | 364.70 | -0.9% | 20 | %b=0.192（0.05まであと少し）、21日II%=+0.217（>0） | 352.96（この値より下で引けると翌朝の買いの候補（A）。目安） |
| ON | 半導体 | ボリンジャー メソッドIII（%bが0.05未満に近い） | 62.22 | -2.7% | 18 | %b=0.158（0.05まであと少し）、21日II%=+0.074（>0） | 60.56（この値より下で引けると翌朝の買いの候補（A）。目安） |


# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-08の引け時点）。出典は headlines.md の見出し（媒体・日付）と WebSearch。見出しから先は本文を読んでおらず、取得不可の項目は明記

## テーマ全体の下げの原因
確認方法: headlines.md の1節（市場全体・半導体・信用・ショック）と3節の見出し、WebSearch 3回（NVIDIA格付け／Broadcom目標株価／SNPS）。
- きっかけ候補（見出しと検索）: 12/3〜12/4 OpenAIのQ4目標未達報道で半導体装置・AI株が下落（TIKR 12/4「Applied Materials -6%, Lam -7%」、Benzinga 12/4）。同時期に Hunterbrook の空売りレポートでARM下落（Crypto Briefing 12/4）。
- 信用: S&PがNVIDIAのAA格付けをCreditWatch negativeに（2026-11-25、ガバナンス理由。一段階の引き下げを想定、審査は最大90日。Moody'sはAa1据え置き、CDSはほぼ不変。thenextweb等）。CNBC 12/8 見出し「S&P rating agency warns of Nvidia downgrade」。
- アナリスト: Broadcom目標株価引き下げ $545→$425（TradingView 12/8、見出しに「AI Funding Concerns」）、Micron目標を Stifel が引き下げ（TradingView 12/8）。Bloomberg 12/8「BofA's Raedler: market starting to sense AI boom's peak」。
- 12/8は反発日: ロイター 12/8「米国株式市場＝反発、ハイテク株に買い FOMC待ち」、NASDAQ反発・Microsoft +4%（Motley Fool 12/8）。FOMC決定とNVIDIAの10-Q提出期限が控える（IBD 12/8）。
- 「〇〇ショック」の呼び名: 見出しでは見つからなかった。ハイイールド債・VIXの数値は取得不可。

## 引け後・時間外の材料
- SNPS: 時間外 +6.5%（447.39）。決算でEPS予想を上回った（IBD 12/8「Synopsys Stock Jumps As Electronic Design Firm Trounces Estimates」、TradingView 12/8 Stocks to watch after hours）。数値・ガイダンスの本文は取得不可。
- SMCI: 時間外 +3.7%。原因の見出しは見つからなかった。
- 保有・候補（SNDK -0.2%、AMD +0.0%、ALAB +0.4%、REGN +0.2%、CBOE +0.1%）は±5%未満。

## SNDK（保有）
- 12/4〜12/7 NAND価格が6か月以内にピークとBernstein警告で11.35%下落（GuruFocus 12/8）。12/7 Benzinga「12%下落」。
- 12/8 Barron's「Micron Looks 'Eerily' Like Apple…」。
- 悪材料: あり（Bernsteinの価格ピーク警告、2日で約15%下落＝24/7 Wall St. 12/8）。

## AMD（保有）
- 12/4 OpenAIのQ4目標未達でAMD下落（Benzinga 12/4、Yahoo Finance 12/4）。12/7 下落（Nasdaq）。
- 12/8 役員人事・経営体制の移行を発表（GlobeNewswire）。Robotec.ai買収（Techzine 12/8）。
- 悪材料: あり（OpenAI関連の需要懸念）。

## ALAB（候補）
- 12/2 MarvellのCEOが「UALinkスイッチの市場はもうない」と発言し約10%下落（24/7 Wall St.、Investing.com、Stocks Down Under 12/2）。
- 12/4 指数ファンドのフロー注目（Simply Wall St.）。
- 次回決算: 2027-02-09（scan.md）。公式発表の確認は取得不可。悪材料: あり（上記の競合発言）。

## REGN（監視外・1年高値）
- 12/2 上昇（Investing.com）、12/5 11月のヘルスケアの上昇銘柄（Seeking Alpha）。12/8の高値更新の原因ニュースは取得不可。
- 決算（ミネルヴィニ枠）: 検索では確認できず。悪材料: 確認できず。

## CBOE（監視外・1年高値）
- 11月に+14%（Seeking Alpha 12/6）。11月の取引高が増加（MT Newswires 12/3）。取締役2名選任（PR Newswire 12/3）。高値更新の直接の原因は取得不可。悪材料: 確認できず。

## PTC / ADP / DGX（監視外・1年高値）
- 見出し・検索とも該当なし。原因・業種ニュースは取得不可（DGXは11/24時点でS&P500の52週高値リストに入っていた。Trefis）。

## 急騰銘柄（12/8）
- APP +11.4%: 12/7 Investing.com「Why is Applovin stock climbing today?」。12/8 Stifelが大手ネット株15銘柄でAPPなど4銘柄を推奨（Investing.com 12/8）。12/3はソフト株売りで下落（StreetInsider）。
- FTNT +9.6%: 12/8 Bloomberg「Cybersecurity Stocks Are AI Winners as Hacks Expose Safety Risks」。12/3〜12/7に2日で約20%上昇（Trefis 12/7）。
- DDOG +8.2%、AKAM +6.0%、FFIV +4.2%、CSCO +5.8%: 同じセキュリティ・ソフト株の上げ（CNBC 12/5「Cybersecurity stocks surge」、Trefis 12/4：AI時代の暗号の弱体化への警告で上昇）。FFIVは12/4 Zenity買収計画を発表。DDOG・AKAM・CSCOの12/8個別の原因は取得不可。
- HPE +7.3%、IBM +6.8%、CDNS +5.8%: 12/8の個別の原因は取得不可。見出しは市場全体のハイテク反発のみ（ロイター12/8）。

## テーマ全体のニュース
- Tesla・SpaceXの合併協議が打ち切り（AI Insider、CNBC 12/8）。
- Nvidia 10-Q提出期限とFOMC（利上げの可能性、IBD 12/8）。
- Broadcom決算は12/9（TIKR）。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: 半導体（-9.0%）、半導体製造装置・材料・設計ソフト・計測（-8.3%）
- 1週で+5%以上のグループ: なし

## 0. 時間外（引け後）の値動き（2026-12-08 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| SNPS | 監視 | 420.24 | 447.39（17:17 ET） | **+6.5%** |
| SMCI | 監視 | 22.33 | 23.15（17:17 ET） | +3.7% |
| ALAB | 候補 | 181.20 | 181.94（17:17 ET） | +0.4% |
| SNDK | 保有 | 89.71 | 89.48（17:18 ET） | -0.2% |
| REGN | 候補 | 1059.00 | 1061.40（16:43 ET） | +0.2% |
| CBOE | 候補 | 388.49 | 388.74（16:15 ET） | +0.1% |
| AMD | 保有 | 418.90 | 419.07（17:17 ET） | +0.0% |

## 1. 市場全体（2026-12-08）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/8 Yahoo Finance | Stock Market News for Dec 8, 2026
- 12/8 Center for Economic and Policy Research | The Stock Market is Not the Economy, but it Does Fit in With the Economy
- 12/8 Benzinga | Stock Market Today: Dow, S&P 500, Nasdaq 100 Futures Rise as Iran Signals Hormuz Offer, Bessent Flags Zer
- 12/8 Yahoo! Finance Canada | Technology stocks rebound, pushing the S&P 500, Dow and Nasdaq higher
- 12/8 24/7 Wall St. | S&P 500 Today: What Investors Need to Know Before the Stock Market Opens

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/8 Eurasia Business News | Stock Market Today, December 8, 2026: U.S. Stocks Edge Higher Before the Fed as Tesla’s Slide Deepens, Oil price at $82
- 12/8 The Motley Fool | Stock Market Today, Dec. 8: Nasdaq Rebounds as Microsoft Surges 4% and AI Stocks Find Their Footing
- 12/8 Yahoo Finance | How 23-hour stock trading works, and what Wall Street is learning from the rollout
- 12/8 Yahoo Finance | Stock Market Today: Dow, S&P 500, and Nasdaq in Focus at the Opening Bell
- 12/8 Investor's Business Daily | Dow Jones Futures Rise After Nasdaq Nears Bearish Signal; Tesla, Nvidia, Anthropic, CrowdStrike Lead Big Losers

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/8 Reuters | 米国株式市場＝反発、ハイテク株に買い ＦＯＭＣ決定待ち
- 12/8 Yahoo!ニュース | 米国株式市場＝反発、ハイテク株に買い ＦＯＭＣ決定待ち（ロイター）
- 12/8 沖縄タイムス社 | ＮＹ株反発、３１８ドル高 割安感出た銘柄に買い
- 12/8 時事通信ニュース | ＮＹ株、４日ぶり反発＝ハイテク株に買い

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/8 TradingView | Wall Street Highlights 3 Chip Stocks Despite AI Fears
- 12/8 Coinpaper | AI Chip Stocks: Nvidia, AMD and Broadcom Attempt Recovery After Selloff
- 12/8 InsuranceNewsNet | Stock Market Today: Dow, S&P 500, Nasdaq Futures Climb as Chip Stocks Claw Back Losses
- 12/8 The Motley Fool | Semiconductor Stocks Have Bottomed Out, and This Is the 1 to Buy Heading Into 2027, According to Select Wall Street Analysts (Hint: Not Nvidia)
- 12/8 Moomoo | European Chip Stocks Rise After Monday Selloff as AI Sentiment Improves -- Market Talk

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/8 CNBC | Nvidia's credit rating could be next casualty of Jensen Huang scandal
- 12/8 BigGo Finance | Whirlpool Shares Hit 17-Year Low, Bonds Trade at Junk Levels: The Fall of an Appliance Icon
- 12/8 TradingKey | TSMC Deep Dive: As AI-Bubble Talk Spreads, the Market Misreads the Shovel Seller
- 12/8 Bloomberg.com | BofA’s Raedler Says Market Is Starting to Sense AI Boom’s Peak
- 12/8 La Financière de l'Echiquier | Investors, listen to the credit market

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/8 四季報オンライン | 二極化するアメリカ経済､勝ち残るのは｢ファンを持つ企業｣だ
- 12/8 四季報オンライン | 2027年の未年は相場格言通り｢辛抱の年｣となってしまうのか
- 12/8 BigGo ファイナンス | 中租、AIインフラに進出 タイで200ヘクタールの算力園区、台湾では中古GPUファイナンスリースを展開

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/8 WSJ | Nvidia Shares Rise as Investors Embrace Extended Trading
- 12/8 TradingView | Stocks to watch after hours: WOOF, LULU, AVAV, and SNPS
- 12/8 STL.News | Stock Market Today Update – December 8, 2026, 4:30 PM ET
- 12/8 24/7 Wall St. | Toll Brothers Stock Tanks Nearly 10% as It Sees Up to 19% Fewer Home Sales Next Year
- 12/8 BigGo Finance | Cogent Bio's Rare Blood Disorder Drug Hits FDA Safety Hurdle, Shares Plunge 31% After Hours
- 12/8 kalkine.ca | Why Are Life Time Group (NYSE:LTH) Shares Dipping 3.8% After Hours Following a 406.7 Million Dollar Equity Raise, and How Should Readers Interpret It?
- 12/8 24/7 Wall St. | Cogent Biosciences Stock Crashes 31% After the FDA Flags Liver-Injury Risk
- 12/8 AskTraders.com | GameStop Posts Record $163.7m Operating Profit, Shares Fall 6.4% After Hours

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/8 株探 | トール・ブラザーズ、決算受け時間外で６％安＝米国株個別
- 12/8 Yahoo!ファイナンス | トール・ブラザーズ、決算受け時間外で６％安＝米国株個別(株探ニュース)
- 12/8 BigGo ファイナンス | 米国ソー・インダストリーズ、第1四半期が予想未達で株価下落 FY27見通しもウォール街予想を下回る
- 12/8 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | オートゾーン株、第1四半期決算がコンセンサスを上回り時間外取引で上昇
- 12/8 BigGo ファイナンス | エヌビディア決算報告期限迫る、FRB決定も間近 米株は下げ止まりも台湾指数先物ナイトセッションは下落に転じる
- 12/8 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | SailPoint株が急騰、好決算と目標株価引き上げが追い風に
- 12/8 株探 | ＡＴ＆Ｔ、時間外で下落＝米国株個別
- 12/8 BigGo ファイナンス | SailPoint、前四半期売上高が予想超過、AIがARRの前倒し達成を牽引、時間外株価は上昇

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/8 Techzine Global | AMD follows in Nvidia’s footsteps with Robotec.ai acquisition
- 12/8 PYMNTS.com | Synchrony Agrees to Acquire Wayfair’s Card Portfolio
- 12/8 CNBC | Morning Call Sheet: AI spending, Tesla-SpaceX merger fallout and Fed outlook
- 12/8 Unite.AI | Brex to Acquire Logic to Build Auditable AI Agents for Finance
- 12/8 Curzio Research | Why Musk’s $3.7 trillion merger fell apart
- 12/8 Crypto Briefing | TTM Technologies stock lags as acquisition debt offsets AI and defense demand
- 12/8 https://marketingreport.one/ | Stagwell to acquire Future B2B in $74 million deal
- 12/8 AI Insider | Tesla and SpaceX Call Off Merger Talks over Valuation Disagreements

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-12-02〜2026-12-08 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 -1.4%、1週 -4.5%、時間外 -0.2%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/2 Yahoo Finance | Why Sandisk Stock Is Down Today
- 12/3 Investing.com | Why is SanDisk stock surging today?
- 12/7 Benzinga | SanDisk Stock Drops 12% Today — And Why Some Strategists See 25% Rebound

#### Yahooファイナンス
検索語: `SNDK`
- 12/8 24/7 Wall St. | A 65-Year-Old Who Bought 1,000 SanDisk Shares at $29 a Year Ago Watched a Two-Day Selloff Sink It 15%. Here’s What’s Left of His $74,000 Gain
- 12/8 Barrons.com | Micron Looks ‘Eerily’ Like Apple Before Its Stock Buybacks
- 12/8 GuruFocus.com | SanDisk Stocks Sink 11.35% as Bernstein Warns NAND Prices Peak Within Six Months

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 -2.3%、1週 -9.6%、時間外 +0.0%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Yahoo Finance | Why Advanced Micro Devices Stock Is Down Today
- 12/4 Benzinga | AMD Stock Sinks as OpenAI Misses Q4 Targets
- 12/7 Nasdaq | Why Advanced Micro Devices Stock Was Falling Today

#### Yahooファイナンス
検索語: `AMD`
- 12/8 GlobeNewswire | AMD Announces Executive Appointments and Leadership Transitions to Support Next Phase of Growth
- 12/8 GuruFocus.com | Cathie Wood Just Bought $7.9 Million of This Red-Hot Chip Stock

### ALAB（Astera Labs, Inc.、候補、半導体、前日比 -2.9%、1週 -19.9%、時間外 +0.4%）

#### Googleニュース
検索語: `Astera Labs stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/2 24/7 Wall St. | Astera Labs Stock Sinks After Marvell's CEO Says There's "No Longer a Market" for UALink Switches
- 12/2 Investing.com | Why is Astera Labs stock sliding today?
- 12/2 Stocks Down Under | Astera Labs (NASDAQ:ALAB) Stock Slides 10% as Marvell Flags Shift to Ethernet
- 12/3 Yahoo Finance | Astera Labs’ 2027 Setup: Why a $1B Profit Projection Could Send This $208 Stock Past $325

#### Yahooファイナンス
検索語: `ALAB`
- 12/4 Simply Wall St. | 3 AI Infrastructure Stocks Investors Are Watching Beyond Nvidia Stock
- 12/4 Simply Wall St. | Why Is Astera Labs (ALAB) Being Watched For Index Fund Flows?
- 12/4 TIKR | Strategy Sinks 9% as Bitcoin Hits 28-Month Low on Quantum Fears: Saylor Says There’s “No Credible Quantum Computer”

### REGN（Regeneron Pharmaceuticals, Inc.、候補、時間外 +0.2%）

#### Googleニュース
検索語: `Regeneron Pharmaceuticals stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/2 Investing.com | Why is Regeneron Pharmaceuticals stock rallying today?
- 12/2 MarketWatch | Regeneron Pharmaceuticals Inc. stock underperforms Wednesday when compared to competitors despite daily gains
- 12/4 FXEmpire | Regeneron Pharmaceuticals Rises on Strong Q3 Earnings and Institutional Buying
- 12/5 Seeking Alpha | Healthcare sector holds up better than S&P 500 in November; IDEXX, Regeneron lead gains

#### Yahooファイナンス
検索語: `REGN`
- 12/4 Investing.com | Alvotech stock jumps after FDA approves JYELEI as interchangeable biosimilar
- 12/4 MT Newswires | Sector Update: Healthcare

### CBOE（Cboe Global Markets, Inc.、候補、時間外 +0.1%）

#### Googleニュース
検索語: `Cboe Global Markets stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/3 Briefs Finance | Cboe Posts November Trading Volumes, with Footnotes Investors Should Not Skip
- 12/3 Yahoo Finance | What is the VIX? The fear index explained.
- 12/6 Seeking Alpha | From CBOE's 14% rally to COIN's 35% rout: November's financial gainers and detractors (XLF:NYSEARCA)
- 12/7 Reuters | Wall Street extends the trading day, faces test of overnight liquidity

#### Yahooファイナンス
検索語: `CBOE`
- 12/3 MT Newswires | Cboe Global Markets Reports Higher November Trading Volume
- 12/3 PR Newswire | Cboe Global Markets Announces Election of Japan Mehta and Thomas Stoddard to Board of Directors
- 12/4 MT Newswires | Sector Update: Financial

### SNPS（Synopsys, Inc.、半導体製造装置・材料・設計ソフト・計測、前日比 +5.0%、1週 -3.7%、時間外 +6.5%）

#### Googleニュース
検索語: `Synopsys stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Barchart.com | Is Synopsys Stock Underperforming the Dow?
- 12/4 Nasdaq | SNPS to Report Q4 Earnings: Should You Buy, Sell or Hold the Stock?
- 12/8 Investor's Business Daily | Synopsys Stock Jumps As Electronic Design Firm Trounces Estimates
- 12/8 Yahoo Finance Australia | Synopsys, Inc. (SNPS) latest stock news and headlines

#### Yahooファイナンス
検索語: `SNPS`
- 12/7 Investing.com | Key earnings reports to watch this week: Broadcom, Adobe and more
- 12/7 MT Newswires | S&P 500 Third-Quarter Earnings Growth Holds Above Forecasts, Oppenheimer Says

## 3. 引けまでに大きく下げた銘柄（2026-12-02〜2026-12-08 の見出し）

### NVDA（NVIDIA Corporation、半導体、前日比 -0.8%、1週 -17.0%、時間外 +0.7%）

#### Googleニュース
検索語: `NVIDIA stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Yahoo Finance | Nvidia stock drops amid renewed AI trade jitters
- 12/5 CNBC | Cybersecurity stocks surge, Nvidia sinks, and Salesforce fails to impress
- 12/7 Nasdaq | Nvidia Stock Falls Below $140: Is Now the Time to Buy?
- 12/7 Barron's | Nvidia Stock Falls as Jensen Huang’s Return Is Proving Costly

#### Yahooファイナンス
検索語: `NVDA`
- 12/8 Investor's Business Daily | Dow Jones Futures: Stocks Bounce But Watch These Levels With Fed Rate Hike, Nvidia 10-Q Ahead
- 12/8 MT Newswires | Update: US Equity Indexes Rise as Tech Shares Jump Ahead of Nvidia's Quarterly Filing Deadline
- 12/8 Moby | G-III Apparel Group, Ltd. Q3 2027 Earnings Call Summary

### ARM（Arm Holdings plc、半導体、前日比 -0.3%、1週 -14.5%、時間外 -0.1%）

#### Googleニュース
検索語: `Arm stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Yahoo Finance | Why Arm Holdings Stock Was Falling Today
- 12/4 Benzinga | Why Is Arm Stock Sinking Friday?
- 12/4 Crypto Briefing | Arm Holdings stock falls amid Hunterbrook short report
- 12/7 24/7 Wall St. | Arm Stock Is Down 64% From Its High. Is It Time to Buy the Dip?

#### Yahooファイナンス
検索語: `ARM`
- 12/6 Insider Monkey | Arm Holdings’ New AI Chip Brings a Margin Test for Jim Cramer’s Pick
- 12/7 24/7 Wall St. | Arm Stock Could Have Another Big Year After 5 Straight Quarters of 20%+ Growth

### TER（Teradyne, Inc.、半導体製造装置・材料・設計ソフト・計測、前日比 -0.2%、1週 -11.0%、時間外 +0.9%）

#### Googleニュース
検索語: `Teradyne stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/2 MarketWatch | Teradyne Inc. stock underperforms Wednesday when compared to competitors
- 12/4 Nasdaq | Teradyne is Overvalued at 21.34X P/E: Should You Still Buy the Stock?
- 12/7 Yahoo Finance | 3 Reasons Why Growth Investors Shouldn't Overlook Teradyne (TER)
- 12/7 Traders Union | Why is Teradyne stock down 5.7% today?

#### Yahooファイナンス
検索語: `TER`
- 12/3 Simply Wall St. | FormFactor (FORM) Stock May Be 15% Undervalued On Record Q3 Revenue
- 12/3 Simply Wall St. | Teradyne (TER) Sees AI Demand And Record Backlog, Is It Still A Bargain?
- 12/4 Simply Wall St. | 3 AI Stocks With Revenue Growth Over 14%

### LRCX（Lam Research Corporation、半導体製造装置・材料・設計ソフト・計測、前日比 -0.8%、1週 -8.6%、時間外 +0.2%）

#### Googleニュース
検索語: `Lam Research stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Investing.com | Why is Lam Research stock sliding today?
- 12/4 TIKR.com | Applied Materials Sinks 6%, Lam Research Down 7% as OpenAI Revenue Shortfall Hits Chip Stocks
- 12/4 StreetInsider | Lam Research stock drops on downgrade and AI revenue miss
- 12/4 Trefis | What Moved Lam Research Stock On Thursday?

#### Yahooファイナンス
検索語: `LRCX`
- 12/7 24/7 Wall St. | Memory Prices Could Fall in 2028, but These Two Chip Equipment Stocks Could Keep Growing
- 12/7 Simply Wall St. | Did China Demand Fears Just Shift Lam Research Stock's Investment Narrative?
- 12/8 GlobeNewswire | Semiconductor Parts Cleaning and PM Services Market Forecast to Grow from $4.07 Billion (2026) to $7.21 Billion by 2032, Profiling Applied Materials, Entegris, Lam Research & 18 Other Key Players

## 4. 引けまでに大きく上げた銘柄（2026-12-02〜2026-12-08 の見出し）

### APP（AppLovin Corporation、AIプラットフォーム・クラウド、前日比 +11.4%、1週 +1.3%、時間外 -0.5%）

#### Googleニュース
検索語: `AppLovin stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/3 StreetInsider | AppLovin stock drops amid software selloff
- 12/3 24/7 Wall St. | Most Investors Still Think AppLovin Only Runs Mobile Game Ads—Why I Can’t Stop Buying at $422
- 12/4 Yahoo Finance | AppLovin Corporation (APP) Is a Trending Stock: Facts to Know Before Betting on It
- 12/7 Investing.com | Why is Applovin stock climbing today?

#### Yahooファイナンス
検索語: `APP`
- 12/8 24/7 Wall St. | Meta Rules Social Ads, Yet AppLovin Beats It on Last-Click ROAS Becoming The Compelling Choice
- 12/8 Barrons.com | Meta and 3 More Internet Stocks Set to Win the Next Wave of AI
- 12/8 Investing.com | 15 internet stocks, $9T market cap: The 4 top picks Stifel says to buy now

### FTNT（Fortinet, Inc.、AIソフト・セキュリティ・ITサービス、前日比 +9.6%、1週 +26.8%、時間外 -0.4%）

#### Googleニュース
検索語: `Fortinet stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/3 Yahoo Finance | Why Is Fortinet Stock Surging Today?
- 12/4 Investing.com | Why is Fortinet stock slipping today?
- 12/4 Investor's Business Daily | Techs Tumble On OpenAI, Nvidia News; Jobs Report Stuns (Live)
- 12/7 Trefis | Why Did Fortinet Stock Jump About 20% in Two Days?

#### Yahooファイナンス
検索語: `FTNT`
- 12/7 Insider Monkey | Rubrik (RBRK) Shares Lose Momentum as Investors React
- 12/7 Investing.com | Cybersecurity vs quantum computing: which sector offers better value
- 12/8 Bloomberg | Cybersecurity Stocks Are AI Winners as Hacks Expose Safety Risks
