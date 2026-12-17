# テーマ監視 2026-12-17

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -23.0%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -23.0%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 3つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -43.7% | -3.9% | **売り** | 終値 96.55 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -7.8% | -2.2% | **売り** | 損切り価格 467.47 を下回った（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

候補なし

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: ステージ4（テーマ指数・市場平均が30週線下落、第2章・第8章）[1, 2]。
2. **グループごとの局面**:
- 半導体｜ステージ4｜30週線下・下降（第2章）[1]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜30週線下・下降（第2章）[1]
- AIサーバー・ストレージ・メモリ・端末｜判定不能｜線横ばい・チャート不明 [3, 4]
- 光・通信・ネットワーク｜判定不能｜線横ばい・チャート不明 [3, 4]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜30週線下・下降（第2章）[1]
- AIプラットフォーム・クラウド｜ステージ4｜30週線下・下降（第2章）[1]
- AIソフト・セキュリティ・ITサービス｜ステージ2｜30週線上・上昇（第2章）[1]
3. **転換の兆し**: テーマ・市場平均の30週線下落がステージ4に該当（第2章・第8章）[2, 5]。50日線・20週線・ニュース・マクロ指標はマニュアルに規定なし。出来高・支持線割れ等は判定不能。
4. **テーマの外**: 判定不能（ヒートマップ省略のため）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_ボリンジャー_prompt_1

## AMD（保有中）
1. **投資判断**: 【保有継続】（早期手じまい不要）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜第13・20章（危険形なし）[1-3]
- 避けるべき時期（決算など）｜なし｜マニュアルに規定なし
- 悪材料｜なし｜マニュアルに規定なし（調査なし）
3. **現状パターンと価格**:
- 現状パターン: C（+2σ突破、507.18）
- 売りの予約注文: なし
4. **注意点**: スクリプトの手じまい条件成立済みのため規則通り対応を。

# 実行上の注意（自動記録）

- テーマの局面（ワインスタイン）は、全体版が空応答のため1〜2節だけの短い版で回答（上記末尾の注記）。
- AMD（ボリンジャー）のプロンプトが標準の組み立てでは8,000文字を超えたため、2節の長い箇所の切り詰め・大きな値動きの表・空の決算表・非表示の移動平均を除いた短縮版で送信した（ニュースは news.md のとおり）。SNDK はルール外の保有のため著者には送っていない。
- 保有銘柄.md の SNDK の買値に注記が入っていて record 生成が止まったため、記録時だけ数値部分（171.41）で読み替えた。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | +14.8% | +6.2% | -9.4% | 5位 | 56% | 下落（-7.5%、-0.7%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | +12.0% | +4.7% | -14.4% | 6位 | 44% | 下落（-13.4%、-2.3%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | +10.4% | +5.4% | -22.1% | 7位 | 33% | 横ばい（-9.5%、+1.7%） |
| 光・通信・ネットワーク | 9 | +14.1% | +24.9% | +2.3% | 1位 | 78% | 横ばい（+3.2%、-1.0%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | +5.7% | +1.1% | -3.5% | 4位 | 32% | 下落（-5.8%、-1.9%） |
| AIプラットフォーム・クラウド | 11 | +7.7% | +3.4% | +2.3% | 2位 | 55% | 下落（-1.9%、-1.2%） |
| AIソフト・セキュリティ・ITサービス | 14 | +2.8% | +6.4% | +0.7% | 3位 | 36% | 上昇（+1.1%、+2.8%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **下落**／NASDAQ100指数 **下落**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 719.14、100日線 753.76、20日前の線 759.21。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 10180.03、直近60取引日の最高値 13217.82 から -23.0%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-12-04〜2026-12-17）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 25件 | 35件 | 3.8 | 29件（1.8） | **悪いニュースが続いている** |
| AIプラットフォーム・クラウド（11） | 27件 | 9件 | 3.3 | 3件（0.3） |  |
| 光・通信・ネットワーク（9） | 10件 | 9件 | 2.1 | 14件（1.6） |  |
| AIサーバー・ストレージ・メモリ・端末（9） | 6件 | 5件 | 1.2 | 39件（4.3） | **良いニュースが多い** |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 5件 | 18件 | 1.2 | 16件（0.8） |  |
| AIソフト・セキュリティ・ITサービス（14） | 2件 | 5件 | 0.5 | 24件（1.7） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 0件 | 4件 | 0.4 | 14件（1.6） |  |

