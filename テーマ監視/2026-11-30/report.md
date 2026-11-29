# テーマ監視 2026-11-27

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -30.5%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -30.5%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 2つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） |  | +0.3% | 保有継続 |  | **【未判定】（）** |
| AMD | ボリンジャーIII | -22.8% | +0.1% | **売り** | 終値 424.54 が損切り価格 467.47 以下 | 【未判定】（） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

- 並びは上の「買う順番」の表と同じ（RSの高い順。勝率の高い順ではない）。注文の値段・株数・逆指値は上の表を見る。勝率・1回平均は、そのルールの過去の成績（後知恵なしの監視銘柄・2015年〜の全部の合図）。
- 空き枠: 3（同時保有4銘柄まで。保有2、うちルールの売り1）。著者が【様子見】の候補を見送るかはユーザーが決める。

| 順 | 銘柄 | ルール | 過去の勝率 | 過去の1回平均 | RS | 時間外 | ルールの判定 | 著者の判定 |
|---|---|---|---|---|---|---|---|---|
| 1 | AIZ | 順張り: 新高値（V2、担当: ミネルヴィニ） | 45% | +2.1% | 95 | — | 買い（翌日の寄り付き）（S2なら見送る形・記録だけ） | 【買い】（ミネルヴィニ） |

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 【ステージ3】（急騰後の30週線横ばい。第2章）[1, 2]。
2. **グループごとの局面**:
- 半導体｜ステージ3｜30週線横ばい[1, 2]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜30週線下落[2, 3]
- AIサーバー・ストレージ・メモリ・端末｜ステージ3｜30週線横ばい[1, 2]
- 光・通信・ネットワーク｜ステージ4｜30週線下落[2, 3]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜30週線下落[2, 3]
- AIプラットフォーム・クラウド｜ステージ3｜30週線横ばい[1, 2]
- AIソフト・セキュリティ・ITサービス｜ステージ2｜30週線上昇[2, 4]
3. **転換の兆し**: 出ている。3群が第4ステージ転落（第3・7章）[5, 6]、対市場RS弱化（第4章）[7, 8]。50日線や40%基準はマニュアルに規定なし[9]。
4. **テーマの外**: 判定不能（ヒートマップ省略のため）[10]。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_ミネルヴィニ_prompt_1

## AIZ
1. **投資判断**: 【買い】（新高値更新で禁止事項なし）
2. **止める理由の確認**:
   - 本が禁じる形・状況｜なし｜第2ステージ新高値（第5・10章）
   - 避けるべき時期（決算など）｜なし｜次回決算74日後（第7・13章）
   - 悪材料｜なし｜悪材料なし（第7・8章）
3. **現状パターンと価格**:
   - `現状パターン: A（直前高値上抜け）`
   - `本日の発注: 翌日の寄り付きで成行`
4. **注意点**: 15%損切りは本の上限10%超のため損失管理に注意（第13章）

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 86、取得不可: SNDK）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | +0.6% | -19.2% | -8.8% | 2位 | 19% | 横ばい（-16.3%、+2.5%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | -2.2% | -16.9% | -19.6% | 7位 | 0% | 下落（-21.4%、-0.6%） |
| AIサーバー・ストレージ・メモリ・端末 | 8 | +1.4% | -26.3% | -18.0% | 5位 | 25% | 横ばい（-11.7%、+4.1%） |
| 光・通信・ネットワーク | 9 | -0.8% | -11.7% | -18.1% | 6位 | 11% | 下落（-16.5%、-0.6%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | -1.2% | -7.6% | -9.3% | 3位 | 16% | 下落（-12.4%、-0.8%） |
| AIプラットフォーム・クラウド | 11 | +0.8% | -7.0% | -4.6% | 1位 | 27% | 横ばい（-9.5%、+0.2%） |
| AIソフト・セキュリティ・ITサービス | 14 | +4.9% | -15.7% | -11.1% | 4位 | 29% | 上昇（+1.5%、+3.5%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **横ばい**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 728.32、100日線 757.43、20日前の線 757.59。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 9186.71、直近60取引日の最高値 13217.82 から -30.5%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-11-13〜2026-11-27）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 63件 | 4件 | 4.2 | 8件（0.5） | **悪いニュースが続いている** |
| AIサーバー・ストレージ・メモリ・端末（9） | 22件 | 1件 | 2.6 | 35件（3.9） | **良いニュースが多い** |
| 光・通信・ネットワーク（9） | 2件 | 9件 | 1.2 | 6件（0.7） |  |
| AIプラットフォーム・クラウド（11） | 8件 | 3件 | 1.0 | 2件（0.2） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 3件 | 5件 | 0.9 | 8件（0.9） |  |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 1件 | 4件 | 0.3 | 4件（0.2） |  |
| AIソフト・セキュリティ・ITサービス（14） | 1件 | 2件 | 0.2 | 6件（0.4） |  |

