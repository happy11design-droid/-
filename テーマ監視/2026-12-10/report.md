# テーマ監視 2026-12-09

> 実行メモ: 著者への送信は文字数の上限（8,000字）のため、節2の「グループごとの悪いニュースの流れ」と説明の注記、各銘柄の空の決算表を省いて送った（本文のスキャンは全文）。SNDK（ルール外）は著者に送っていない。ニュース調査はWebSearchの要約のみで、記事本文は読めていない。


# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -30.2%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -30.2%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 2つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -45.5% | +0.7% | **売り** | 終値 93.42 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -20.4% | +0.2% | **売り** | 終値 437.85 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

- 並びは上の「買う順番」の表と同じ（RSの高い順。勝率の高い順ではない）。注文の値段・株数・逆指値は上の表を見る。勝率・1回平均は、そのルールの過去の成績（後知恵なしの監視銘柄・2015年〜の全部の合図）。
- 空き枠: 4（同時保有4銘柄まで。保有2、うちルールの売り2）。著者が【様子見】の候補を見送るかはユーザーが決める。

| 順 | 銘柄 | ルール | 過去の勝率 | 過去の1回平均 | RS | 時間外 | ルールの判定 | 著者の判定 |
|---|---|---|---|---|---|---|---|---|
| 1 | ALAB（アステラ・ラボ） | 逆張り: 急落の底（担当: コナーズ）（指値の2日目） | 65% | +2.1% | 18 | +2.2% | 買い（指値 177.58、3取引日まで） | 【様子見】（コナーズ） |

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 【ステージ3】（上昇後の30週線横ばいとRS弱化。第2・4章）[1-3]

2. **グループごとの局面**:
- 半導体｜ステージ3｜30週線横ばい・線下 [2, 3]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜30週線下降・線下 [3]
- AIサーバー・ストレージ・メモリ・端末｜ステージ3｜30週線横ばい・線下 [2, 3]
- 光・通信・ネットワーク｜ステージ4｜30週線下降・線下 [3]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜30週線下降・線下 [3]
- AIプラットフォーム・クラウド｜ステージ4｜30週線下降・線下 [3]
- AIソフト・セキュリティ・ITサービス｜ステージ2｜30週線上昇・線上 [3]

3. **転換の兆し**: テーマの30週線横ばい（第2章）[2]、RS低下（第7章）[4]、4グループの30週線下降（第3章）[5]が天井・崩れの基準に該当。50日線・割合26%の警告はマニュアルに規定なし [6, 7]。

4. **テーマの外**: 判定不能（ヒートマップ省略）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_コナーズ_prompt_1

## ALAB（ALAB）
1. **投資判断**: 【様子見】（200日線下 [1]）
2. **止める理由の確認**:
- 本が禁じる形・状況｜あり｜200日線下（第4章 [1]）
- 避けるべき時期（決算など）｜なし｜決算は規定なし（第14章 [2]）
- 悪材料｜判定不能｜ニュース省略（規定なし：第3章 [3]）
3. **現状パターンと価格**:
- 現状パターン: A（条件成立）
- 本日の発注: 翌日の寄り付きで成行
4. **注意点**: 200日線下のため発注見送り（第4章 [1]）。

## 1_ボリンジャー_prompt_1

## AMD
1. **投資判断**: 【保有継続】（早期手じまい理由なし）
2. **止める理由の確認**:
   - 本が禁じる形・状況｜なし｜第20章 [1]
   - 避けるべき時期（決算など）｜マニュアルに規定なし｜ルールブック [2]
   - 悪材料｜判定不能｜用語集（ニュース省略）[3]
3. **現状パターンと価格**:
   - 現状パターン: 保有中（バンド内）
   - 売りの予約注文: なし
4. **注意点**: ルール上の手じまい条件は既に成立済み。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | -1.5% | -3.8% | -12.2% | 5位 | 12% | 横ばい（-16.5%、+0.7%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | -1.6% | -7.3% | -18.8% | 6位 | 11% | 下落（-18.7%、-1.6%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | -0.9% | +2.2% | -30.0% | 7位 | 22% | 横ばい（-13.1%、+2.6%） |
| 光・通信・ネットワーク | 9 | -1.7% | +4.7% | +0.7% | 2位 | 56% | 下落（-5.7%、-0.8%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | -3.3% | -3.6% | -5.8% | 4位 | 16% | 下落（-9.2%、-1.5%） |
| AIプラットフォーム・クラウド | 11 | -2.2% | -3.5% | -4.0% | 3位 | 36% | 下落（-6.4%、-0.6%） |
| AIソフト・セキュリティ・ITサービス | 14 | +2.9% | -4.2% | +10.7% | 1位 | 43% | 上昇（+3.7%、+3.2%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **横ばい**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 724.75、100日線 756.07、20日前の線 758.52。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 9228.14、直近60取引日の最高値 13217.82 から -30.2%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-11-25〜2026-12-09）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 60件 | 24件 | 5.2 | 35件（2.2） | **悪いニュースが続いている** |
| AIサーバー・ストレージ・メモリ・端末（9） | 9件 | 14件 | 2.6 | 30件（3.3） | **良いニュースが多い** |
| AIプラットフォーム・クラウド（11） | 15件 | 6件 | 1.9 | 2件（0.2） |  |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 22件 | 1件 | 1.2 | 3件（0.2） |  |
| 光・通信・ネットワーク（9） | 6件 | 2件 | 0.9 | 4件（0.4） |  |
| AIソフト・セキュリティ・ITサービス（14） | 5件 | 4件 | 0.6 | 11件（0.8） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 4件 | 1件 | 0.6 | 9件（1.0） |  |