印のグループ（半導体）の最近の見出し: 2026-12-17 Micron downgraded, Dollar General upgraded: Wall Street's top analyst calls（Yahoo Finance）／2026-12-17 Micron Stock (MU) Faces Wells Fargo Downgrade Ahead of Q1 Earnings; Price Target Slashed to $860（Yahoo Finance）／2026-12-17 Micron downgraded, Dollar General upgraded: Wall Street’s top analyst calls（TipRanks）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-17 Nikkei Surges as Micron-Apple Deal, US Chip Export Reports Spark Tech Rally（marketscreener.com）／2026-12-17 iOS 27.3 Gives Siri AI A Big Upgrade and Rethinks How You Use Apple Health（MensXP）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -23.0%（−15%以下が条件）、●A 前の1年の上げ +99.1%（+80%以上）、●B 雇用の伸び 47千人/月（2026-11まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝3つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **下落**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より上（乖離 +1.4%）
- S&P500に対する相対的な強さ: 50日平均より上（S&P500より強い）
- 監視銘柄のうち50日線より上の割合: 46%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ていない**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | +1.4% | +9.6% | +35.6% | +1.6% | -27.0% |
| 2 | Mortgage Finance | +2.5% | +12.1% | +17.8% | -1.9% | -25.7% |
| 3 | Consulting Services | -4.0% | +0.7% | +16.3% | +24.3% | -6.3% |
| 4 | Lodging | -4.7% | -5.1% | +16.1% | +1.3% | +22.8% |
| 5 | Broadcasting | -3.4% | -0.4% | +15.9% | +19.4% | -10.9% |
| 6 | Medical Distribution | -3.2% | -3.9% | +15.6% | +28.8% | +20.1% |
| 7 | Furnishings, Fixtures & Appliances | -1.9% | +3.8% | +15.5% | +16.3% | +13.7% |
| 8 | Discount Stores | -3.5% | -5.0% | +13.6% | +6.6% | +11.1% |
| 9 | Household & Personal Products | -1.6% | -1.5% | +12.3% | +11.9% | +12.4% |
| 10 | Insurance Brokers | -1.6% | -1.8% | +12.2% | +20.6% | +1.6% |
| 11 | Beverages - Wineries & Distilleries | -4.3% | -4.4% | +12.1% | -2.2% | -10.5% |
| 12 | Leisure | -1.8% | -4.0% | +11.4% | -4.7% | -4.1% |
| 13 | REIT - Hotel & Motel | -4.5% | -4.6% | +11.2% | +3.6% | +39.4% |
| 14 | Security & Protection Services | -0.7% | +1.4% | +11.0% | +20.9% | +16.7% |
| 15 | Specialty Business Services | -0.9% | +0.7% | +10.8% | +15.3% | -1.6% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 138位、Semiconductor Equipment & Materials 135位、Computer Hardware 140位、Communication Equipment 67位、Electronic Components 108位、Software - Infrastructure 95位、Software - Application 58位、Internet Content & Information 118位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| ALAB | 半導体 | +14.7% | 1.2倍 | 237.81 | 上 | 73 | レンジ |
| ARM | 半導体 | +12.8% | 2.2倍 | 192.60 | 下 | 34 | 下落相場 |
| NVDA | 半導体 | +11.8% | 1.6倍 | 137.77 | 下 | 2 | 下落相場 |
| AMD | 半導体 | +11.6% | 1.0倍 | 507.18 | 上 | 98 | レンジ |
| MPWR | 半導体 | +11.4% | 1.3倍 | 1539.97 | 上 | 93 | 上げ |
| STX | AIサーバー・ストレージ・メモリ・端末 | +11.1% | 1.1倍 | 630.78 | 上 | 76 | 上げ |
| MRVL | 半導体 | +11.0% | 1.2倍 | 176.68 | 下 | 87 | 下落相場 |
| COHR | 光・通信・ネットワーク | +11.0% | 0.8倍 | 287.37 | 上 | 49 | 上げ |
| LITE | 光・通信・ネットワーク | +10.9% | 0.8倍 | 699.42 | 上 | 62 | 上げ |
| SMCI | AIサーバー・ストレージ・メモリ・端末 | +10.4% | 0.9倍 | 25.44 | 下 | 4 | 下落相場 |
| NBIS | AIプラットフォーム・クラウド | +9.6% | 1.0倍 | 102.34 | 下 | 2 | 下落相場 |
| ON | 半導体 | +9.5% | 1.1倍 | 70.80 | 上 | 43 | レンジ |
| CRWV | AIプラットフォーム・クラウド | +9.4% | 1.0倍 | 51.61 | 下 | 1 | 下げ |
| WDC | AIサーバー・ストレージ・メモリ・端末 | +9.3% | 1.2倍 | 380.03 | 上 | 70 | 上げ |
| INTC | 半導体 | +9.2% | 0.9倍 | 58.59 | 下 | 13 | 下落相場 |
| DELL | AIサーバー・ストレージ・メモリ・端末 | +8.4% | 0.8倍 | 349.76 | 下 | 97 | 下げ |
| DDOG | AIソフト・セキュリティ・ITサービス | +8.0% | 1.1倍 | 201.23 | 下 | 71 | 下げ |
| LRCX | 半導体製造装置・材料・設計ソフト・計測 | +8.0% | 1.1倍 | 199.65 | 下 | 6 | 下落相場 |
| NXPI | 半導体 | +8.0% | 1.0倍 | 272.76 | 上 | 83 | 上げ |
| AVGO | 半導体 | +7.9% | 1.4倍 | 389.05 | 上 | 64 | 上げ |
| PWR | データセンターの電力・冷却・部品・受託製造・建設 | +7.7% | 1.1倍 | 652.51 | 上 | 69 | 上げ |
| ANET | 光・通信・ネットワーク | +7.6% | 1.1倍 | 219.67 | 上 | 96 | 上げ |
| NTAP | AIサーバー・ストレージ・メモリ・端末 | +7.4% | 1.3倍 | 190.74 | 上 | 95 | レンジ |
| KLAC | 半導体製造装置・材料・設計ソフト・計測 | +7.4% | 0.9倍 | 151.30 | 下 | 19 | 下げ |
| TER | 半導体製造装置・材料・設計ソフト・計測 | +7.4% | 1.0倍 | 255.20 | 下 | 8 | 下落相場 |
| MCHP | 半導体 | +7.3% | 1.2倍 | 63.60 | 下 | 16 | 下落相場 |
| MU | 半導体 | +7.2% | 1.4倍 | 859.81 | 上 | 98 | 上げ |
| JBL | データセンターの電力・冷却・部品・受託製造・建設 | +7.2% | 2.4倍 | 308.00 | 上 | 64 | 上げ |
| AMAT | 半導体製造装置・材料・設計ソフト・計測 | +7.1% | 1.0倍 | 326.57 | 下 | 9 | 下落相場 |
| FLEX | データセンターの電力・冷却・部品・受託製造・建設 | +7.0% | 1.2倍 | 87.20 | 上 | 32 | 上げ |
| ADI | 半導体 | +7.0% | 1.0倍 | 362.86 | 下 | 53 | 下げ |
| QCOM | 半導体 | +6.9% | 1.1倍 | 168.01 | 上 | 35 | レンジ |
| ORCL | AIプラットフォーム・クラウド | +6.8% | 1.2倍 | 120.01 | 上 | 3 | レンジ |
| CIEN | 光・通信・ネットワーク | +6.6% | 1.2倍 | 297.93 | 下 | 19 | 下げ |
| PLTR | AIプラットフォーム・クラウド | +6.5% | 0.9倍 | 194.80 | 上 | 85 | 上げ |
| TXN | 半導体 | +6.4% | 1.0倍 | 290.88 | 上 | 91 | レンジ |
| CEG | データセンターの電力・冷却・部品・受託製造・建設 | +6.4% | 1.3倍 | 268.03 | 上 | 24 | レンジ |
| HPE | AIサーバー・ストレージ・メモリ・端末 | +6.3% | 0.9倍 | 47.15 | 下 | 94 | 下げ |
| GLW | 光・通信・ネットワーク | +6.1% | 0.9倍 | 111.99 | 下 | 10 | 下げ |
| Q | 半導体製造装置・材料・設計ソフト・計測 | +5.5% | 0.8倍 | 116.21 | 上 | 45 | レンジ |
| GOOGL | AIプラットフォーム・クラウド | +5.2% | 1.0倍 | 279.92 | 下 | 10 | 下げ |
| ETN | データセンターの電力・冷却・部品・受託製造・建設 | +5.2% | 1.2倍 | 331.68 | 下 | 12 | 下落相場 |
| APH | データセンターの電力・冷却・部品・受託製造・建設 | +5.1% | 1.4倍 | 77.40 | 下 | 58 | 下げ |
| SNPS | 半導体製造装置・材料・設計ソフト・計測 | +5.1% | 1.0倍 | 474.32 | 上 | 71 | 上げ |
| VRT | データセンターの電力・冷却・部品・受託製造・建設 | +5.1% | 1.0倍 | 190.33 | 下 | 6 | 下げ |
| ASML | 半導体製造装置・材料・設計ソフト・計測 | +5.0% | 1.1倍 | 1396.20 | 下 | 26 | 下落相場 |
| KEYS | 半導体製造装置・材料・設計ソフト・計測 | +5.0% | 1.2倍 | 330.58 | 上 | 71 | 上げ |
| ACN | AIソフト・セキュリティ・ITサービス | -3.1% | 2.1倍 | 213.98 | 下 | 84 | 下げ |
| SHOP | AIソフト・セキュリティ・ITサービス | -1.0% | 2.6倍 | 166.63 | 上 | 93 | 上げ |
| CARR | データセンターの電力・冷却・部品・受託製造・建設 | +0.1% | 2.6倍 | 49.14 | 下 | 12 | 下げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