印のグループ（半導体）の最近の見出し: 2026-11-28 Nvidia (NASDAQ:NVDA) Lands on S&P Downgrade Watch Over Board Oversight（kalkine.com）／2026-11-27 Chip stocks lead a Black Friday rally, but Nvidia misses out: AlphaCheck（Yahoo Finance）／2026-11-27 World in Brief: the ECB picks its next president; S&P puts Nvidia on downgrade watchlist（The Economist）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-11-27 Analysts Upgrade Nvidia and Alphabet, Downgrade Microsoft and Sandisk（www.tokenpost.com）／2026-11-27 Didn’t Upgrade To Apple’s M6 MacBook Pro Yet? Your Patience Has Been Rewarded With Amazon’s $250 Discount On Models With Up To 32GB Unified RAM & 1TB SSD（Wccftech）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -30.5%（−15%以下が条件）、●A 前の1年の上げ +100.1%（+80%以上）、・B 雇用の伸び 137千人/月（2026-10まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝2つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -10.5%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 19%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Discount Stores | +4.6% | +12.9% | +24.2% | +17.2% | +27.4% |
| 2 | Advertising Agencies | +5.4% | +39.7% | +18.8% | -23.9% | -20.5% |
| 3 | Medical Distribution | +2.6% | +11.7% | +16.8% | +39.4% | +14.9% |
| 4 | Lodging | +2.0% | +7.5% | +15.5% | +12.4% | +30.8% |
| 5 | Insurance - Diversified | +1.7% | +6.6% | +13.0% | +20.6% | +13.8% |
| 6 | Household & Personal Products | +3.8% | +7.4% | +12.3% | +19.1% | +14.2% |
| 7 | Consumer Electronics | +2.7% | +4.4% | +12.1% | +15.2% | +27.8% |
| 8 | Medical Care Facilities | +7.2% | +4.5% | +11.5% | +27.7% | +10.4% |
| 9 | Insurance - Reinsurance | +2.7% | +8.0% | +11.1% | +31.5% | +38.8% |
| 10 | Apparel Manufacturing | +6.7% | +9.1% | +11.0% | +2.5% | +10.0% |
| 11 | Home Improvement Retail | +7.7% | +15.3% | +10.6% | +13.0% | +1.8% |
| 12 | Textile Manufacturing | +2.2% | +5.4% | +10.5% | +1.9% | +34.8% |
| 13 | Waste Management | +3.2% | +6.4% | +10.4% | +20.8% | +10.8% |
| 14 | Auto Manufacturers | +5.9% | +0.5% | +10.4% | -6.6% | -4.3% |
| 15 | REIT - Hotel & Motel | +2.1% | +1.0% | +10.3% | +19.5% | +47.5% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 131位、Semiconductor Equipment & Materials 137位、Computer Hardware 141位、Communication Equipment 121位、Electronic Components 124位、Software - Infrastructure 95位、Software - Application 120位、Internet Content & Information 118位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| COHR | 光・通信・ネットワーク | +14.1% | 0.8倍 | 223.79 | 下 | 19 | 下げ |
| ALAB | 半導体 | +8.7% | 0.7倍 | 206.84 | 下 | 49 | 下げ |
| LITE | 光・通信・ネットワーク | +8.0% | 0.5倍 | 514.63 | 下 | 11 | 下落相場 |
| STX | AIサーバー・ストレージ・メモリ・端末 | +7.9% | 0.5倍 | 509.66 | 下 | 35 | 下落相場 |
| MU | 半導体 | +7.6% | 0.9倍 | 646.95 | 下 | 95 | 下げ |
| MRVL | 半導体 | +7.3% | 0.7倍 | 140.54 | 下 | 60 | 下げ |
| WDC | AIサーバー・ストレージ・メモリ・端末 | +7.2% | 0.5倍 | 292.11 | 下 | 25 | 下落相場 |
| DELL | AIサーバー・ストレージ・メモリ・端末 | +6.7% | 1.1倍 | 316.96 | 下 | 97 | 下げ |
| ANET | 光・通信・ネットワーク | +6.5% | 0.6倍 | 174.73 | 下 | 68 | 下げ |
| QCOM | 半導体 | +6.3% | 0.7倍 | 179.27 | 上 | 55 | レンジ |
| SHOP | AIソフト・セキュリティ・ITサービス | +6.3% | 0.7倍 | 141.78 | 下 | 42 | 下げ |
| ARM | 半導体 | +6.2% | 0.5倍 | 171.55 | 下 | 18 | 下落相場 |
| ON | 半導体 | +6.0% | 0.6倍 | 66.24 | 下 | 24 | 下げ |
| MPWR | 半導体 | +5.9% | 0.6倍 | 1265.02 | 下 | 57 | レンジ |
| CIEN | 光・通信・ネットワーク | +5.7% | 0.5倍 | 256.58 | 下 | 6 | 下落相場 |
| SWKS | 半導体 | +5.7% | 0.4倍 | 86.66 | 上 | 95 | 上げ |
| INTC | 半導体 | +5.4% | 0.6倍 | 57.40 | 下 | 21 | 下落相場 |
| APP | AIプラットフォーム・クラウド | +5.3% | 0.5倍 | 399.21 | 上 | 27 | 上げ |
| NBIS | AIプラットフォーム・クラウド | +5.3% | 0.8倍 | 89.46 | 下 | 2 | 下落相場 |
| PLTR | AIプラットフォーム・クラウド | +5.2% | 0.6倍 | 172.17 | 下 | 52 | 下げ |
| TSLA | AIプラットフォーム・クラウド | +5.2% | 0.7倍 | 400.00 | 上 | 46 | 上げ |
| TER | 半導体製造装置・材料・設計ソフト・計測 | +5.1% | 0.7倍 | 222.96 | 下 | 6 | 下落相場 |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