印のグループ（半導体）の最近の見出し: 2026-12-09 What Happens to NVIDIA (NASDAQ:NVDA) Buyback Plans If the Delayed 10-Q Misses Today's Cutoff?（kalkine.ca）／2026-12-09 What happens if Nvidia misses its SEC filing deadline?（Yahoo Finance）／2026-12-09 Samsung's reported 20% DRAM price hike lands as Bernstein's Micron downgrade rattles memory stocks（Startup Fortune）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-09 Tesla 2026 Holiday Update: Apple Music Upgrade and All New Features（iPhone in Canada）／2026-12-09 Apple iPhone Shipments Fall 1%, but Revenue Surges 17%（The Mac Observer）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -30.2%（−15%以下が条件）、●A 前の1年の上げ +83.8%（+80%以上）、・B 雇用の伸び 111千人/月（2026-10まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝2つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -5.5%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 26%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | +3.5% | +7.0% | +32.2% | -2.8% | -28.0% |
| 2 | Lodging | -0.0% | +1.7% | +24.6% | +11.0% | +37.9% |
| 3 | Furnishings, Fixtures & Appliances | -1.1% | +1.2% | +20.2% | +32.3% | +21.3% |
| 4 | Discount Stores | -0.6% | +1.7% | +19.8% | +9.1% | +17.5% |
| 5 | Consulting Services | +3.9% | +5.4% | +19.8% | +19.9% | -1.2% |
| 6 | Beverages - Wineries & Distilleries | +0.6% | +1.3% | +18.1% | +6.0% | -5.0% |
| 7 | Household & Personal Products | +0.7% | +2.4% | +17.7% | +16.6% | +21.1% |
| 8 | REIT - Hotel & Motel | +0.8% | +2.3% | +17.2% | +15.9% | +57.9% |
| 9 | Medical Distribution | +1.6% | +0.9% | +16.3% | +29.3% | +25.0% |
| 10 | Information Technology Services | +5.1% | +4.3% | +16.1% | +10.2% | -15.0% |
| 11 | Home Improvement Retail | -1.3% | -0.3% | +15.8% | +9.5% | -1.2% |
| 12 | Diagnostics & Research | -0.9% | -2.2% | +15.2% | +36.6% | +20.0% |
| 13 | Insurance Brokers | -1.0% | +2.8% | +14.7% | +21.3% | +9.4% |
| 14 | Rental & Leasing Services | +1.6% | +2.8% | +14.2% | +7.6% | +28.2% |
| 15 | Apparel Manufacturing | -4.0% | -4.2% | +13.8% | -1.5% | +3.1% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 141位、Semiconductor Equipment & Materials 139位、Computer Hardware 142位、Communication Equipment 83位、Electronic Components 125位、Software - Infrastructure 93位、Software - Application 76位、Internet Content & Information 116位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| MU | 半導体 | +11.1% | 1.5倍 | 739.08 | 下 | 97 | 下げ |
| SNPS | 半導体製造装置・材料・設計ソフト・計測 | +8.9% | 2.0倍 | 457.33 | 上 | 48 | 上昇相場 |
| NBIS | AIプラットフォーム・クラウド | +8.2% | 0.8倍 | 100.11 | 下 | 2 | 下落相場 |
| SMCI | AIサーバー・ストレージ・メモリ・端末 | +6.8% | 0.8倍 | 23.87 | 下 | 3 | 下落相場 |
| ALAB | 半導体 | +6.1% | 0.7倍 | 192.18 | 下 | 18 | 下落相場 |
| ADBE | AIソフト・セキュリティ・ITサービス | -5.7% | 3.0倍 | 208.10 | 下 | 5 | 下げ |
| WDC | AIサーバー・ストレージ・メモリ・端末 | +5.6% | 0.5倍 | 315.12 | 下 | 35 | 下落相場 |
| ARM | 半導体 | +5.0% | 0.6倍 | 161.14 | 下 | 11 | 下落相場 |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