| 銘柄 | 種類 | 前日比 | 出来高（50日平均の倍） | RS | 終値 |
|---|---|---|---|---|---|
| MRNA | 急騰 | +9.6% | 2.9倍 | 99 | 242.05 |
| A | 1年の高値更新 | +1.0% | 0.8倍 | 96 | 185.19 |

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 96.55 | -43.7% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 507.18 | -7.8% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 成立（引けで上部バンド以上なのに指値が届かなかった → 翌日の寄り付きで手じまい）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-16の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

本日は該当なし（著者への送信は不要）。


# ニュース（サブエージェントの調査）

## テーマ全体の上げの原因（2026-12-17。4節で3銘柄以上が+5%以上、1節で多数のグループの1週が+5%以上。下げの日ではない）
- きっかけ: 米国の対中半導体の姿勢。Lutnick商務長官が上院公聴会前後に「Nvidiaのチップが直接中国に渡った可能性は低い」と述べ（NBC News 12/17）、Trumpの対中チップ発言でNVDA +10%（Benzinga 12/17）。前日12/16も「米中チップ緩和」で半導体が上げていた（Around Prague 12/16、TIKR 12/16）。
- 広がった先: ハイテク時価総額が1.5兆ドル増（NBC News 12/17）。ARMは英国のAI・半導体10か年計画とAnthropic関連報道（GuruFocus・Barron's 12/17）、ALABはPiper Sandlerの新規Overweight（GuruFocus 12/16）、CIEN・LITE・COHRは光通信が連れ高（GuruFocus 12/16・12/17、COHRはPiper Sandlerのトップピック StreetInsider 12/17）。
- 市場全体: NASDAQ +4%超、S&P500 +2.9%、ダウ +1057ドル（Reuters・時事通信・Benzinga 12/17）。24/7 Wall St.はテック株がなお高値から22%下と指摘（12/17）。VIX・ハイイールド債の数値は見出しからは確認できず（取得不可）。
- 信用: 12/17の見出しはGoldman・SocGenの2027年見通し、CounterPunchの「AIバブル」論など。個別の社債急落・格下げの見出しは見つからなかった。
- 経済指標・要人発言: Forex.comは「Rate Day」と記載（Bank of England据え置き、ECB利上げの報道 BigGo 12/17）。「〇〇ショック」の呼び名は上げ・下げとも見つからなかった（見出しの「ショック」はECBのエネルギーショックのみ）。