| 銘柄 | 種類 | 前日比 | 出来高（50日平均の倍） | RS | 終値 |
|---|---|---|---|---|---|
| REGN | 1年の高値更新 | +1.0% | 0.6倍 | 96 | 992.14 |
| AIZ | 1年の高値更新 | +0.8% | 0.4倍 | 95 | 328.18 |
| ADP | 1年の高値更新 | +0.9% | 0.4倍 | 94 | 319.43 |
| EG | 1年の高値更新 | +0.5% | 0.5倍 | 94 | 436.00 |
| PTC | 1年の高値更新 | +0.4% | 0.3倍 | 93 | 196.85 |

- ほかに1銘柄: MAS（1年の高値更新、RS 92）

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.4125 | 取得不可 | | | | | |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 424.54 | -22.8% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 581.50（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-11-25の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

パターン: A＝最新の足で採用ルールの条件が成立（押し目・ミネルヴィニ・新高値V2は翌日の寄り付きで成行、急落の底は合図の日の終値の2%下に指値で3取引日待つ。2026-11-03 ユーザー採用）。条件の成立が目前の銘柄（B）は、予約の注文をやめたので節6-3に参考として出す（2026-10-25 ユーザー決定）。

| 銘柄 | グループ | パターン | 種類 | ルールの過去の成績 | 終値 | 前日比 | RS | 50日線の傾き | 局面 | 当てはまった条件 | 次回決算予定日 | 注文の目安 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AIZ | テーマの外（Insurance - Property & Casualty） | A | 順張り: 新高値（V2、担当: ミネルヴィニ） | 1位（勝率45%・1回平均+2.1%） | 328.18 | +0.8% | 95 | +4.6% | 上昇相場 | テーマの外の強い銘柄のRS上位10以内（6位）、トレンドテンプレート8条件、RS 95（≧90）、終値が直前20日の最高値（終値）325.73を上回る、上げ下げの出来高比（50日）1.45（≧1.3）、終値が直前2年の最高値327.74以上（上値のレジスタンスなし） | 2027-02-09（74日後） | 翌日の寄り付きで買い。損切り: 買値の15%下。手じまい: 引けで50日線を割った翌日の寄り付き。**株数の目安: 7株**（2,384ドル÷328.18。今日の終値。寄り付きの値段で変わる）、購入金額 約2,297ドル |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

- 2倍ETF: 2倍ETFがある銘柄（ユーザーがムームー証券で買えることを確認した38銘柄のうち、目減りが年15%未満のもの）は、株の代わりに2倍ETFを買う（2026-10-04 ユーザー決定。`バックテスト結果/2倍ETFを使う決まり.md`。年率 約27%→約33%、確定した損益だけの最大下落率 約30%→約31%、含み損込みは約33%→約45%）。買う金額は株と同じ（資金の25%）。合図・損切り（元の株の買値の15%下＝ETFでは約30%下）・手じまいはすべて元の株の値段で判定する。指値・逆指値はETFの値段に直して置く。どのETFかは `新分析ツール/2倍ETFの対応表.json`（売買代金が1日500万ドル以上で、直近1年の目減りが一番小さいもの）。**2倍ETFで買うのは、S&P500が20週線（100日線）で「上昇」の局面のときだけ。横ばい・下落の局面では元の株で買う**（案1、2026-10-13 ユーザー採用。買う日に決め、買った後は局面が変わってもそのまま持つ。`バックテスト結果/流れ（市場の局面）を使う形.md`）。

- ルールの過去の成績: 今の売りのルールで、後知恵なしの監視銘柄・2015年〜の全部の合図の1回ごとの成績（2026-10-02計算、`新分析ツール/バックテスト結果/ルールごとの成績.md`）。順位は1回平均（1回の売買で平均いくら増えるか）の順。表はパターン（A→B）ごとに、この順位の良い順に並べた（表示の順番だけ。買う順番・件数の上限は変えていない。候補の選び方を変えても成績は変わらなかったため。2026-10-02 ユーザーの指示）。著者には渡さない。

- 悪いニュースが続いているグループ（半導体）の候補（記録だけ。売買のルールは変えない。著者には渡さない）: なし

- 候補の数: 空き枠3（同時保有4銘柄まで。保有2、うち今日ルールの売りが成立1）＋予備2件まで表に出した（2026-10-25 ユーザー決定）。省いた候補はない。

- テーマの外の候補（グループが「テーマの外」）: 監視銘柄の候補で枠が埋まらないときに使う（監視銘柄の候補を先に買う）。S&P500の今の構成銘柄のうち監視銘柄でない銘柄から、RS≧90・30週線が上向きで終値がその上・業種の3カ月の強さが上位20%の18銘柄を調べ、空き枠2つ分まで出した。バックテストでは、テーマの外の強い銘柄で空き枠を埋めると、テーマが弱い時期の成績が支えられた（`バックテスト結果/半導体・AIに特化した場合.md`。2026-10-01 ユーザー決定）。

- RS≧80の押し目（ボリンジャーIII）は、バックテストで成績がより安定していた（PF3.27、最大下落20%）。

## 6-2. 参考: ワインスタイン10週の合図（売買には使わない・著者には送らない）

後知恵なしのバックテストで、今の4つのルールに加えると年率が下がった（27.1%→22.9〜26.3%。`バックテスト結果/ワインスタイン10週を加えるか.md`）ため、2026-10-04 から参考の表示だけにした（ユーザー決定）。強い銘柄が10週の高値に近づいている、という事実として見る。