| 銘柄 | 種類 | 前日比 | 出来高（50日平均の倍） | RS | 終値 |
|---|---|---|---|---|---|
| LH | 1年の高値更新 | +0.6% | 1.5倍 | 96 | 386.38 |
| ADP | 1年の高値更新 | +0.1% | 0.9倍 | 93 | 321.89 |
| V | 1年の高値更新 | +0.5% | 0.9倍 | 92 | 439.72 |
| DIS | 1年の高値更新 | +0.1% | 1.1倍 | 90 | 133.17 |

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 93.42 | -45.5% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 437.85 | -20.4% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 570.23（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-08の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

パターン: A＝最新の足で採用ルールの条件が成立（押し目・ミネルヴィニ・新高値V2は翌日の寄り付きで成行、急落の底は合図の日の終値の2%下に指値で3取引日待つ。2026-11-03 ユーザー採用）。条件の成立が目前の銘柄（B）は、予約の注文をやめたので節6-3に参考として出す（2026-10-25 ユーザー決定）。

| 銘柄 | グループ | パターン | 種類 | ルールの過去の成績 | 終値 | 前日比 | RS | 50日線の傾き | 局面 | 当てはまった条件 | 次回決算予定日 | 注文の目安 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ALAB | 半導体 | A | 逆張り: 急落の底（担当: コナーズ）（指値の2日目） | 2位（勝率65%・1回平均+2.1%） | 192.18 | +6.1% | 18 | -13.7% | 下落相場 | 2026-12-08の合図: 直前5日の最高値（終値）から-19.9%下落（−15%以上）、RSI(2)=9.2（≦10）、急落の前は50日線＞200日線。市場全体の局面: S&P500 横ばい／NASDAQ100 横ばい。その後まだ指値に届かず、終値は5日線以下 | 2027-02-09（62日後） | 指値買い 177.58（合図の日 2026-12-08 の終値 181.20 の2%下。今日から2取引日。届かなければ見送り、途中で終値が5日線を上回ったら取り消す）。損切り: 約定した値段の15%下。手じまい: 終値が5日線（今日 195.78）を上回った翌日の寄り付き（コナーズ）。**株数の目安: 13株**（2,384ドル÷177.58。注文の価格）、購入金額 約2,309ドル |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

- 2倍ETF: 2倍ETFがある銘柄（ユーザーがムームー証券で買えることを確認した38銘柄のうち、目減りが年15%未満のもの）は、株の代わりに2倍ETFを買う（2026-10-04 ユーザー決定。`バックテスト結果/2倍ETFを使う決まり.md`。年率 約27%→約33%、確定した損益だけの最大下落率 約30%→約31%、含み損込みは約33%→約45%）。買う金額は株と同じ（資金の25%）。合図・損切り（元の株の買値の15%下＝ETFでは約30%下）・手じまいはすべて元の株の値段で判定する。指値・逆指値はETFの値段に直して置く。どのETFかは `新分析ツール/2倍ETFの対応表.json`（売買代金が1日500万ドル以上で、直近1年の目減りが一番小さいもの）。**2倍ETFで買うのは、S&P500が20週線（100日線）で「上昇」の局面のときだけ。横ばい・下落の局面では元の株で買う**（案1、2026-10-13 ユーザー採用。買う日に決め、買った後は局面が変わってもそのまま持つ。`バックテスト結果/流れ（市場の局面）を使う形.md`）。

- ルールの過去の成績: 今の売りのルールで、後知恵なしの監視銘柄・2015年〜の全部の合図の1回ごとの成績（2026-10-02計算、`新分析ツール/バックテスト結果/ルールごとの成績.md`）。順位は1回平均（1回の売買で平均いくら増えるか）の順。表はパターン（A→B）ごとに、この順位の良い順に並べた（表示の順番だけ。買う順番・件数の上限は変えていない。候補の選び方を変えても成績は変わらなかったため。2026-10-02 ユーザーの指示）。著者には渡さない。

- 悪いニュースが続いているグループ（半導体）の候補（記録だけ。売買のルールは変えない。著者には渡さない）: ALAB

- 候補の数: 空き枠4（同時保有4銘柄まで。保有2、うち今日ルールの売りが成立2）＋予備2件まで表に出した（2026-10-25 ユーザー決定）。省いた候補はない。

- テーマの外の候補（グループが「テーマの外」）: 監視銘柄の候補で枠が埋まらないときに使う（監視銘柄の候補を先に買う）。S&P500の今の構成銘柄のうち監視銘柄でない銘柄から、RS≧90・30週線が上向きで終値がその上・業種の3カ月の強さが上位20%の20銘柄を調べ、空き枠2つ分まで出した。バックテストでは、テーマの外の強い銘柄で空き枠を埋めると、テーマが弱い時期の成績が支えられた（`バックテスト結果/半導体・AIに特化した場合.md`。2026-10-01 ユーザー決定）。