## 引け後・時間外の材料
- MU: 時間外 -5.7%（812.99）。決算は売上636億ドルで過去最高、予想を上回ったが期待が高く下落（Yahoo Finance・Barron's・Investing.com 12/17）。300億超の自社株買い報道あり（Coinpaper 12/17）。
- GEV: 時間外 +5.3%（848.15）。配当引き上げ（Barron's 12/17）。引け後の個別材料の見出しはこれ以外見つからなかった。
- DELL: 時間外 -4.1%。原因の見出しは見つからなかった（MU決算への連れ安の可能性は推測のため断定しない）。
- 他: LENNAR -7%（決算未達、24/7 Wall St. 12/17）、NKE下落（予想未達、株探 12/17）、ACN時間外上昇（決算が予想上回る、Investing.com 12/17）。

## SNDK（保有）
- 時間外 -3.9%（92.84）。原因の見出しは見つからなかった（MU決算と同時間帯）。
- 12/17 Wells Fargoが目標株価を163→100ドルに引き下げ。それでもメモリ株の上げで +6%（24/7 Wall St. 12/17）。
- 12/13 JPMorganはNAND価格が先に崩れる可能性を警告、2026年高値から-71%（Benzinga 12/13）。
- 12/16 急騰（Investing.com 12/16）。次回決算 2027-02-10。
- 悪材料: あり（目標株価引き下げ・NAND市況の警告）

## AMD（保有）
- 時間外 -2.2%（495.90）。原因の見出しは見つからなかった。
- 12/15 BofAは目標を下げつつBuy維持（Yahoo Finance 12/15）。同日Seeking Alphaが格下げ（12/15）。
- 12/16-17 の+11.6%は半導体全体の上げ（上記）。個別の材料は見つからなかった。
- 悪材料: あり（アナリストの格下げ・目標引き下げ）。不祥事・訴訟は確認できず