| 参考の銘柄 | グループ | パターン | 種類 | 終値 | 前日比 | RS | 当てはまった条件 |
|---|---|---|---|---|---|---|---|
（Bは監視銘柄を先に、RSの高い順に10件まで。ほかに5件）

| MSI | 光・通信・ネットワーク | B | 予約: ワインスタイン（10週の高値の手前） | 544.83 | +0.7% | 91 | 直前10週の高値548.29まで0.6%、10週線が上向き |
| AAPL | AIサーバー・ストレージ・メモリ・端末 | B | 予約: ワインスタイン（10週の高値の手前） | 358.54 | +0.8% | 85 | 直前10週の高値360.83まで0.6%、10週線が上向き |
| TSLA | AIプラットフォーム・クラウド | B | 予約: ワインスタイン（10週の高値の手前） | 400.00 | +5.2% | 46 | 直前10週の高値414.23まで3.6%、10週線が上向き |
| TEL | データセンターの電力・冷却・部品・受託製造・建設 | B | 予約: ワインスタイン（10週の高値の手前） | 217.82 | +3.0% | 43 | 直前10週の高値229.15まで5.2%、10週線が上向き |
| IBM | AIプラットフォーム・クラウド | B | 予約: ワインスタイン（10週の高値の手前） | 248.08 | +1.9% | 29 | 直前10週の高値258.09まで4.0%、10週線が上向き |
| APP | AIプラットフォーム・クラウド | B | 予約: ワインスタイン（10週の高値の手前） | 399.21 | +5.3% | 27 | 直前10週の高値418.77まで4.9%、10週線が上向き |
| BBY | テーマの外（Specialty Retail） | B | 予約: ワインスタイン（10週の高値の手前） | 104.18 | +1.6% | 97 | 直前10週の高値106.83まで2.5%、10週線が上向き |
| CAH | テーマの外（Medical Distribution） | B | 予約: ワインスタイン（10週の高値の手前） | 282.86 | -0.0% | 94 | 直前10週の高値286.29まで1.2%、10週線が上向き |
| TRV | テーマの外（Insurance - Property & Casualty） | B | 予約: ワインスタイン（10週の高値の手前） | 407.29 | +0.1% | 93 | 直前10週の高値418.00まで2.6%、10週線が上向き |
| LH | テーマの外（Diagnostics & Research） | B | 予約: ワインスタイン（10週の高値の手前） | 370.42 | +0.4% | 93 | 直前10週の高値374.38まで1.1%、10週線が上向き |


## 6-3. 参考: 条件の成立が目前の銘柄（予約は注文しない・著者には送らない）

2026-10-25 ユーザー決定: 予約（逆指値・指値）の注文はやめ、参考の表示だけにする。毎朝のツールと同じ条件・値段で予約の約定をバックテストに入れると、どの形も年率が下がった（後知恵なし 35.7%→30.7〜34.2%、87銘柄 45.6%→34.2〜42.6%。`バックテスト結果/点検_2026-10-25/`）。引けで条件がそろえば、翌朝の節6に買いの候補（A）として出る。各ルールでRSの高い順に2件まで。

| 参考の銘柄 | グループ | 種類 | 終値 | 前日比 | RS | 当てはまった条件 | 条件がそろう目安の価格（注文はしない） |
|---|---|---|---|---|---|---|---|
| CEG | データセンターの電力・冷却・部品・受託製造・建設 | ボリンジャー メソッドIII（%bが0.05未満に近い） | 238.10 | +1.2% | 7 | %b=0.163（0.05まであと少し）、21日II%=+0.008（>0） | 231.34（この値より下で引けると翌朝の買いの候補（A）。目安） |


# ニュース（サブエージェントの調査）

# ニュース調査（2026-11-27の引け時点。調査日 2026-11-29）

## 引け後・時間外の材料
- ACN: 時間外 +7.7%（引け225.64→243.00）。原因の見出しは見つからなかった（headlines.mdのACN見出しは11/21〜11/26でいずれも時間外に触れていない。「Accenture stock after hours」「shares jump extended trading」で検索したが11/27の記事なし）。参考: 11/21 Kalkine「AI disruption fears で2度急落した後に+3%」。
- AMD（保有）: 時間外 +0.1%（422.90）。材料の見出しは見つからなかった。参考: 11/27 Yahoo Finance「Why Is Advanced Micro Devices Stock Rallying Today?」。
- SNDK（保有）: 時間外 +0.3%（85.40）。材料の見出しは見つからなかった。
- AIZ（候補）: 時間外の値段を取れなかった。
- 時間外±5%以上の監視銘柄は ACN のみ。ほかの大きな時間外の動きは headlines.md に見当たらない。

