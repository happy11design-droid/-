# テーマ監視 2026-11-30

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -28.6%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -28.6%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 2つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -47.6% | -0.3% | **売り** | 終値 89.83 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -22.2% | +0.5% | **売り** | 終値 427.78 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

候補なし

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 【ステージ3】（急騰後の30週線横ばい [1]、第2章）
2. **グループごとの局面**:
- 半導体｜ステージ3｜30週線横ばい [1]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜30週線下落 [2]
- AIサーバー・ストレージ・メモリ・端末｜ステージ3｜30週線横ばい [1]
- 光・通信・ネットワーク｜ステージ4｜30週線下落 [2]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜30週線下落 [2]
- AIプラットフォーム・クラウド｜ステージ3｜30週線横ばい [1]
- AIソフト・セキュリティ・ITサービス｜ステージ2｜30週線上昇 [2]
3. **転換の兆し**: 出ている。前年急騰（+97.0%）後のテーマ30週線横ばい（第2章 [1]）、対S&P500のRS悪化（第4章 [3]）、3群の第4ステージ転落（第3章 [4]）。※50日線警告等はマニュアルに規定なし [5]。
4. **テーマの外**: 判定不能（ヒートマップ省略のため）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_ボリンジャー_prompt_1

## AMD
1. **投資判断**: 【保有継続】
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜危険な形なし（第13章）[1]
- 避けるべき時期（決算など）｜なし｜次回2/2（マニュアルに規定なし）[2]
- 悪材料｜なし｜マニュアルに規定なし[2]
3. **現状パターンと価格**:
- 現状パターン: なし（保有中）
- 売りの予約注文: 〈指値売り〉579.79（現在値比 +35.5%）[3]
4. **注意点**: 損切りはスクリプトに従う。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | +13.9% | -19.0% | -9.1% | 3位 | 19% | 横ばい（-14.7%、+2.2%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | +9.6% | -12.9% | -16.7% | 6位 | 0% | 下落（-19.3%、-0.8%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | +9.7% | -22.5% | -27.9% | 7位 | 22% | 横ばい（-13.8%、+3.6%） |
| 光・通信・ネットワーク | 9 | +10.6% | -9.6% | -13.4% | 5位 | 11% | 下落（-13.0%、-0.7%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | +8.9% | -9.3% | -6.9% | 2位 | 16% | 下落（-10.4%、-0.9%） |
| AIプラットフォーム・クラウド | 11 | +13.0% | -4.4% | -3.8% | 1位 | 36% | 横ばい（-7.0%、+0.1%） |
| AIソフト・セキュリティ・ITサービス | 14 | +7.2% | -9.1% | -10.1% | 4位 | 29% | 上昇（+1.5%、+3.5%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **横ばい**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 732.92、100日線 757.26、20日前の線 757.82。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 9438.71、直近60取引日の最高値 13217.82 から -28.6%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-11-16〜2026-11-30）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| AIサーバー・ストレージ・メモリ・端末（9） | 21件 | 6件 | 3.0 | 29件（3.2） | **悪いニュースが続いている**・**良いニュースが多い** |
| 半導体（16） | 36件 | 11件 | 2.9 | 36件（2.2） |  |
| AIプラットフォーム・クラウド（11） | 8件 | 3件 | 1.0 | 4件（0.4） |  |
| 光・通信・ネットワーク（9） | 1件 | 6件 | 0.8 | 6件（0.7） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 0件 | 4件 | 0.4 | 10件（1.1） |  |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 1件 | 2件 | 0.2 | 3件（0.2） |  |
| AIソフト・セキュリティ・ITサービス（14） | 0件 | 2件 | 0.1 | 2件（0.1） |  |

印のグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-11-30 Apple new (RED) lineup includes AirPods, HomePod and AirTag - but the iPhone misses out（ZDNET）／2026-11-30 Popular Apple Watch SE tumbles to its lowest price in Amazon Cyber Monday deal（PC Guide）／2026-11-27 Dell price target cut by UBS as AI spending concerns mount（Yahoo Finance）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-11-30 Hewlett Packard Enterprise (HPE) Upgraded to Strong Buy: Here's What You Should Know（Yahoo Finance）／2026-11-30 Apple's Siri AI upgrade aims to support journalism while delivering trustworthy real-time answers（Stuff）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -28.6%（−15%以下が条件）、●A 前の1年の上げ +97.0%（+80%以上）、・B 雇用の伸び 137千人/月（2026-10まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝2つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -8.7%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 20%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | +13.7% | +40.9% | +21.8% | -23.9% | -22.6% |
| 2 | Discount Stores | +1.6% | +8.6% | +20.6% | +16.1% | +22.5% |
| 3 | Lodging | +3.5% | +5.1% | +17.8% | +11.4% | +30.0% |
| 4 | Medical Distribution | +1.8% | +8.6% | +16.3% | +40.1% | +15.1% |
| 5 | Textile Manufacturing | +6.8% | +1.1% | +16.1% | +3.1% | +35.3% |
| 6 | Insurance - Diversified | +0.9% | +4.8% | +12.0% | +20.2% | +11.9% |
| 7 | REIT - Hotel & Motel | +2.1% | -1.3% | +11.8% | +17.3% | +46.6% |
| 8 | Household & Personal Products | +2.5% | +5.7% | +11.8% | +20.7% | +13.3% |
| 9 | Consumer Electronics | +3.3% | +1.7% | +11.7% | +15.7% | +25.9% |
| 10 | Luxury Goods | +8.9% | +8.2% | +11.3% | -0.6% | +11.0% |
| 11 | Apparel Manufacturing | +7.3% | +3.8% | +11.1% | +1.9% | +7.1% |
| 12 | Medical Care Facilities | +3.3% | +0.1% | +10.5% | +27.8% | +8.7% |
| 13 | Insurance - Reinsurance | +1.5% | +4.7% | +10.4% | +31.0% | +37.5% |
| 14 | Home Improvement Retail | +5.5% | +9.5% | +10.2% | +14.1% | -0.9% |
| 15 | Diagnostics & Research | +5.0% | -5.1% | +9.9% | +35.1% | +14.4% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 132位、Semiconductor Equipment & Materials 137位、Computer Hardware 140位、Communication Equipment 121位、Electronic Components 118位、Software - Infrastructure 96位、Software - Application 113位、Internet Content & Information 102位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| STX | AIサーバー・ストレージ・メモリ・端末 | +10.6% | 1.2倍 | 563.59 | 下 | 66 | 下落相場 |
| PANW | AIソフト・セキュリティ・ITサービス | +10.1% | 1.8倍 | 403.96 | 上 | 99 | レンジ |
| WDC | AIサーバー・ストレージ・メモリ・端末 | +10.1% | 1.7倍 | 321.63 | 下 | 53 | 下落相場 |
| CRWV | AIプラットフォーム・クラウド | +8.6% | 1.1倍 | 47.96 | 下 | 1 | 下落相場 |
| COHR | 光・通信・ネットワーク | +8.4% | 1.5倍 | 242.64 | 下 | 26 | 下げ |
| CRWD | AIソフト・セキュリティ・ITサービス | +8.3% | 1.7倍 | 235.24 | 下 | 98 | 下げ |
| FLEX | データセンターの電力・冷却・部品・受託製造・建設 | +7.9% | 1.0倍 | 75.27 | 下 | 12 | 下落相場 |
| CIEN | 光・通信・ネットワーク | +7.7% | 1.0倍 | 276.41 | 下 | 9 | 下落相場 |
| GOOGL | AIプラットフォーム・クラウド | +7.3% | 2.0倍 | 295.16 | 下 | 14 | 下落相場 |
| LITE | 光・通信・ネットワーク | +7.0% | 1.0倍 | 550.74 | 下 | 12 | 下落相場 |
| MU | 半導体 | +6.7% | 1.3倍 | 690.46 | 下 | 96 | 下げ |
| NBIS | AIプラットフォーム・クラウド | +6.6% | 1.2倍 | 95.33 | 下 | 3 | 下落相場 |
| TER | 半導体製造装置・材料・設計ソフト・計測 | +6.1% | 1.2倍 | 236.60 | 下 | 7 | 下落相場 |
| ALAB | 半導体 | +6.0% | 0.9倍 | 219.25 | 下 | 59 | 下げ |
| GEV | データセンターの電力・冷却・部品・受託製造・建設 | +5.6% | 1.2倍 | 776.26 | 下 | 24 | 下落相場 |
| APH | データセンターの電力・冷却・部品・受託製造・建設 | +5.5% | 1.6倍 | 79.28 | 下 | 61 | 下げ |
| VRT | データセンターの電力・冷却・部品・受託製造・建設 | +5.1% | 1.0倍 | 187.74 | 下 | 5 | 下落相場 |
| CDW | AIソフト・セキュリティ・ITサービス | -5.0% | 1.1倍 | 170.07 | 上 | 85 | 上げ |
| KEYS | 半導体製造装置・材料・設計ソフト・計測 | +3.1% | 2.2倍 | 287.30 | 下 | 37 | 下げ |
| DLR | データセンターの電力・冷却・部品・受託製造・建設 | -1.8% | 4.1倍 | 164.08 | 下 | 22 | 下げ |
| FFIV | 光・通信・ネットワーク | +1.8% | 2.7倍 | 328.64 | 下 | 35 | 下げ |
| TEL | データセンターの電力・冷却・部品・受託製造・建設 | -1.4% | 2.6倍 | 214.74 | 上 | 43 | 上げ |
| MSI | 光・通信・ネットワーク | +0.4% | 2.2倍 | 546.75 | 上 | 90 | 上昇相場 |
| EQIX | データセンターの電力・冷却・部品・受託製造・建設 | -0.2% | 4.1倍 | 983.30 | 下 | 50 | 下げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