## MRNA（監視外、急騰 +9.6%・出来高2.9倍・RS99）
- 12/17の上げの原因の見出しは見つからなかった（検索: Moderna MRNA stock surges December 17 2026。日付一致の記事なし）。
- 2026年は大幅高（Merckとの個別化がんワクチンの第3相メラノーマ試験の成果で急騰、Inc.・Barchart。日付は不明）。業界: バイオ（mRNAワクチン）でテーマ外。

## A（監視外、1年の高値更新、Agilent）
- 12/17の原因の見出しは見つからなかった。11/23に2026年度第4四半期決算、11/24に高値188.99ドル（検索結果の相場ページ）。業界: 分析・ライフサイエンス計測でテーマ外。

## 12/17に+5%超の主な銘柄（見出しで確認できたもの）
- ALAB +14.7%: Piper Sandlerが新規Overweight（GuruFocus 12/16）、RBC目標400ドル（TIKR 12/16）。
- ARM +12.8%: 英国のAI・半導体10年計画、Anthropic関連（Barron's・GuruFocus 12/17）。
- CIEN +6.6%: 光通信の連れ高（GuruFocus 12/17）。直前は決算後 -12%（Yahoo Finance 12/11）。
- LITE +10.9%: 光通信の連れ高。Marvellとの買収報道が継続中（Seeking Alpha 12/12）。
- COHR +11.0%: Piper Sandlerのトップピック（StreetInsider 12/17）。
- MU +7.2%: Apple向け85億ドルの供給契約（IBD 12/16）、決算前の買い。Wells Fargoは目標860ドルに引き下げ・格下げ（Yahoo Finance・TipRanks 12/17）。
- 他の銘柄（NVDA、AMD、MPWR、STX、MRVL、SMCI、NBIS、CRWV、WDC、INTC、DELL、DDOG、LRCX等）: 個別の見出しは取得しておらず、上記の半導体全体の上げの中の動き。個別の原因は確認できず。
- 出来高2倍超で下げ・小動きの ACN（-3.1%、2.1倍）・SHOP（-1.0%、2.6倍）・CARR（+0.1%、2.6倍）: 原因の見出しは取得しておらず確認できず。

## 候補・ミネルヴィニの決算評価
- 本日の候補はなし。保有（SNDK・AMD）はミネルヴィニのルールではないため、決算のBeat/Miss調査は対象外。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: なし
- 1週で+5%以上のグループ: 半導体（+14.8%）、光・通信・ネットワーク（+14.1%）、半導体製造装置・材料・設計ソフト・計測（+12.0%）、AIサーバー・ストレージ・メモリ・端末（+10.4%）、AIプラットフォーム・クラウド（+7.7%）、データセンターの電力・冷却・部品・受託製造・建設（+5.7%）

## 0. 時間外（引け後）の値動き（2026-12-17 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| MU | 監視 | 862.47 | 812.99（17:18 ET） | **-5.7%** |
| GEV | 監視 | 805.43 | 848.15（17:02 ET） | **+5.3%** |
| DELL | 監視 | 349.69 | 335.50（17:16 ET） | -4.1% |
| SNDK | 保有 | 96.58 | 92.84（17:18 ET） | -3.9% |
| RDDT | 監視 | 100.56 | 97.50（17:18 ET） | -3.0% |
| AMD | 保有 | 507.27 | 495.90（17:17 ET） | -2.2% |