- RS≧80の押し目（ボリンジャーIII）は、バックテストで成績がより安定していた（PF3.27、最大下落20%）。

## 6-3. 参考: 条件の成立が目前の銘柄（予約は注文しない・著者には送らない）

2026-10-25 ユーザー決定: 予約（逆指値・指値）の注文はやめ、参考の表示だけにする。毎朝のツールと同じ条件・値段で予約の約定をバックテストに入れると、どの形も年率が下がった（後知恵なし 35.7%→30.7〜34.2%、87銘柄 45.6%→34.2〜42.6%。`バックテスト結果/点検_2026-10-25/`）。引けで条件がそろえば、翌朝の節6に買いの候補（A）として出る。各ルールでRSの高い順に2件まで。

| 参考の銘柄 | グループ | 種類 | 終値 | 前日比 | RS | 当てはまった条件 | 条件がそろう目安の価格（注文はしない） |
|---|---|---|---|---|---|---|---|
| AAPL | AIサーバー・ストレージ・メモリ・端末 | ミネルヴィニ（ピボットの手前） | 352.27 | -0.5% | 78 | ピボット（ベースの高値、2026-11-13）360.83まで2.4%、ベース17日・調整幅6% | 360.83（この値を上回って引け、ほかの条件もそろうと翌朝の買いの候補（A）。目安） |
| TSLA | AIプラットフォーム・クラウド | ボリンジャー メソッドIII（%bが0.05未満に近い） | 349.02 | -4.3% | 16 | %b=0.059（0.05まであと少し）、21日II%=+0.140（>0） | 348.22（この値より下で引けると翌朝の買いの候補（A）。目安） |


# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-09 の引け時点）
出典は headlines.md の見出し（媒体・日付）を優先。見出しで分からないものだけWeb検索した（結果は薄く、12/9当日の記事は取得できなかった）。

## 引け後・時間外の材料
- ADBE: 時間外 -5.6%。FY26 Q4決算は売上・EPSは予想を上回ったが、2027年度の売上見通しが予想を下回った（Yahoo Finance 12/9「2027 revenue forecast disappoints」、Benzinga 12/9「Drops Despite Q4 Earnings, Revenue Beats」、MarketWatch 12/9「weak outlook adds to the software sector's gloom」、株探 12/9）。
- COHR: 時間外 +3.9%。原因の見出しは見つからなかった。
- ALAB: 時間外 +2.2%。見出しはBroadcom決算（引け後、Q1売上見通しが予想上回る。株探 12/9）との関連を示唆（Trefis 12/9「Broadcom's Results May Move Your Shares」）。因果は見出しだけでは確定できない。
- SMCI: 時間外で反発。Megaspeedをコンプライアンス上の理由で取引停止にしたと会社が説明（BigGo Finance 12/9、TipRanks 12/9）。
- SNPS: 時間外 -0.1%（見出しにはMoomoo 12/9で「約6%高」の記載あり。12/8決算後の動き）。
- SNDK +0.7%、AMD +0.2%、MU -0.2%、NBIS +2.4%: 原因の見出しは見つからなかった。

## テーマ全体の下げの原因
当日の「当たる条件」（監視銘柄3銘柄以上が-5%以下）は該当せず（-5%以下はADBEのみ）。参考として直近の流れを書く（見出しによる）。
- きっかけ: FOMC（12/9、Eurasia Business News 12/9は利上げで政策金利4.00-4.25%と報道、Warsh議長会見）。S&P500は引けでほぼ横ばい（ロイター 12/9）。
- 半導体: 12/7 BernsteinがMicron目標株価を42%引き下げ（$760。PrimeXBT 12/7）、メモリ価格のピークを警告（Yahoo Finance 12/7）。MicronのCHIPS法の自社株買い制限失効で12/9にMU急伸（Motley Fool 12/9、GuruFocus 12/9）。
- NVIDIA: 10-Q提出遅延と期限が話題（Yahoo Finance 12/9、kalkine.ca 12/9）。同日にNvidia 10-Q提出（IBD 12/9）。
- 信用: AI設備投資が信用スプレッドを広げている（Bloomberg 12/9、HPS Puri氏）。Citadel Securitiesが2027年にスプレッド拡大を警告（Investing.com 12/9、Yahoo Finance UK 12/9）。Broadcom・Intel CEOがAI資金調達に警告（IBD 12/9）。
- 呼び名: 「クリスマスショック」の再来を懸念する報道（テレ東BIZ 12/9）。特定の確定した「〇〇ショック」名は確認できず。
- 市場全体のハイイールド債・VIXの数値は取得不可。