該当なし

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 89.83 | -47.6% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 427.78 | -22.2% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 579.79（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-11-27の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

保有中のため候補から外した銘柄（合図は出ている）: SNDK

本日は該当なし（著者への送信は不要）。


# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-01 JST、米国取引日 2026-11-30 の引け時点）

## テーマ全体の上げの原因（テーマ全体が大きく上げた日: 全7グループの1週が+7〜+14%、4節で+5%以上が17銘柄）
確かめた方法: headlines.md の見出し（1節・時間外・各銘柄）。追加の検索は行っていない。
- 直前の流れ: 11/24 に NVIDIA のフアンCEO復帰（Yahoo Finance 11/24）で急騰した後、同日に半導体・ネオクラウドが反落（Guardian 11/24「Tech sell-off resumes」、Yahoo Finance 11/24「IREN −15%、CoreWeave −14%」）。11/25 は AI債務の不安が再燃（Benzinga 11/25「CoreWeave … 社債利回り17%超」）。
- 11/27〜11/30 の戻り: メモリ株が反発（Benzinga 11/27、24/7 Wall St. 11/27「SanDisk +10%」。11/30「SK Hynix +9%、Micron +8%、フアンCEOの議会証言を前に」）。11/30 は Alphabet +7.35%（Motley Fool 11/30「巨大AI関連株へ資金が戻る」）、ネオクラウドも反発（GuruFocus 11/30「CoreWeave +8.36%」）。
- 市場全体: ダウは5日続伸（読売新聞・Reuters 11/30）。ただし S&P500・NASDAQ は11月として2008年以来の悪い月（Motley Fool 11/30）。
- 残る材料: フアンCEOの議会証言（IBD・Barron's 11/30、「議会の重し」）／信用はまだ不安（Investing.com 11/30「株の戻りは信用市場の試験に直面、AIのスプレッドは拡大」、Bloomberg 11/30「AI債務ブームが信用市場の定石を覆した」）／日経 11/30「Xマスショック」の記憶（2018年の株安との共通点）。
- 呼び名: 「〇〇ショック」の報道は上記の日経「Xマスショック」のみ（原因の名前ではなく警戒の言葉）。
- Tesla・SpaceX の合併報道（Barron's・Electrek 11/30、TSLA +3.4%、1週+19.6%）。