## 1. 市場全体（2026-12-17）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/17 Reuters | Stocks surge, Nasdaq jumps nearly 4% as tech rally heats up
- 12/17 24/7 Wall St. | The Nasdaq Is Back in the Green for 2026, but Tech Stocks Are Still 22% Off Their High
- 12/17 TradingView | Nasdaq jumps 4.1% as Nvidia leads Wall Street rally, chip stocks surge
- 12/17 Eurasia Business News | Wall Street Tech Rally Surges as Nvidia Leads Chip Stocks
- 12/17 Benzinga | Stock Market Today: Dow Jones, S&P 500, Nasdaq 100 Futures Rise as Trump Expands White House AI Accord

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/17 Bloomberg.com | US Stocks Soar on Exuberance Around AI Trade: Markets Wrap
- 12/17 Benzinga | Nvidia Jumps 10% on Trump's China Chip Comments, S&P 500 Rallies 2.9%: Stock Market Today
- 12/17 24/7 Wall St. | Stock Market Today: Dow, S&P 500, and Nasdaq in Focus at the Opening Bell
- 12/17 Forex.com | Stock Market Today, 17 December 2026: Chips Rebound, Rate Day
- 12/17 The Motley Fool | Stock Market Today, Dec. 17: Nvidia Jumps on Renewed AI-Chip Demand Ahead of Micron Earnings

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/17 Reuters | 米国株式市場＝大幅続伸、ナスダック4％超高 ハイテク株に買い
- 12/17 Yahoo!ニュース | 米国株式市場＝大幅続伸、ナスダック4％超高 ハイテク株に買い（ロイター）
- 12/17 時事通信ニュース | ＮＹ株、１０５７ドル高＝ナスダック４％上昇
- 12/17 沖縄タイムス社 | ＮＹ株大幅続伸、１０５７ドル高

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/17 Yahoo Finance | Nvidia and other chipmaker stocks gain as investors eye Lutnick hearing, Micron earnings
- 12/17 CNBC | Chip stocks rally ahead of Lutnick's Nvidia grilling
- 12/17 NBC News | Tech stocks gain $1.5 trillion in value after Lutnick says ‘unlikely’ Nvidia chips went directly to China
- 12/17 Virginia Business | Stocks surge, Nasdaq jumps about 4% as tech powers rally

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/17 ETF Database | Goldman Sachs 2027 Outlook Looks Past AI for Income, Growth
- 12/17 TradingView | Fed holds the AI trade in its hands in '27 - SocGen
- 12/17 StreetInsider | Goldman Sachs on the 3 biggest market risks right now
- 12/17 Resultsense | Five Bank of England tests for AI finance: what UK boards can ask
- 12/17 CounterPunch.org | Ten Signs the AI Bubble Might Be Bursting

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/17 四季報オンライン | 配当生活の億り人が注目!利回り4.35%の｢東証の大家さん｣
- 12/17 ゴールドオンライン | 「リーマンショック後の低迷期と同じ割安さ」が今もゴロゴロ…資産17億円の投資家が「ガチで保有している銘柄」と〈注目のお宝株13選〉｜資産形成ゴールドオンライン
- 12/17 ダイヤモンド・オンライン | 野村・大和・三菱UFJ・三井住友トラスト…資産運用10社の「稼ぐ力」を徹底比較・みずほの絶好調決算に潜む“金利ある世界”の死角・外食業界が“減税ショック”に強い危機感…食団連専務理事が吐露
- 12/17 BigGo ファイナンス | 欧州株6日ぶり反発、英中銀の据え置きとECB利上げで金利ピーク観測強まる
- 12/17 みんかぶ FX/為替 | ＥＣＢ エネルギーショックはより持続的であることが判明し、特に短期的にはより強いインフレ圧力を生む見込み

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/17 Seeking Alpha | Stocks to watch on Thursday after hours: NKE, MU, PRGS, ONB (NKE)
- 12/17 24/7 Wall St. | Lennar Stock Falls 7% After Hours on a Big Earnings Miss. Is It Time to Buy the Dip?
- 12/17 Nacionale | Did Micron beat earnings? Yes: record $63.6 billion quarter, but shares slipped after hours
- 12/17 Seeking Alpha | Micron retreats 6% after hours following earnings, giving back some recent gains (MU)
- 12/17 AskTraders.com | Micron Revenue Jumps to $63.6bn, Shares Dip After Hours
- 12/17 BigGo Finance | AI Chip Stocks Rally Back! All Three Major Futures Rise; Micron's After-Hours Earnings Become the Bellwether for the AI Boom
- 12/17 TipRanks | Why Micron Stock Suddenly Tumbled After Hours Despite Strong Earnings — and What Wall Street Sees Next
- 12/17 Coinpaper | Micron Stock Falls 5% Despite 366% Revenue Growth and $36 Billion Buyback

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/17 Yahoo!ファイナンス | マイクロン、好決算も時間外で下落 高い期待までは届かず＝米国株個別(株探ニュース)
- 12/17 Yahoo!ファイナンス | マイクロン、決算受け時間外で株価下落＝米国株個別速報(株探ニュース)
- 12/17 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | マイクロン株が時間外で一時6%安、「過去最高の業績」にもかかわらず
- 12/17 BigGo ファイナンス | エヌビディア5%高で半導体株が続伸、ラトニック氏の公聴会とマイクロンの決算控え
- 12/17 Moomoo | 【米株プレマーケット】AIハードウエア関連株が時間外で上昇、エヌビディアは4％超高 決算発表を控えたマイクロンも2％高 暗号資産関連のストラテジー・ビットマインは5％超高
- 12/17 Yahoo!ファイナンス | ナイキ、決算受け時間外で下落 予想下回る 中国での販売不振も続く＝米国株個別(株探ニュース)
- 12/17 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | アクセンチュア、2027年度第1四半期決算が市場予想を上回り株価が時間外取引で上昇

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/17 The Atlantic | Could There Be Just Six Months Before the AI Takeover Begins?
- 12/17 SECURITY.COM | Mooncrack: Attacker Targets AI Gateways for Cloud Takeover and Credential Theft
- 12/17 Courthouse News | Interest rate spike, AI effects not disclosed in business development company merger: Lawsuit
- 12/17 Ticker News | Poll: 52% of Americans fear AI takeover support regulation
- 12/17 citybiz | Go.AI to Acquire Choji.ai to Expand AI Agent Capabilities
- 12/17 CTech | Transmit Security acquires Israeli AI startup RainGuard to hunt malicious agents
- 12/17 Home Health Care News | DataMEDS AI Eyes At-Home Care Growth With Proposed $150M MD Healthcare Deal
- 12/17 TradingView | Palo Alto Networks to acquire Clutch Security to strengthen AI security

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-12-11〜2026-12-17 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 +4.9%、1週 +13.0%、時間外 -3.9%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/13 Benzinga | SanDisk Stock Has Plunged 71% From Its 2026 High — Why JPMorgan Warns NAND Will 'Crack First'
- 12/14 Yahoo Finance | Why Did Sandisk Stock Pop Today?
- 12/14 24/7 Wall St. | SanDisk Stock Could Be Entering a Different Kind of Memory Supercycle
- 12/16 Investing.com | Why is SanDisk stock surging today?