## MU
- 12/9 +11.1%: CHIPS法の自社株買い制限が失効（Motley Fool 12/9、GuruFocus 12/9）。決算前。
- 12/4 新しいメモリ競合の米国上場でMU下落（Barron's 12/4）。12/7 Bernstein目標引き下げで下落（PrimeXBT 12/7、Nasdaq 12/7）。
- Samsungが約20%のDRAM値上げと報道（Startup Fortune 12/9）。

## SNPS
- 12/8引け後にFY26 Q4決算。予想を上回り、受注残約$140億、四半期売上$26.1億で過去最高（Investor's Business Daily 12/8、Yahoo Finance 12/8、GuruFocus 12/9、TIKR 12/9）。Rosenblattが目標株価を$620→$640（MT Newswires 12/9）。

## NBIS
- 12/9 +8.2%: Canaccord Genuityが買いで新規カバレッジ、目標$190（GuruFocus 12/9、24/7 Wall St. 12/9）。
- 12/7 データセンターの遅れと資金調達懸念で下落（Benzinga 12/7）。

## SMCI
- 12/9 +6.8%: 当日の上げの原因の見出しは確認できず。引け後はMegaspeedの件（上記）。悪材料: 輸出規制違反疑惑に絡む訴訟の重荷が2026年3月以降続く（24/7 Wall St. 4/10、検索結果）。

## ALAB
- 12/9 +6.1%: Canaccord Genuityが買いで新規カバレッジ、目標$300（MT Newswires 12/9）。
- 12/3 直近決算後7.1%下落（Yahoo Finance 12/3）。
- 悪材料: 確認できず。

## ARM
- 12/9 +5.0%: 原因の見出しは見つからなかった（同日、半導体株は総じて反発。Seeking Alpha 12/9「AI, chip stocks gain」）。

## WDC
- 12/9 +5.6%: 原因となるニュースは見つからなかった（同日メモリ・ストレージ関連が上昇。MU急伸、Samsung DRAM値上げ報道と同日）。
- 参考: 11/5に13.5%下落（Trefis。検索結果、日付未確認）。次回決算 2027-01-28（Benzinga検索結果）。

## ADBE
- 決算: 直近（2026年12月9日発表、FY26 Q4）EPS Beat、売上 Beat、ガイダンス 下回る（2027年度売上見通し。Yahoo Finance・MarketWatch・Benzinga 12/9）。新CEO初の見通し（GuruFocus 12/9）。
- 予想の修正（直近30日）: 確認できず。
- 悪材料: あり（2027年度見通しが予想を下回った、ソフト株全体の弱さ）。

## 監視外の注目銘柄（1年高値更新）
- LH、ADP、V、DIS: 12/9の高値更新の原因の見出しは見つからなかった（headlines.mdに該当なし）。検索でも当日の記事は取得できなかった。参考: LHは11/9に1年高値の終値（Trefis検索結果）、DISは11/25の52週高値リストに掲載（Trefis）。いずれも原因の記載なし。グループは監視外（ヘルスケア検査・給与処理・決済・メディア）。ITサービス業種は1週+5.1%（scan.md）。

## 候補・保有（参考）
- SNDK（保有）: 12/7 Bernsteinがメモリ価格は6〜12か月でピークと警告し12%下落（Yahoo Finance・Benzinga 12/7）。12/8 Barron's「望ましくないリストの首位でボラティリティ拡大」。悪材料: あり（上記）。次回決算 2027-02-10。
- AMD（保有）: 12/4 OpenAIがQ4目標未達との報道でAMD下落（Benzinga 12/4）。12/9 Papermaster昇進（GuruFocus 12/9）。悪材料: OpenAI関連の報道。
- TSLA/AAPL（参考表）: 調査対象外。

## テーマ全体の大きなニュース（直近1週間）
- FOMCの利上げ（12/9）、NVIDIA 10-Q提出（12/9）、Broadcom決算（12/9引け後）、Adobe決算、Synopsys決算、Micron決算前の自社株買い制限失効。
- Samsung ElectronicsがModexus（データセンター冷却）を$145億で買収（ABC News 12/9）。
- Nscale、Anyscale買収を中止（The Information 12/9）。

## 依頼どおりできなかった点
- 12/9当日の個別記事の本文はWeb検索で取得できず（検索は最新日付の記事を返さなかった）。headlines.mdの見出しのみで確認した項目が多い。ARM・WDC・LH・ADP・V・DISの原因は未確認。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: なし
- 1週で+5%以上のグループ: なし

## 0. 時間外（引け後）の値動き（2026-12-09 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| ADBE | 監視 | 208.22 | 196.48（17:17 ET） | **-5.6%** |
| COHR | 監視 | 240.85 | 250.30（17:17 ET） | +3.9% |
| ALAB | 候補 | 192.32 | 196.65（17:17 ET） | +2.2% |
| SNDK | 保有 | 93.51 | 94.21（17:17 ET） | +0.7% |
| AMD | 保有 | 437.99 | 439.10（17:17 ET） | +0.2% |