## 引け後・時間外の材料
- AMD: 時間外 +0.5%。材料の見出しは見つからなかった（17:17 ET）。
- SNDK: 時間外 −0.3%。材料の見出しは見つからなかった（17:18 ET）。
- ±5%以上の時間外はなし。参考: 引け後の決算は Rubrik（ARRの伸び鈍化で時間外 −8%、MLQ.ai 11/30）、BE・NNE・PCVX も動いた（TradingView・Investing.com 11/30）。監視銘柄ではない。

## AMD（保有。ボリンジャーIII、買値549.97、終値427.78）
- 11/30 時間外 +0.5%（上記）。11/30 前日比 +0.8%、1週 +0.8%。他の半導体ほど戻っていない。
- 11/24 AMD −8%（Seeking Alpha 11/24「半導体・AIの反落」）。同日 Barron's 11/24「フアンの劇的な復帰で相場が意味を失った」。
- 11/12頃 William Blair が格上げ。2027年EPS予想を15.33→17.69ドルに引き上げ（TIKR・Stocktwits）。11/9 Oppenheimer が「Outperform」へ格上げ、当日 +8.5%（Finviz、日付は検索結果記載）。11/25 Motley Fool「過去最高値まで約57%の上げが必要」。
- 11/30 GuruFocus: AMD・NVIDIA がゲーム用GPUの供給を削減（メモリ価格上昇のため）。
- 決算: 次回 2027-02-02（scan.md）。公式発表の確認は未実施。
- 悪材料: 確認できず（11月の日付が確かな格下げは見つからなかった。日付不明の格下げ記事は採用しない）。

## SNDK（保有。ルール外、買値171.41、終値89.83）
- 11/30 時間外 −0.3%（上記）。1週 −18.8%（scan.md）。一方、見出しは11/27「SanDisk +10%」（Benzinga・24/7 Wall St.）、11/30「SanDisk +5%」（24/7 Wall St.）と上げを報じており、scan.md の前日比 −4.8% と食い違う。数値側（scan.md）を確認すること。
- 11/24 Yahoo Finance「Why Is Sandisk Stock Pulling Back Today?」、TradingView 11/24「+15%、アナリスト目標192%上」。
- 11/27 24/7 Wall St.: TrendForce が DRAM について警告したが、Micron・SK Hynix は上げた。
- 11/30 GuruFocus: Kioxia +12.4%（日経平均が6万円を回復、メモリ買い）。
- 11/5 に −22%（S&P500で最大の下げ、米データセンター規制強化の懸念。Simply Wall St、検索結果記載）。11/2 Fox Advisors が Equal-Weight へ格下げ（検索結果記載）。8分割は11/19〜20 に実施済み。
- 目標株価（分割前の値で表記、出典は検索結果）: Bernstein $3,000、Susquehanna $2,000、Evercore ISI $2,500。
- 決算: 次回 2027-02-10（scan.md）。
- 悪材料: あり（11/2 Fox Advisors の格下げ、11/5 の規制懸念による急落。いずれも検索結果記載）。

## テーマ全体の大きなニュース（直近1週間）
- 12/9 に Broadcom の決算（GuruFocus 11/30）。
- NVIDIA が自社株買いを拡大（Insider Monkey 11/30）。
- 韓国が AI人材の買収案件の合併審査を厳格化（PYMNTS 11/30）。F5 が イスラエルの Zenity を約10億ドルで買収交渉（Calcalist 11/30）。
- 米国株の23時間取引が12/7から開始（The Star Democrat・日経CNBC 11/30）。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: なし
- 1週で+5%以上のグループ: 半導体（+13.9%）、AIプラットフォーム・クラウド（+13.0%）、光・通信・ネットワーク（+10.6%）、AIサーバー・ストレージ・メモリ・端末（+9.7%）、半導体製造装置・材料・設計ソフト・計測（+9.6%）、データセンターの電力・冷却・部品・受託製造・建設（+8.9%）、AIソフト・セキュリティ・ITサービス（+7.2%）