#### Yahooファイナンス
検索語: `SNDK`
- 12/17 24/7 Wall St. | SanDisk Rises 6% Despite Wells Fargo Slashing Its Price Target to $100 From $163, as Memory Stocks Rally Ahead of Micron’s Report
- 12/17 Investor's Business Daily | Dow Jones Futures: Nasdaq, Nvidia Fly, Palantir Leads New Buys; Micron Falls Late Despite Strong Earnings
- 12/17 TIKR | Cloud AI Needs “an Increasing Amount” of NAND “as Models Get Bigger,” Says Sandisk’s CEO. Every Bigger Model Grows Sandisk

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 +11.6%、1週 +24.5%、時間外 -2.2%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/11 Benzinga | Advanced Micro Devices Short Interest Falls From November Peak
- 12/15 Yahoo Finance | Advanced Micro Devices (AMD): Why BofA Kept Its Buy After a Cut
- 12/15 Seeking Alpha | AMD Stock: Why You Should Consider Put Options (Rating Downgrade) (NASDAQ:AMD)
- 12/16 Investing.com | Why is Advanced Micro Devices stock surging today?

#### Yahooファイナンス
検索語: `AMD`
- 12/17 24/7 Wall St. | IAT Reinsurance, Tied to Billionaire Peter Kellogg, Has 19% of Its $203 Million Stock Portfolio in Amgen
- 12/17 Barrons.com | Nvidia Stock Gets a Boost From Lutnick’s Senate Grilling
- 12/17 Business Wire | Pathway Software Makes the Core Math Behind AI Over 20% Faster on Chips Already in Data Centers

### MU（Micron Technology, Inc.、半導体、前日比 +7.2%、1週 +21.1%、時間外 -5.7%）

#### Googleニュース
検索語: `Micron stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/16 Investor's Business Daily | Micron Stock Jumps On $8.5 Billion Apple Supply Deal
- 12/16 BeInCrypto | Micron Stock Jumps 8% on Apple Deal, but Will Earnings Extend Rally or Sink It?
- 12/17 Yahoo Finance | Micron stock falls despite handily topping estimates amid high expectations
- 12/17 Barron's | Micron Reports Strong Earnings. The Stock Slides Anyway.

#### Yahooファイナンス
検索語: `MU`
- 12/17 24/7 Wall St. | Joel Greenblatt Wrote ‘The Little Book That Beats the Market.’ His Firm Runs an S&P 500 ETF That Has Averaged About 13% a Year Since 2020
- 12/17 Associated Press | How major US stock indexes fared Thursday 12/17/2026
- 12/17 Investing.com | Micron shares slip 5% despite record quarter, strong outlook

### GEV（GE Vernova Inc.、データセンターの電力・冷却・部品・受託製造・建設、前日比 +5.0%、1週 +16.4%、時間外 +5.3%）

#### Googleニュース
検索語: `GE Vernova stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/11 24/7 Wall St. | Jim Cramer Buys GE Vernova Stock Below $700, 42% Off Its High
- 12/14 TIKR.com | GE Vernova Has Slid Since June: Why Citi Just Upgraded It and Sees 44% Upside
- 12/14 Seeking Alpha | GE Vernova jumps as Citi upgrades on strong earnings outlook (GEV:NYSE)
- 12/17 Yahoo Finance | Why GE Vernova Stock Keeps Climbing

#### Yahooファイナンス
検索語: `GEV`
- 12/17 24/7 Wall St. | Bloom Energy Is Up 146% This Year and Jumped Another 11% Today. Can BE Stock Hit $250 by the End of 2027?
- 12/17 24/7 Wall St. | Tesla’s Energy Business Could Become a Much Bigger Part of Its Valuation
- 12/17 Barrons.com | Why GE Vernova’s Dividend Hike Was Strategically Brilliant