## 1. 市場全体（2026-12-09）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/9 Nasdaq | 4 Value Stocks to Buy as Wall Street Braces for Rate Hikes
- 12/9 24/7 Wall St. | Stock Market Today: Dow, S&P 500, and Nasdaq in Focus at the Opening Bell
- 12/9 Benzinga | Stock Market Today: Dow, S&P 500, Nasdaq 100 Futures Decline Ahead of Fed Rate Decision — MOD, SNPS, CASY
- 12/9 TradingView | Fed’s December Rate Decision Could Trigger Another US Stock Market Sell-Off
- 12/9 Yahoo Finance | Stock Market News for Dec 9, 2026

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/9 Bloomberg | S&P 500 Falls Before Fed Despite Nvidia’s Rebound: Markets Wrap
- 12/9 Eurasia Business News | Stock Market Today, December 9, 2026: Fed Raises Rates to 4.00%–4.25% and Stocks Slip as Warsh Speaks
- 12/9 The Motley Fool | Stock Market Today, Dec. 9: Micron Jumps as CHIPS Act Buyback Restriction Expires
- 12/9 Yahoo Finance | US Stock Market Today: S&P 500 Futures Slip As Traders Brace For Fed Hike

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/9 Yahoo!ニュース | 米国株式市場＝Ｓ＆Ｐほぼ横ばい、ＦＯＭＣ受け（ロイター）
- 12/9 Reuters | 米国株式市場＝Ｓ＆Ｐほぼ横ばい、ＦＲＢ利上げ・議長会見受け
- 12/9 沖縄タイムス社 | ＮＹ株小幅反落、３ドル安
- 12/9 ニューズウィーク日本版 | 米国株式市場＝Ｓ＆Ｐほぼ横ばい、ＦＯＭＣ受け

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/9 Investor's Business Daily | Chip Stocks Fall As Broadcom, Intel CEOs Warn About AI Funding
- 12/9 Yahoo Finance | Coca-Cola Has Quietly Outrun AI Chip Stocks. Buy, Sell or Hold Now?
- 12/9 Seeking Alpha | AI, chip stocks gain, Micron jumps on buyback freedom (MU:NASDAQ)
- 12/9 The Motley Fool | Chip Stocks Plunged in November. Is It Time to Buy Semiconductor Stocks for 2027?
- 12/9 Nasdaq | Will Artificial Intelligence (AI) Stocks Rally or Crash in December? What History Says.

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/9 Bloomberg | AI Build-Out Is Driving Credit Spreads Wider, HPS’ Puri Says
- 12/9 Yahoo Finance UK | Citadel Securities Warns Credit ‘Regime Shift’ to Widen Spreads
- 12/9 Tradeweb | Tradeweb Ai-Price: The Foundation for Pre-Trade Cost Analysis
- 12/9 Investing.com | Citadel Securities warns of wider credit spreads in 2027
- 12/9 Disruption Banking | Why Are AI Credit Markets Pricing Hyperscaler and Chipmaker Default Risk So Differently?

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/9 SBI証券 | 新NISA利用者に贈る「米国株暴落相場の研究」～リーマン・ショック級の暴落再来とAIバブル崩壊はあるのか？
- 12/9 テレ東BIZ | 米国株に不穏な動き クリスマスショックが再来？
- 12/9 トウシル | ［動画］2027年の米株価見通し。ポイントは「名目GDP拡大」 と「3兆ドルの簿外債務」
- 12/9 BigGo ファイナンス | ビットコインの「量子ショック」：OKX Shieldはアカウントハッキングを補償するが、2,000億ドル売りを招いたプロトコルリスクは対象外
- 12/9 Yahoo!ファイナンス | 【ウォーシュFRB議長】「プラスの供給ショックが長期的に経済に影響」(フィスコ)

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/9 Seeking Alpha | Stocks to watch after hours: ADBE, AVGO, MTN, and DAKT
- 12/9 Benzinga | Bristol Myers Squibb Stock Edges Up After Hours - Bristol-Myers Squibb (NYSE:BMY)
- 12/9 kalkine.ca | Are Casey's General Stores (NASDAQ:CASY) Shares Sliding After Hours Despite USD 5.95 Second Quarter EPS and an Upgraded EBITDA Outlook?
- 12/9 Kalkine | Is Exiting Bitcoin Behind GameStop (NYSE:GME) Shares Slipping About 5% in Extended Trading?
- 12/9 BigGo Finance | Super Micro Shares Rebound After-Hours as Company Says It Barred Megaspeed Over Compliance
- 12/9 TipRanks | Why Super Micro Computer Stock (SMCI) Rose in After-Hours Trading on Tuesday
- 12/9 TradingView | Bristol Myers Squibb (BMY) Stock Is Trending After Hours: What's Going On?

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/9 Yahoo!ファイナンス | ブロードコム、決算受け時間外で小幅高 第１四半期の売上高見通しが予想上回る＝米国株個別(株探ニュース)
- 12/9 Yahoo!ファイナンス | ゲームストップ、決算受け時間外で５％安＝米国株個別(株探ニュース)
- 12/9 BigGo ファイナンス | 米ペット用品小売りチェウイ、第3四半期決算が予想上回り株価上昇 ペット支出は底堅さ維持
- 12/9 Moomoo | 米株時間外でシノプシスが6％近く高 四半期売上高が過去最高、ルルレモンは決算発表後に7％超安
- 12/9 Yahoo!ファイナンス | アドビ、決算受け時間外で５％安 ２７年度通期売上高が予想下回る＝米国株個別(株探ニュース)
- 12/9 BigGo ファイナンス | エヌビディアの提出期限迫る中、FRB会合を前に半導体株下落
- 12/9 Yahoo!ファイナンス | ルルレモン、決算受け時間外で５％安＝米国株個別(株探ニュース)
- 12/9 株探 | ダウ先物、ナスダック１００とも下落 午後にＦＯＭＣ 引け後のブロードコム決算も注視＝米国株

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/9 MeriTalk | House Eyes Tech Acquisition Overhaul as AI Adoption Expands
- 12/9 Forbes | Trump Media’s ‘Suspiciously Nonsensical’ Merger With Nuclear Fusion Company Questioned By Key Democrat
- 12/9 Coinpedia | AI Sets Manchester United Stock Price Target for 2027 Amid Takeover Bid From Saudi Arabian Consortium
- 12/9 The Information | Nscale Calls Off Anyscale Acquisition
- 12/9 Unite.AI | Nscale Replaces Anyscale Takeover with Inference Partnership
- 12/9 MLex | AI document review could give merger lawyers an earlier strategic edge
- 12/9 Yahoo! Finance Canada | Braze revenue grows 24% as Salesforce takeover offer puts focus on deal completion, UBS says
- 12/9 ABC News - Breaking News, Latest News and Videos | Samsung Electronics to acquire data center cooling tech company Modexus for $14.5B

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-12-03〜2026-12-09 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 +4.3%、1週 +3.7%、時間外 +0.7%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/3 Investing.com | Why is SanDisk stock surging today?
- 12/7 Benzinga | SanDisk Stock Drops 12% Today — And Why Some Strategists See 25% Rebound
- 12/7 Yahoo Finance | Sandisk Sinks 12% as Bernstein Warns Memory Prices Will “Peak in 6/12 Months”
- 12/8 Barron's | Sandisk Stock Tops an Unwanted List and Is Primed for More Volatility