## 0. 時間外（引け後）の値動き（2026-11-30 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| AMD | 保有 | 427.13 | 429.46（17:17 ET） | +0.5% |
| SNDK | 保有 | 89.73 | 89.42（17:18 ET） | -0.3% |

## 1. 市場全体（2026-11-30）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 11/30 Kiplinger | Stocks Close Out Volatile November With a Win: Stock Market Today
- 11/30 Investor's Business Daily | Stock Market Today: Stock Market News And Analysis
- 11/30 Business Insider | 'Smart Money' Stock Market Indicator Says Don't Buy the Dip in AI Stocks yet
- 11/30 Benzinga | Bitcoin Hits 2024 Low as Wall Street Buys Quantum Stocks - D-Wave Quantum (NASDAQ:QBTS)
- 11/30 TradingView | Nasdaq rises as AI stocks recover, but Wall Street remains set for November losses

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 11/30 The Motley Fool | Stock Market Today, Nov. 30: AI Stocks Rebound, but S&P 500 and Nasdaq Post Worst November Since 2008
- 11/30 Eurasia Business News | Stock Market Today, November 30, 2026: Tech Stocks Keep Regaining Ground
- 11/30 The Motley Fool | Stock Market Today, Nov. 30: Alphabet Jumps 7.35% as Investors Rotate Back Into AI-Linked Mega-Caps

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 11/30 読売新聞 | ＮＹ株ダウ５営業日続伸、終値４８ドル高の５万８２３ドル…ＡＩ関連銘柄を中心に買い広がる
- 11/30 Reuters | 米国株式市場＝続伸、ＡＩ関連株の回復続く アルファベットが高い
- 11/30 京都新聞デジタル | ＮＹ株５日続伸、４８ドル高
- 11/30 Yahoo!ニュース | 米国株式市場＝続伸、ＡＩ関連株の回復続く アルファベットが高い（ロイター）
- 11/30 47NEWS | 【速報】NY株5日続伸、48ドル高

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 11/30 MarketWatch | Chip stocks could be ‘stuck in limbo for a while.’ Here’s why.
- 11/30 Yahoo Finance | Memory chip stocks Micron, SK Hynix, and Sandisk extend gains ahead of Nvidia's Huang hearings
- 11/30 Seeking Alpha | 3 Stocks I'm Buying After Chip Stocks Tanked (NASDAQ:QQQ)
- 11/30 The Motley Fool | Not the Obvious AI Names. 2 Chip Stocks I'd Buy and Hold Through 2030.
- 11/30 Moomoo | Live Take | Chip Stocks Surge, but Nvidia Misses the Rally. What's Next?

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 11/30 Bloomberg.com | AI Debt Boom Has Upended Credit’s Playbook for Market Stress
- 11/30 Fortune | Who pays for the AI revolution?
- 11/30 Pensions & Investments | AI credit downgrades could raise pension liabilities — 3 ways sponsors can respond
- 11/30 24/7 Wall St. | Michael Burry Is Almost All Long, but He Wants You to Read This AI Debt Warning First
- 11/30 Investing.com | Equity rally faces a credit market test as AI spreads widen

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 11/30 日本経済新聞 | 米国株、よぎる「Xマスショック」の記憶 2018年株安と共通項多く
- 11/30 Yahoo!ニュース | 「株は怖い」と思っていた元専業主婦が、8年で資産4億円を築いた米国株の始め方（みんかぶマガジン）
- 11/30 日本経済新聞 | スペイン株に買い先行、安定政権の成立期待で 親企業政策の思惑
- 11/30 Infoseek | 【米国株23時間取引スタート】12月7日（月）から米国株情報を拡充
- 11/30 Infoseek | 前週比19.9%高でエヌビディア復活か。今週のフアンCEOの議会証言や米重要指標が年末相場の行方を左右する

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 11/30 TradingView | Stocks to watch after hours: BE, RBRK, and NNE
- 11/30 The Star Democrat | Nasdaq, NYSE moving to 23-hour, five-day stock market trading: 'Nearly continuous 23/5'
- 11/30 Investing.com | After-Hours Movers: BE, RBRK, PCVX
- 11/30 MLQ.ai | Rubrik raises its outlook but shares fall 8% after hours as ARR growth cools
- 11/30 The Globe and Mail | Energen Canada Inc (WATT-X) Stock Price and News
- 11/30 BigGo Finance | Foreign Investors Return to Taiwan Stocks, Ending 10-Day Selling Streak With NT$34.2 Billion Buying Spree; TSMC's 12-Day Selloff Halts as Local and Foreign Players Swap Financial Stocks
- 11/30 TradingView | Robinhood plans to launch weekend trading in stocks, ETFs from January - report

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 11/30 日経CNBC | 【米国株23時間取引スタート】12月7日（月）から米国株情報を拡充 米国株のマーケット情報をタイムリーに発信
- 11/30 BigGo ファイナンス | 米DAデビッドソン、ロブロックスを「買い」に格上げ－AIゲーム制作ツールを次の成長エンジンと評価
- 11/30 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | タクティル・システムズ・テクノロジー株、時間外取引で安定推移
- 11/30 BigGo ファイナンス | チャジ（霸王茶姬）、第3四半期の純収入25.1%増 尹登峰氏が世界CEOに就任
- 11/30 Yahoo!ファイナンス | アライアンス･バーンスタイン･米国成長株投信Dコース毎月決算型(為替ヘッジなし)予想分配金提示型の基準価額・投資信託情報
- 11/30 Yahoo!ファイナンス | 楽天・米国成長株式・プレミアム・インカム・ファンド(毎月決算型)【9I311258】：基準価格・投資信託情報
- 11/30 Yahoo!ファイナンス | (株)グローバルウェイ【3936】：今の株価の理由は？値動きの背景をAIが解説

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 11/30 Michigan Farm News | John Deere adds 'plant level crop intelligence' with acquisition of Orchard AI
- 11/30 www.calcalistech.com | F5 in talks to acquire Israeli AI security startup Zenity in deal valued at $1 billion
- 11/30 PYMNTS.com | South Korea Tightens Merger Oversight of AI Talent Acquisition Deals
- 11/30 Fortune | Targa aims to dominate the Permian to fuel the AI, LNG waves with $13 billion acquisition
- 11/30 Institute for Family Studies | STATE OF MONDAY: The AI Takeover Has Reached The Classroom
- 11/30 MedPage Today | Opinion | The Quiet Takeover of Peer Review
- 11/30 FXEmpire | S&P500: Tesla Merger Reports and Chip Gains Put 200-Day Moving Average in Focus
- 11/30 Barron's | Tesla and SpaceX Stocks Rise on Merger Chatter. Be Careful What You Wish For.

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-11-24〜2026-11-30 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 -4.8%、1週 -18.8%、時間外 -0.3%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/24 Yahoo Finance | Why Is Sandisk Stock Pulling Back Today?
- 11/24 TradingView | Sandisk Stock Jumps 15% as Wall Street Sees 192% Upside
- 11/27 Benzinga | SanDisk Stock Jumps Double Digits as Memory Names Roar Back
- 11/27 24/7 Wall St. | SanDisk Jumps 10% as Investors Return to Beaten-Down Memory Stocks; Micron and SK Hynix Rise 6% Despite TrendForce DRAM Warning