## 4. 引けまでに大きく上げた銘柄（2026-12-11〜2026-12-17 の見出し）

### ALAB（Astera Labs, Inc.、半導体、前日比 +14.7%、1週 +32.5%、時間外 -2.3%）

#### Googleニュース
検索語: `Astera Labs stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/14 Trefis | Own Astera Labs? Broadcom’s Quarter Doesn’t Settle Your Risk
- 12/16 GuruFocus | Astera Labs (ALAB) Jumps 12% as Piper Sandler Initiates at Overweight
- 12/16 Traders Union | Astera Labs stock jumps around 9.5% as bullish gap opens despite downtrend
- 12/17 Nasdaq | What Makes Astera Labs, Inc. (ALAB) a New Buy Stock

#### Yahooファイナンス
検索語: `ALAB`
- 12/16 TIKR | 27% Upside for Credo? Piper Sandler Thinks So, and Here’s How
- 12/16 TIKR | Astera Labs Is Down 57% From Its High. RBC’s $400 Target Says the Selloff Went Too Far
- 12/17 Barrons.com | Nvidia Eyes Best Day Since Huang's Return Ahead of Micron Earnings

### ARM（Arm Holdings plc、半導体、前日比 +12.8%、1週 +26.6%、時間外 -2.0%）

#### Googleニュース
検索語: `Arm stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/16 Benzinga | Arm Holdings Stock Soars: What's Going On?
- 12/16 Around Prague | Why Is Arm Stock Up Today? Shares Jump 9% to $170.74 as U.S.-China Chip Thaw Lifts Semiconductors
- 12/17 Investing.com | Why is Arm stock surging today?

#### Yahooファイナンス
検索語: `ARM`
- 12/17 Barrons.com | Anthropic Ignites Arm Stock’s Rebound at the Perfect Time
- 12/17 GuruFocus.com | Arm Holdings Stocks Jump 10.19% as UK Puts AI and Chips at Core of 10-Year Plan
- 12/17 MT Newswires | European Equities Traded in the US as American Depositary Receipts Rise Thursday

### CIEN（Ciena Corporation、光・通信・ネットワーク、前日比 +6.6%、1週 +27.6%、時間外 -1.9%）

#### Googleニュース
検索語: `Ciena stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/11 Yahoo Finance | Ciena Slides 12% After Q4 Earnings: Is It Time to Buy the Stock?
- 12/17 Nasdaq | Ciena Falls 12.6% in 1 Week as AI Orders Grow. Is It Worth Buying?
- 12/17 24/7 Wall St. | Susquehanna Sees Cerebras Stock at $150 and Ciena at $350

#### Yahooファイナンス
検索語: `CIEN`
- 12/17 Barchart | Ciena Is Selling the Missing Piece of the AI Infrastructure Race. Wall Street Sees 129% Upside in 2027.
- 12/17 GuruFocus.com | Ciena Stocks Rise 5% as Optical Networking Names Join AI Rally

### LITE（Lumentum Holdings Inc.、光・通信・ネットワーク、前日比 +10.9%、1週 +26.6%、時間外 -2.3%）

#### Googleニュース
検索語: `Lumentum stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/12 Seeking Alpha | Lumentum: The Marvell Deal Makes This A Strong Buy (NASDAQ:LITE)
- 12/15 Investing.com Canada | Why is Lumentum stock rallying today? By Investing.com
- 12/16 GuruFocus | Lumentum (LITE) Stock Jumps 7% as Tech Rally Lifts Optical Peers
- 12/16 Quiver Quantitative | Why Lumentum Holdings Stock Rose Today

#### Yahooファイナンス
検索語: `LITE`
- 12/16 24/7 Wall St. | This Tiny AI Stock Is Suddenly Getting Massive Attention
- 12/16 TIKR | Lumentum Soars 8% With Marvell as China Says Trump Is “Willing to Export More Chips”
- 12/16 TIKR | STMicroelectronics Soars 10% on Second Multibillion-Dollar Amazon Laser Deal: “The Only Semiconductor Player Globally”

### COHR（Coherent Corp.、光・通信・ネットワーク、前日比 +11.0%、1週 +20.1%、時間外 -2.5%）

#### Googleニュース
検索語: `Coherent stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/14 TradingView | Coherent Stock Jumps: What's Happening?
- 12/16 24/7 Wall St. | Why Wall Street Is Turning Bullish on Coherent Stock
- 12/17 Investing.com | Why is Coherent stock surging today?
- 12/17 StreetInsider | Coherent stock jumps on Piper Sandler top pick rating

#### Yahooファイナンス
検索語: `COHR`
- （新しい見出しなし）