#### Yahooファイナンス
検索語: `SNDK`
- 12/9 Insider Monkey | SanDisk Corporation (SNDK) Is Betting on an AI Memory Boom: Could NAND Demand Drive Higher Earnings?
- 12/9 Motley Fool | Is Sandisk a Millionaire-Maker Stock for 2027?
- 12/9 Motley Fool | Sandisk Is the Second-Best Performing S&P 500 Stock This Year. It Could Be the Best in 2027.

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 +4.5%、1週 -4.3%、時間外 +0.2%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Benzinga | AMD Stock Sinks as OpenAI Misses Q4 Targets
- 12/7 Yahoo Finance | Why Advanced Micro Devices Stock Was Falling Today
- 12/7 CNN | AMD Stock Quote Price and Forecast

#### Yahooファイナンス
検索語: `AMD`
- 12/9 24/7 Wall St. | AMD Has More Than Doubled in 2026 and Just Climbed Another 4% on a Strong Day for Chip Stocks. Can the Stock Reach $500 by 2027?
- 12/9 GlobeNewswire | HP Brings AI Closer to Where Work Happens
- 12/9 GuruFocus.com | AMD Stocks Rise 1.55% After Papermaster Promotion Reshapes AI and Data Center Leadership

### ALAB（Astera Labs, Inc.、候補、半導体、前日比 +6.1%、1週 -7.4%、時間外 +2.2%）