## テーマ全体が大きく上げた日のきっかけ（4節で3銘柄以上が+5%以上、22銘柄）
- 見出しで確認: 11/27 Reuters「Wall Street ends higher as battered AI stocks gain in volatile week」／Reuters日本語「主要3指数軒並み上昇、AI関連株に買い戻しの動き」／Motley Fool「S&P 500 Posts Best Week in 19 Months as AI Stocks Rebound」／Globe and Mail「Chip Stocks Rebound Sharply on Broad AI Enthusiasm」。
- 光学部品: 11/27 Yahoo Finance「Coherent Jumps 12% as Optical Stocks Rebound From Wednesday's AI Selloff; Applied Optoelectronics and Lumentum Rise 7%」（水曜11/25のAI株の売りからの戻り）。
- メモリ・ストレージ: 11/27 Benzinga「SanDisk Stock Jumps Double Digits as Memory Names Roar Back」、GuruFocus「SanDisk Stocks Jump 12.85% After Kioxia and Nvidia Stretch GPU Memory With SSDs」、StreetInsider「Seagate stock jumps on analyst upgrade, oversold bounce」、24/7 Wall St.「SanDisk Jumps 10%…Micron and SK Hynix Rise 6% Despite TrendForce DRAM Warning」、11/27 tokenpost「Analysts Upgrade Nvidia and Alphabet, Downgrade Microsoft and Sandisk」。
- 11/27 Yahoo Finance(AlphaCheck)「Chip stocks lead a Black Friday rally, but Nvidia misses out」。11/27 Yahoo「Nasdaq Black Friday（短縮取引）で戻り」。11/27 CNBC「中国の半導体株が過去最大の1日上昇、北京が市場支援を示唆」。
- MRVL +7.3%: 11/27 Yahoo Finance「Why Is Marvell Technology Stock Surging Today?」（中身は未確認）。11/25 Benzinga「Marvell Stock Drops 8%」、11/24 Globe and Mail「Why Marvell stock is nosediving」の後の戻り。

## 直近の下げの背景（見出しで確認。参考）
- 市場: 11/28 Yahoo Finance「The Stock Market Just Dropped Into a Correction」（調整局面入りとの見出し）。11/27 野村證券「11月"ダブルショック"をどう見るか 日米株価急落の背景」（呼び名: 「ダブルショック」。中身は未確認）。
- 信用: 11/27 Benzinga「Michael Burry…Nvidia, Oracle and Meta Face Surging Debt Insurance Costs」、BigGo「Compute Debt Yields Surge to 16.9%」、KuCoin「CoreWeave Bonds Collapsed to Record Lows」、BeInCrypto「AI Debt Is Mispriced Like 2007 Subprime」。
- Nvidia: 11/27 The Economist「S&P puts Nvidia on downgrade watchlist」、11/28 kalkine「Nvidia Lands on S&P Downgrade Watch Over Board Oversight」、11/27 野村證券「エヌビディア、好決算でも時間外で株価下落」。
- 11/28 TradingKey「AMD Beat on Revenue, Profit, and Guidance — So Why Did the Stock Drop 7%?」。

## AMD（保有）
- 11/23 Benzinga「Why Is AMD Stock Surging on Monday?」、11/24 Barron's「AMD Stock Shows the Market Has Stopped Making Sense After Huang's Dramatic Return」、11/27 Yahoo Finance「Why Is AMD Stock Rallying Today?」。前日比+4.6%、1週−13.2%。
- 決算: 直近（2026年11月3日発表、Q3）EPS Beat（非GAAP $2.09、予想 $1.94）、売上 Beat（$13.38B、予想比約+2%）、ガイダンス 上回る（Q4売上 $17B±3%、予想 約$16.3Bを約4%上回る。2027年は売上80%超の成長を見込むと発言）。出典: Zacks／Nasdaq／Finviz 11/3〜11/4。
- 予想の修正（直近30日）: 確認できず（格付け変更の見出しも確認できず）。
- 悪材料: 確認できず（11/4に決算後+約8%の後、11/21までに大きく下げた理由は見出しで未確認）。

## SNDK（保有）
- scan.mdでは終値が取得不可。headlinesの引け値は85.14、11/27に+10〜13%（Benzinga、GuruFocus、24/7 Wall St.）。11/24 Zacks「Plunges 44% in a Month」、11/24 Yahoo「Why Is Sandisk Stock Pulling Back Today?」。
- 11/27 tokenpost「Analysts…Downgrade Microsoft and Sandisk」（Sandiskの格下げの見出し。内容・会社名は未確認）。
- 決算: 直近の発表日・Beat/Missは検索で確認できず（取得不可）。予想の修正（直近30日）: 確認できず。
- 悪材料: 確認できず（11/27のtokenpostの格下げの見出しのみ。詳細は未確認）。

## AIZ（候補）
- 11/25 Investing.com「Assurant stock hits all-time high at 327.03 USD」。11/23 Motley Fool「Assurant: 3 Key Takeaways for Long-Term Investors」。11/24 Business Wire（下取りスマホの調査）。
- 決算: 直近（2026年11月3日発表、Q3）EPS Beat（調整後 $6.15〜6.46、予想 約$4.7）、売上 Beat、ガイダンス 上回る（通期見通しを3四半期連続で上方修正、自社株買い$350M）。出典: StockStory／Finviz／247WallSt 11/3〜11/4。
- 予想の修正（直近30日）: 確認できず（格上げ・格下げの見出しなし）。
- 次回決算日: scan.mdは2027-02-09。公式発表は確認できず。
- 悪材料: 確認できず。

## 候補・テーマ外の注目銘柄（4-2節）
- REGN、ADP、EG、PTC（1年の高値更新）: headlines.mdに見出しなし。個別の原因は調べていない（取得不可）。AIZは上記。

## テーマ全体のニュース（直近1週間）
- AI株の売り（11/25水曜）と11/27の戻り、信用（AIデット）の不安、NvidiaへのS&Pの格下げ監視（11/27〜28）。輸出規制・大手の設備投資計画に関する見出しは見つからなかった。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: なし
- 1週で+5%以上のグループ: なし