#### Yahooファイナンス
検索語: `SNDK`
- 11/30 24/7 Wall St. | SK Hynix Jumps 9%, Micron Surges 8% as Memory Rally Extends Ahead of Jensen Huang’s Congress Hearings; SanDisk Climbs 5%
- 11/30 GuruFocus.com | Kioxia Stocks Jump 12.38% as Nikkei Reclaims 60,000 on Memory Buying
- 11/30 Insider Monkey | 5 Best Data Storage Stocks To Buy for 2027

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 +0.8%、1週 +0.8%、時間外 +0.5%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/24 Barron's | AMD Stock Shows the Market Has Stopped Making Sense After Huang’s Dramatic Return
- 11/24 Seeking Alpha | Advanced Micro Devices falls 8% amid semiconductor and AI pullback (AMD:NASDAQ)
- 11/25 The Motley Fool | AMD Stock Would Need to Rise About 57% to Get Back to Its Record. History Says How Long Past Comebacks Took.
- 11/27 Yahoo Finance | Why Is Advanced Micro Devices Stock Rallying Today?

#### Yahooファイナンス
検索語: `AMD`
- 11/30 GuruFocus.com | AMD, Nvidia Reportedly Cut Gaming GPU Supply as Memory Costs Rise
- 11/30 GuruFocus.com | Broadcom Stocks Climb 4.40% as AI Chip Rebound Builds Before December 9 Results
- 11/30 Insider Monkey | 5 Best Stocks to Buy for 2027 According to Jim Simons’ Renaissance