#### Googleニュース
検索語: `Astera Labs stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/3 Yahoo Finance | Astera Labs’ 2027 Setup: Why a $1B Profit Projection Could Send This $208 Stock Past $325
- 12/3 Trefis | What Moved Astera Labs Stock?
- 12/3 Yahoo Finance | Why Is Astera Labs, Inc. (ALAB) Down 7.1% Since Last Earnings Report?
- 12/9 Trefis | Own Astera Labs? Broadcom’s Results May Move Your Shares

#### Yahooファイナンス
検索語: `ALAB`
- 12/9 24/7 Wall St. | This Stock Has a Realistic Path to 100% Upside. Here’s the Case
- 12/9 Barchart | 3 Stocks to Buy for the Next Big Opportunity in AI Chips
- 12/9 MT Newswires | Canaccord Genuity Initiates Astera Labs at Buy With $300 Price Target

### ADBE（Adobe Inc.、AIソフト・セキュリティ・ITサービス、前日比 -5.7%、1週 -6.6%、時間外 -5.6%）

#### Googleニュース
検索語: `Adobe stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/9 Yahoo Finance | Adobe stock sinks as 2027 revenue forecast disappoints
- 12/9 Benzinga | Adobe Stock Drops Despite Q4 Earnings, Revenue Beats
- 12/9 MarketWatch | Adobe’s stock falls as weak outlook adds to the software sector’s gloom
- 12/9 AskTraders.com | Adobe Stock Tumbles as 2027 Revenue Target Trails Estimates

#### Yahooファイナンス
検索語: `ADBE`
- 12/9 Associated Press | Adobe: Fiscal Q4 Earnings Snapshot
- 12/9 Business Wire | Adobe Closes FY26 With Record Revenue and Operating Cash Flow
- 12/9 GuruFocus.com | Adobe Stocks Fall 4.37% Ahead of Fiscal Q4 Report and New CEO's First Outlook

## 4. 引けまでに大きく上げた銘柄（2026-12-03〜2026-12-09 の見出し）

### MU（Micron Technology, Inc.、半導体、前日比 +11.1%、1週 +2.7%、時間外 -0.2%）

#### Googleニュース
検索語: `Micron stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Barron's | Micron Stock Falls as New Memory Rival Is Listing on the U.S. Market
- 12/4 Benzinga | Why Is Micron Stock Falling Friday?
- 12/7 Nasdaq | Here's Why Micron Stock Fell Today
- 12/7 PrimeXBT | Micron Stock Falls 6.73% After Bernstein Cuts Price Target 42% to $760

#### Yahooファイナンス
検索語: `MU`
- 12/9 GuruFocus.com | MU Stock Alert: Veteran Bank Just Slashed Micron's Price Target by $500
- 12/9 GuruFocus.com | Micron Stock Soars as Major Buyback Restriction Expires Ahead of Earnings
- 12/9 Investor's Business Daily | Dow Jones Futures: Nvidia Files 10-Q, Broadcom Earnings Strong After Stocks Erase Fed Losses

### SNPS（Synopsys, Inc.、半導体製造装置・材料・設計ソフト・計測、前日比 +8.9%、1週 +7.0%、時間外 -0.1%）

#### Googleニュース
検索語: `Synopsys stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/8 Investor's Business Daily | Synopsys Stock Jumps As Electronic Design Firm Trounces Estimates
- 12/8 Yahoo Finance | SNPS Stock Jumps After Q4 Beat, Strong Guidance: CEO Says FY26 Marked ‘Emergence Of A New Synopsys’
- 12/9 Benzinga | Why Is Synopsys Stock Soaring Wednesday? - Synopsys (NASDAQ:SNPS)
- 12/9 TIKR.com | Synopsys Soars 6% on Record $14 Billion Backlog: CEO Hails “Emergence of a New Synopsys”

#### Yahooファイナンス
検索語: `SNPS`
- 12/9 24/7 Wall St. | Synopsys Stock Is Still 31% Below Its Record After a Blowout Quarter. Is It a Buy?
- 12/9 GuruFocus.com | Synopsys Stocks Jump 5.4% After Record $2.61 Billion Quarter and $14 Billion Backlog
- 12/9 MT Newswires | Rosenblatt Securities Adjusts Price Target on Synopsys to $640 From $620

### NBIS（Nebius Group N.V.、AIプラットフォーム・クラウド、前日比 +8.2%、1週 -2.2%、時間外 +2.4%）

#### Googleニュース
検索語: `Nebius stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/6 Nebius | Investor hub
- 12/7 CNN | NBIS Stock Quote Price and Forecast
- 12/7 Benzinga | Nebius Group Stock Tumbles on Data Center Delays and Funding Concerns—What’s Next?
- 12/7 Investing.com | Why is Nebius stock sliding today?

#### Yahooファイナンス
検索語: `NBIS`
- 12/9 24/7 Wall St. | Canaccord’s Kingsley Crane Just Set a $190 Target on Nebius. The Stock Is Up 4%. Here’s What It Means for a 65-Year-Old With $150,000 in Nebius
- 12/9 GuruFocus.com | Nebius Stocks Rise 3.97% After Canaccord Starts at Buy With $190 Target
- 12/9 Simply Wall St. | 3 Top Insider Stocks With Earnings Growth Over 23%