## 0. 時間外（引け後）の値動き（2026-11-27 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| ACN | 監視 | 225.64 | 243.00（16:44 ET） | **+7.7%** |
| SNDK | 保有 | 85.14 | 85.40（16:59 ET） | +0.3% |
| AMD | 保有 | 422.64 | 422.90（16:59 ET） | +0.1% |
- 時間外の値段を取れなかった保有・候補: AIZ

## 1. 市場全体（2026-11-27）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 11/27 Nasdaq | Bell Ringing Ceremony
- 11/27 Reuters | Wall Street ends higher as battered AI stocks gain in volatile week
- 11/27 Spectrum News | Stocks jump to close out an erratic week that was also Wall Street's best in more than a year
- 11/27 AP News | How major US stock indexes fared Friday 11/27/2026
- 11/27 Barron's | Is the Stock Market Open Today? Here Are the Trading Hours for Black Friday.

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 11/27 Investor's Business Daily | Stock Market Today: Stock Market News And Analysis
- 11/27 Eurasia Business News | U.S. Stock Market Today, November 27, 2026: Tech Rebounds in Shortened Black Friday Session
- 11/27 The Motley Fool | Stock Market Today, Nov. 27: S&P 500 Posts Best Week in 19 Months as AI Stocks Rebound
- 11/27 Traders Union | U.S. stock market today: Nasdaq futures lead gains ahead of Black Friday session
- 11/28 Yahoo Finance | The Stock Market Just Dropped Into a Correction. History Is Crystal Clear About What Happens Next.

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 11/27 Reuters | 米国株式市場＝主要3指数軒並み上昇、ＡＩ関連株に買い戻しの動き | ロイター
- 11/27 野村證券 | エヌビディア、好決算でも時間外で株価下落 米国株式市場への影響と今後の注目点 野村證券・村山誠
- 11/27 大分合同新聞 | ＮＹ株続伸、５９１ドル高
- 11/27 株探 | 米国株式市場は上昇、AI回復や年末商戦への期待が支援／海外市場動向

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 11/27 CNBC | Chinese chip stocks notch biggest ever one-day gains as Beijing signals broader market support
- 11/27 Investing.com | AI Chip Stocks Swung Wildly—While Warren Buffett’s Apple Climbed 26%
- 11/27 The Globe and Mail | Stock Market Today, Nov. 27: Chip Stocks Rebound Sharply on Broad AI Enthusiasm
- 11/28 Yahoo Finance | 2 Stocks to Buy in the AI Chip Stock Sell-Off and Hold for 5 Years

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 11/27 Benzinga | Michael Burry Shares Stark Warning About AI Boom, as Nvidia, Oracle and Meta Face Surging Debt Insurance Costs
- 11/27 BigGo Finance | Compute Debt Yields Surge to 16.9%, AI Credit Market Sounds Default Alarm
- 11/27 BeInCrypto | Michael Burry Flags Report Warning AI Debt Is Mispriced Like 2007 Subprime
- 11/27 KuCoin | Why CoreWeave Bonds Collapsed to Record Lows Amid Renewed AI Debt Fears
- 11/27 Crypto Briefing | Goldman calls credit a ‘three-speed market’ as CCC spreads top 1,200bps

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 11/27 野村證券 | 11月“ダブルショック”をどう見るか 日米株価急落の背景と今後の見通し 野村證券・池田雄之輔
- 11/27 野村證券 | 「リバーサルのリバーサル」も完全には元に戻らず 日経平均株価の高値奪回には1年程度かかる傾向 野村證券ストラテジストが解説 | NOMURA ウェルスタイル – 野村の投資＆マネーライフ
- 11/27 ウォーカープラス | 株価暴落のリスクを抑える金(ゴールド)への資産配分を考える
- 11/27 野村證券 | 金利上昇懸念で不動産株が急落 行き過ぎ感も、銀行株には追い風期待 野村證券ストラテジストが解説
- 11/28 Yahoo!ニュース | 新NISAで米国株の投資信託を購入！ 株価が上がって喜んでいたのに、口座を確認するとまさかの「含み損」…。さらに「全世界株式なら安心」と思っていたのに、こちらも円高の影響を受けると知ってショック！ 円高・円安が新NISAの運用成績に与える影響とは？ (ファイナンシャ

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 11/27 ChartMill | After-Hours Market Movers for Nov. 27, 2026
- 11/27 Benzinga | BigBear.ai Stock Surges on Tech Rebound, Then Slips After Hours: What's Happening?
- 11/27 kalkine.com | Paysafe (NYSE:PSFE) Stock: After-Hours Jump Caps a Whipsaw Session
- 11/27 kalkine.com | Why Did Churchill Downs (NASDAQ:CHDN) Slip After Hours Following a Daytime Gain?
- 11/27 CNN | SNDK Stock Quote Price and Forecast
- 11/27 CNN | NVDA Stock Quote Price and Forecast
- 11/27 CNN | symbol__ Stock Quote Price and Forecast
- 11/28 TradingKey | AMD Beat on Revenue, Profit, and Guidance — So Why Did the Stock Drop 7%?

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 11/27 株探 | 日経平均は大幅続伸、欧州株高を追い風に半導体株に買い／相場概況
- 11/27 野村證券 | 決算発表直後に上昇したTOPIX100構成銘柄は？ 株価騰落率TOP20（2026年9-11月発表分） 野村證券・滝沢弘量
- 11/27 BigGo ファイナンス | 米ロケット・ラボ、2026年22回目のエレクトロン打ち上げで記録更新、時間外取引で上昇
- 11/27 みんかぶ FX/為替 | AI関連の買いが目立つ＝米国株序盤
- 11/27 BigGo ファイナンス | 2027年3月期 第2四半期決算説明会
- 11/28 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | マーベル・テクノロジー・グループの株価が本日急騰した理由
- 11/28 株探 | 国内株式市場見通し：AI・半導体関連株リバウンドの持続性はエヌビディアがカギ握る

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 11/27 AI: Reset to Zero | AI: SpaceX + Tesla, the Mega-Merger Roadmap. AI-RTZ #1283
- 11/27 MLex | China's Liaoning Province explores AI tools for merger reviews
- 11/27 Seeking Alpha | CrowdStrike: The $44B Zscaler Merger Unlocks An Agentic AI Powerhouse (NASDAQ:CRWD)
- 11/27 Reinsurance News | Oliver Wyman to acquire technology consulting firm Synpulse
- 11/27 Fruitnet | John Deere boosts horticulture capabilities with AI acquisition
- 11/27 Forbes | Braves Acquire Dodgers, Cubs Castoff After Poor Season
- 11/28 Latin Times | Amazon Agrees to Acquire Decart AI Technology in Deal Reportedly Valued at $7.5 Billion
- 11/28 Smartkarma | Compute AI Acquisition (CAAI US) — Stock Analysis, Research, Financials & Analyst Views

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-11-21〜2026-11-27 の見出し）

### SNDK（Sandisk Corporation、保有、時間外 +0.3%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/24 Yahoo Finance | Why Is Sandisk Stock Pulling Back Today?
- 11/24 Zacks Investment Research | Sandisk Plunges 44% in a Month: Buy, Sell or Hold the Stock?
- 11/27 Benzinga | SanDisk Stock Jumps Double Digits as Memory Names Roar Back

#### Yahooファイナンス
検索語: `SNDK`
- 11/27 Barrons.com | Review & Preview: Gratitude Trade
- 11/27 GuruFocus.com | SanDisk Stocks Jump 12.85% After Kioxia and Nvidia Stretch GPU Memory With SSDs
- 11/27 Investor's Business Daily | Stock Market Today: Indexes Log Best Thanksgiving Week In 18 Years

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 +4.6%、1週 -13.2%、時間外 +0.1%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/23 Trefis | Why Did AMD Stock Move?
- 11/23 Benzinga | Why Is AMD Stock Surging on Monday?
- 11/24 Barron's | AMD Stock Shows the Market Has Stopped Making Sense After Huang’s Dramatic Return
- 11/27 Yahoo Finance | Why Is Advanced Micro Devices Stock Rallying Today?

#### Yahooファイナンス
検索語: `AMD`
- 11/28 Simply Wall St. | Why Is Advanced Micro Devices (AMD) Powering A New U.S. AI Factory?
- 11/28 TIKR | Bloom Energy Rose Nearly 7% as AI Stocks Rebounded. Here’s the Oracle Number That Matters
- 11/28 TIKR | Intel Is Up 56% in a Year but 59% Off Its June High: Sell, or Load Up?

### AIZ（Assurant, Inc.、候補）

#### Googleニュース
検索語: `Assurant stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/25 Investing.com India | Assurant stock hits all-time high at 327.03 USD By Investing.com
- 11/25 Investing.com India | Assurant Inc stock hits 52-week low at 16.0 USD By Investing.com
- 11/25 TradingView | RDN Stock Near 52-Week High, Trading at a Discount: Time to Buy?
- 11/27 TradingView | Here's Why Investors Should Stay Neutral on AON Stock for Now

#### Yahooファイナンス
検索語: `AIZ`
- 11/23 Motley Fool | Assurant: 3 Key Takeaways for Long-Term Investors
- 11/24 Business Wire | Smartphones Are Worth More at Trade-In Than a Year Ago, Assurant Report Finds

### ACN（Accenture plc、AIソフト・セキュリティ・ITサービス、前日比 +0.6%、1週 +10.6%、時間外 +7.7%）

#### Googleニュース
検索語: `Accenture stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/21 Kalkine | Why Is Accenture (NYSE:ACN) Stock Up 3% in US Trading After Two Sharp Drops on AI Disruption Fears?
- 11/24 MarketWatch | Accenture PLC Cl A stock outperforms competitors on strong trading day
- 11/24 Simply Wall St | Accenture (NYSE:ACN) Aktienprognose & Analystenschätzungen
- 11/26 Yahoo Finance | Accenture PLC (ACN) is Attracting Investor Attention: Here is What You Should Know

#### Yahooファイナンス
検索語: `ACN`
- 11/24 GuruFocus.com | Leidos (LDOS) Stock Is Up 5.0% Today Without Company News
- 11/25 GlobeNewswire | Global Risk Advisory Services Market Report 2026 | Capitalize on 11.2% CAGR to $151.31 Billion by 2030 as Accenture, Deloitte, KPMG and Aon Accelerate Cyber Risk Innovation
- 11/25 PR Newswire | Indian startup Intrinsic Foundries crowned winner of L'Oréal's 2026 Big Bang Beauty Tech Innovation Program; Hector earns Special Mention

## 4. 引けまでに大きく上げた銘柄（2026-11-21〜2026-11-27 の見出し）

### COHR（Coherent Corp.、光・通信・ネットワーク、前日比 +14.1%、1週 +4.1%、時間外 +0.1%）

#### Googleニュース
検索語: `Coherent stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/21 Startup Fortune | Coherent stock falls 15% as the AI chip rout hits optical suppliers
- 11/23 Investing.com | Why is Coherent stock surging today?
- 11/27 Yahoo Finance | Coherent Jumps 12% as Optical Stocks Rebound From Wednesday’s AI Selloff; Applied Optoelectronics and Lumentum Rise 7%

#### Yahooファイナンス
検索語: `COHR`
- 11/26 24/7 Wall St. | Coherent’s Director Has Now Bought $50 Million of COHR Stock in 3 Trading Days
- 11/26 Insider Monkey | Coherent Targets $250 Million in Quarterly PhotonLink Sales. Can Capacity Keep Up?
- 11/26 Zacks | Can Optical Circuit Switching Become Fabrinet's Next Growth Driver?

### ALAB（Astera Labs, Inc.、半導体、前日比 +8.7%、1週 -2.2%、時間外 +0.0%）

#### Googleニュース
検索語: `Astera Labs stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/23 Trefis | What Sent Astera Labs Stock Lower?
- 11/23 Yahoo Finance | Astera Labs (ALAB) Shares Are on Fire. What’s Behind the Surge?
- 11/24 TradingView | Teradyne, Entegris, Penguin Solutions, Kulicke and Soffa, and Astera Labs stocks trade down, what you need to know
- 11/25 Yahoo Finance | What Just Went Wrong With Astera Labs (ALAB)?

#### Yahooファイナンス
検索語: `ALAB`
- 11/26 24/7 Wall St. | Credo Technology Has Had a Wild Ride to a 25% Decline Year-to-Date: Two Wall Street Teams Target 190% Returns Moving Forward
- 11/26 Insider Monkey | Is Astera Labs, Inc. (ALAB) One of the Best Oversold AI Semiconductor Stocks to Buy?
- 11/26 Simply Wall St. | 3 AI Semiconductor Stocks Retail Investors Are Watching For Data Center Growth

### LITE（Lumentum Holdings Inc.、光・通信・ネットワーク、前日比 +8.0%、1週 -3.8%、時間外 +0.1%）

#### Googleニュース
検索語: `Lumentum stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/21 Seeking Alpha | Lumentum: After A 54% Crash, I'm Upgrading To Strong Buy
- 11/23 AOL.com | Why Lumentum Holdings Stock Trounced the Market Today
- 11/27 StockInvest.us | Lumentum Holdings Stock Price Forecast. Should You Buy LITE?

#### Yahooファイナンス
検索語: `LITE`
- 11/27 24/7 Wall St. | The Next Phase of AI Spending Could Put This Overlooked Stock in the Spotlight
- 11/27 24/7 Wall St. | This Semiconductor Stock Could Have Its Biggest Year Yet in 2027

### STX（Seagate Technology Holdings plc、AIサーバー・ストレージ・メモリ・端末、前日比 +7.9%、1週 -2.2%、時間外 +0.6%）

#### Googleニュース
検索語: `Seagate stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/25 Yahoo Finance | Why It’s Time to Load Up On Seagate Stock
- 11/26 Yahoo Finance | Why Is Seagate (STX) Down 32.3% Since Last Earnings Report?
- 11/27 StreetInsider | Seagate stock jumps on analyst upgrade, oversold bounce

#### Yahooファイナンス
検索語: `STX`
- 11/26 24/7 Wall St. | Seagate Technology Got Hammered By Multiple Compression, Falling 40% in 3 Months: This Renowned Wall Street Desk Targets 185% Gains Following Earnings
- 11/26 24/7 Wall St. | Western Digital Plummets 20% Over a Month: This Wall Street Team Now Predicts 230% Gains After Earnings Re-Rating
- 11/27 24/7 Wall St. | SanDisk Jumps 10% as Investors Return to Beaten-Down Memory Stocks; Micron and SK Hynix Rise 6% Despite TrendForce DRAM Warning

### MU（Micron Technology, Inc.、半導体、前日比 +7.6%、1週 -6.3%、時間外 -0.0%）

#### Googleニュース
検索語: `Micron stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/21 Yahoo Finance | Micron Stock Fell More Than 40% From Its June Record. History Says What It Did After Its 5 Other Drops This Deep.
- 11/23 Barron's | Micron Stock Jumps 19%. Why the Rally Has Legs.
- 11/24 MarketWatch | Micron’s stock falls as an analyst warns about a future supply glut

#### Yahooファイナンス
検索語: `MU`
- 11/28 Barchart | Billionaire-Led Hedge Funds Kept Gobbling Up Micron Stock in Q3
- 11/28 Motley Fool | Micron's Dec. 17 Report Matters Less Than Its Forecast for the Next Quarter
- 11/28 TIKR | Nvidia “Cannot Survive in Its Current Form,” Warns Leopold Aschenbrenner. Rising Component Costs Are His Reason

### MRVL（Marvell Technology, Inc.、半導体、前日比 +7.3%、1週 +1.5%、時間外 -0.0%）

#### Googleニュース
検索語: `Marvell stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/24 Investor's Business Daily | Generate A Return From Marvell Stock, Set For A Large Post-Earnings Swing
- 11/24 The Globe and Mail | Why Marvell Technology stock is nosediving
- 11/25 Benzinga | Marvell Stock Drops 8%: What's Happening?
- 11/27 Yahoo Finance | Why Is Marvell Technology Stock Surging Today?

#### Yahooファイナンス
検索語: `MRVL`
- （新しい見出しなし）