## 4. 引けまでに大きく上げた銘柄（2026-11-24〜2026-11-30 の見出し）

### ALAB（Astera Labs, Inc.、半導体、前日比 +6.0%、1週 +21.6%、時間外 -0.4%）

#### Googleニュース
検索語: `Astera Labs stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/24 The Globe and Mail | Teradyne, Entegris, Penguin Solutions, Kulicke and Soffa, and Astera Labs stocks trade down, what you need to know
- 11/24 TIKR.com | Marvell Sinks 8%, Intel Down 6% as Chip Stocks Give Back Nvidia’s Record Huang Rally
- 11/25 Yahoo Finance | What Just Went Wrong With Astera Labs (ALAB)?
- 11/27 Seeking Alpha | Astera Labs climbs 9% amid broad rally in technology shares (ALAB:NASDAQ)

#### Yahooファイナンス
検索語: `ALAB`
- 11/26 24/7 Wall St. | Credo Technology Has Had a Wild Ride to a 25% Decline Year-to-Date: Two Wall Street Teams Target 190% Returns Moving Forward
- 11/26 Insider Monkey | Is Astera Labs, Inc. (ALAB) One of the Best Oversold AI Semiconductor Stocks to Buy?
- 11/26 Simply Wall St. | 3 AI Semiconductor Stocks Retail Investors Are Watching For Data Center Growth

### NVDA（NVIDIA Corporation、半導体、前日比 +1.4%、1週 +21.5%、時間外 -0.4%）

#### Googleニュース
検索語: `NVIDIA stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/24 Yahoo Finance | Nvidia stock falls after epic rally on Jensen Huang's return as CEO
- 11/24 The Guardian | Tech sell-off resumes as euphoria from Jensen Huang’s Nvidia return subsides | US markets
- 11/24 MarketWatch | Nvidia’s stock drops as these major questions loom over Jensen Huang’s return
- 11/30 Barron's | Nvidia Gets Another Trump Boost. It’s Not Enough to Overcome the Congressional Overhang.

#### Yahooファイナンス
検索語: `NVDA`
- 11/30 Insider Monkey | NVIDIA (NVDA) Is Expanding Its Buyback Program as AI Spending Drives Revenue Growth
- 11/30 Insider Monkey | Point72 Makes a Big Bet as NVIDIA (NVDA) Continues to Benefit from Strong AI Demand
- 11/30 Investor's Business Daily | Dow Jones Futures: Anthropic, Elon Musk-Led SpaceX, Tesla Rally; Nvidia's Jensen Huang Set To Testify

### MRVL（Marvell Technology, Inc.、半導体、前日比 +3.1%、1週 +18.5%、時間外 +1.1%）

#### Googleニュース
検索語: `Marvell stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/24 Investor's Business Daily | Generate A Return From Marvell Stock, Set For A Large Post-Earnings Swing
- 11/25 Benzinga | Marvell Stock Drops 8%: What's Happening?
- 11/27 Yahoo Finance | Why Is Marvell Technology Stock Surging Today?
- 11/30 TradingView | Marvell Technology stock nears death cross: will it crash after earnings?

#### Yahooファイナンス
検索語: `MRVL`
- 11/30 24/7 Wall St. | Applied Materials Is Up 32% This Year. Can AMAT Stock Get Back to $400?
- 11/30 Barrons.com | AppLovin Stock Defies a 2008-Style Tech Slump—and Could Gain More

### CRWV（CoreWeave, Inc.、AIプラットフォーム・クラウド、前日比 +8.6%、1週 +21.4%、時間外 -0.1%）

#### Googleニュース
検索語: `CoreWeave stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/24 Yahoo Finance | IREN Sinks 15%, CoreWeave Tumbles 14% as Neocloud Stocks Backtrack Monday’s Rally; Nebius Drops 13%
- 11/25 Benzinga | CoreWeave Stock Slides as AI Debt Fears Return After Huang Comeback, Bond Yield Tops 17%
- 11/25 MarketWatch | Oracle, CoreWeave and other tech stocks bounce back after selloff
- 11/30 Barron's | CoreWeave and Nebius Stocks Are Jumping. Why the Neoclouds Have More Hurdles to Clear.

#### Yahooファイナンス
検索語: `CRWV`
- 11/30 GuruFocus.com | CoreWeave Stocks Jump 8.36% as Neocloud Shares Rebound From AI Selloff
- 11/30 GuruFocus.com | Nebius Group Stocks Jump 7.47% as AI Cloud Names Bounce Back

### TSLA（Tesla, Inc.、AIプラットフォーム・クラウド、前日比 +3.4%、1週 +19.6%、時間外 -0.4%）

#### Googleニュース
検索語: `Tesla stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/24 Yahoo Finance | What Made Tesla Stock Jump On Monday?
- 11/30 Barchart.com | Why SpaceX Just Triggered HSBC Analysts to More Than Double Their Tesla Stock Price Target
- 11/30 Los Angeles Times | Tesla jumps on report of closer SpaceX tie-up, but deal risks remain
- 11/30 Electrek | Tesla (TSLA) jumps 16% as SpaceX merger rushes toward January

#### Yahooファイナンス
検索語: `TSLA`
- 11/30 AFP | US stocks climb as tech firms extend recovery
- 11/30 Investing.com | Tesla–SpaceX merger premium scenarios: what Tesla holders could gain
- 11/30 Investor's Business Daily | Tesla Upgraded For 'Speeding Toward A Merger' With SpaceX

### APP（AppLovin Corporation、AIプラットフォーム・クラウド、前日比 +2.4%、1週 +17.4%、時間外 +0.0%）

#### Googleニュース
検索語: `AppLovin stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/25 Quiver Quantitative | AppLovin Falls as AI-Sector Weakness and Deal Speculation Pressure Shares
- 11/25 TIKR.com | Snap Sinks 11% in a Week in a “Real Exodus Out of Tech Stocks.” S&P Just Raised Its Credit Rating
- 11/30 Barron's | AppLovin Stock Defies Tech Slump and Could Gain More
- 11/30 kalkine.com | Why AppLovin (NASDAQ:APP) Climbed on the S&P 500 as the Tech Rebound Spread

#### Yahooファイナンス
検索語: `APP`
- 11/26 Insider Monkey | AppLovin’s (APP) E-Commerce Bet Is Paying Off—And Ad Prices Prove It
- 11/26 TIKR | Ken Fisher and 5 Other Big Funds Sold Axon Enterprise Last Quarter, While 9 Bought. Who’s Right?
- 11/27 GuruFocus.com | Liftoff Mobile (LFTO) Stock Is Up 10.7% Today Without Company News
