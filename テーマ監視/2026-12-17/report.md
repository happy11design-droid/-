# テーマ監視 2026-12-16

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -29.1%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -29.1%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 3つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -46.3% | +0.6% | **売り** | 終値 92.01 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -17.4% | +0.8% | **売り** | 終値 454.45 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

候補なし

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 【ステージ4】（テーマ・市場平均とも30週線下かつ下向き。第2・8章）[1, 2]
2. **グループごとの局面**:
- 半導体｜ステージ4｜30週線下・下向き [3]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜30週線下・下向き [3]
- AIサーバー・ストレージ・メモリ・端末｜ステージ1｜30週線横ばい・線下 [3]
- 光・通信・ネットワーク｜ステージ4｜30週線下・下向き [3]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜30週線下・下向き [3]
- AIプラットフォーム・クラウド｜ステージ4｜30週線下・下向き [3]
- AIソフト・セキュリティ・ITサービス｜ステージ1｜30週線横ばい・線近辺 [3]
3. **転換の兆し**: テーマ指数と市場平均の30週線「下落」がステージ4（崩れ）に該当（第2・8章）[1, 2]。50日線・警告・S2・特殊な下げ・ニュースはマニュアルに規定なし（ニュースは第10章で除外）[4]。
4. **テーマの外**: 判定不能（ヒートマップ省略）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_ボリンジャー_prompt_1

## AMD（AMD）
1. **投資判断**: 【保有継続】（早期売却理由なし）
2. **止める理由の確認**:
   - 本が禁じる形・状況｜なし｜第13・20章（+2σ未達）[1-3]
   - 避けるべき時期（決算など）｜なし｜マニュアルに規定なし
   - 悪材料｜判定不能｜マニュアルに規定なし（ニュース省略）
3. **現状パターンと価格**:
   - `現状パターン: 保有中（%b≒0.60）`
   - `売りの予約注文: なし`
4. **注意点**: ルールの損切り・大陰線は成立済のため未売却なら翌寄り付き売り。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | +0.8% | -2.4% | -15.6% | 5位 | 25% | 下落（-15.1%、-0.6%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | -1.4% | -2.1% | -16.5% | 6位 | 22% | 下落（-18.5%、-2.2%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | -3.5% | -0.1% | -27.1% | 7位 | 11% | 横ばい（-15.2%、+1.7%） |
| 光・通信・ネットワーク | 9 | +4.7% | +15.5% | +0.5% | 1位 | 67% | 下落（-2.4%、-1.0%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | -2.8% | -1.2% | -5.9% | 4位 | 16% | 下落（-9.3%、-1.8%） |
| AIプラットフォーム・クラウド | 11 | -2.8% | -4.3% | -0.7% | 2位 | 36% | 下落（-6.6%、-1.2%） |
| AIソフト・セキュリティ・ITサービス | 14 | -4.6% | +5.3% | -4.3% | 3位 | 29% | 横ばい（-0.8%、+2.8%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **下落**／NASDAQ100指数 **下落**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 696.15、100日線 753.96、20日前の線 759.30。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 9369.93、直近60取引日の最高値 13217.82 から -29.1%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-12-03〜2026-12-16）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 25件 | 42件 | 4.2 | 40件（2.5） | **悪いニュースが続いている** |
| AIプラットフォーム・クラウド（11） | 27件 | 6件 | 3.0 | 4件（0.4） |  |
| 光・通信・ネットワーク（9） | 9件 | 4件 | 1.4 | 10件（1.1） |  |
| AIサーバー・ストレージ・メモリ・端末（9） | 6件 | 5件 | 1.2 | 41件（4.6） | **良いニュースが多い** |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 4件 | 15件 | 1.0 | 16件（0.8） |  |
| AIソフト・セキュリティ・ITサービス（14） | 7件 | 7件 | 1.0 | 18件（1.3） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 0件 | 4件 | 0.4 | 11件（1.2） |  |

印のグループ（半導体）の最近の見出し: 2026-12-16 NVDA, AVGO, MU, AMD Jump Overnight: China Reportedly Says Trump Is Open To More Chip Exports — Nvidia Misses BofA’s Top 5 For 2027（TradingView）／2026-12-16 Nvidia Wins EU Court Challenge Over Run:ai Acquisition Review After Italy Misses Referral Deadline（Lawyer Monthly）／2026-12-15 “Almost 80% or More of the Cuts” Came From GPU Volumes, per Bloomberg Intelligence. Nvidia Absorbs Most of the Downgrade（TIKR.com）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-16 Citi Apple 2027 Outlook: Maintains Buy Rating, Price Target Raised from $365 to $400（深潮TechFlow）／2026-12-16 Micron stock surges on expanded deal with Apple ahead of highly anticipated earnings（Yahoo Finance）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -29.1%（−15%以下が条件）、●A 前の1年の上げ +101.2%（+80%以上）、●B 雇用の伸び 47千人/月（2026-11まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝3つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **下落**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -4.0%）
- S&P500に対する相対的な強さ: 50日平均より上（S&P500より強い）
- 監視銘柄のうち50日線より上の割合: 28%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | -0.4% | +5.2% | +29.6% | -1.6% | -27.4% |
| 2 | Mortgage Finance | +0.5% | +10.7% | +17.8% | +8.0% | -22.4% |
| 3 | Lodging | -6.0% | -6.0% | +17.0% | +1.3% | +22.3% |
| 4 | Consulting Services | -4.0% | -2.0% | +15.8% | +21.9% | -6.6% |
| 5 | Medical Distribution | -2.7% | -5.2% | +15.4% | +25.7% | +18.4% |
| 6 | Furnishings, Fixtures & Appliances | -5.8% | +0.5% | +12.9% | +19.0% | +11.2% |
| 7 | Discount Stores | -5.4% | -6.2% | +12.8% | +5.2% | +9.6% |
| 8 | Household & Personal Products | -3.3% | -2.6% | +12.0% | +12.6% | +12.6% |
| 9 | Beverages - Wineries & Distilleries | -5.1% | -4.8% | +11.9% | +1.5% | -8.6% |
| 10 | Insurance Brokers | -4.1% | -3.8% | +11.7% | +18.9% | +0.6% |
| 11 | Leisure | -5.0% | -4.5% | +10.9% | -1.3% | -4.9% |
| 12 | Broadcasting | -4.1% | -4.7% | +10.4% | +16.8% | -12.4% |
| 13 | Restaurants | -4.2% | -1.3% | +9.9% | +1.5% | -0.8% |
| 14 | Security & Protection Services | -2.9% | -0.1% | +9.6% | +22.6% | +15.2% |
| 15 | Home Improvement Retail | -6.9% | -5.2% | +9.0% | -0.1% | -9.8% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 139位、Semiconductor Equipment & Materials 129位、Computer Hardware 138位、Communication Equipment 81位、Electronic Components 115位、Software - Infrastructure 103位、Software - Application 68位、Internet Content & Information 118位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| JBL | データセンターの電力・冷却・部品・受託製造・建設 | +21.0% | 3.8倍 | 287.42 | 上 | 50 | レンジ |
| CRWV | AIプラットフォーム・クラウド | +14.4% | 1.1倍 | 47.16 | 下 | 1 | 下げ |
| CIEN | 光・通信・ネットワーク | +13.7% | 1.0倍 | 279.42 | 下 | 16 | 下落相場 |
| SNDK | AIサーバー・ストレージ・メモリ・端末 | +11.9% | 1.1倍 | 92.01 | 下 | 84 | 下落相場 |
| STX | AIサーバー・ストレージ・メモリ・端末 | +11.1% | 0.8倍 | 567.56 | 下 | 61 | 下げ |
| WDC | AIサーバー・ストレージ・メモリ・端末 | +11.1% | 1.0倍 | 347.80 | 上 | 60 | 上げ |
| ALAB | 半導体 | +10.4% | 1.0倍 | 207.41 | 下 | 45 | 下落相場 |
| AMD | 半導体 | +9.3% | 0.9倍 | 454.45 | 下 | 97 | 下げ |
| SMCI | AIサーバー・ストレージ・メモリ・端末 | +9.2% | 0.8倍 | 23.04 | 下 | 3 | 下落相場 |
| ARM | 半導体 | +9.2% | 1.3倍 | 170.79 | 下 | 19 | 下落相場 |
| NBIS | AIプラットフォーム・クラウド | +9.2% | 0.9倍 | 93.40 | 下 | 2 | 下落相場 |
| FLEX | データセンターの電力・冷却・部品・受託製造・建設 | +9.1% | 1.4倍 | 81.51 | 下 | 24 | 下げ |
| TER | 半導体製造装置・材料・設計ソフト・計測 | +9.1% | 1.0倍 | 237.69 | 下 | 7 | 下落相場 |
| GEV | データセンターの電力・冷却・部品・受託製造・建設 | +8.6% | 1.1倍 | 767.07 | 下 | 19 | 下落相場 |
| DELL | AIサーバー・ストレージ・メモリ・端末 | +8.2% | 0.8倍 | 322.70 | 下 | 95 | 下げ |
| MPWR | 半導体 | +8.0% | 1.1倍 | 1382.66 | 上 | 88 | レンジ |
| LRCX | 半導体製造装置・材料・設計ソフト・計測 | +7.9% | 1.1倍 | 184.87 | 下 | 6 | 下落相場 |
| MU | 半導体 | +7.9% | 1.3倍 | 801.79 | 上 | 98 | レンジ |
| LITE | 光・通信・ネットワーク | +7.7% | 0.6倍 | 630.44 | 下 | 40 | 下げ |
| QCOM | 半導体 | +7.7% | 1.2倍 | 157.21 | 下 | 23 | 下げ |
| VRT | データセンターの電力・冷却・部品・受託製造・建設 | +7.7% | 1.0倍 | 181.13 | 下 | 6 | 下げ |
| Q | 半導体製造装置・材料・設計ソフト・計測 | +7.2% | 0.9倍 | 110.11 | 下 | 43 | 下げ |
| ANET | 光・通信・ネットワーク | +7.2% | 1.0倍 | 204.11 | 上 | 94 | レンジ |
| MRVL | 半導体 | +6.7% | 0.8倍 | 159.15 | 下 | 73 | 下落相場 |
| ON | 半導体 | +6.7% | 0.9倍 | 64.65 | 下 | 30 | 下げ |
| GLW | 光・通信・ネットワーク | +6.5% | 1.1倍 | 105.59 | 下 | 10 | 下落相場 |
| FFIV | 光・通信・ネットワーク | +6.4% | 2.1倍 | 436.95 | 上 | 92 | 上げ |
| KLAC | 半導体製造装置・材料・設計ソフト・計測 | +6.2% | 0.8倍 | 140.91 | 下 | 18 | 下げ |
| TXN | 半導体 | +5.5% | 1.0倍 | 273.26 | 下 | 87 | 下げ |
| AMAT | 半導体製造装置・材料・設計ソフト・計測 | +5.1% | 1.0倍 | 304.90 | 下 | 10 | 下落相場 |
| ACN | AIソフト・セキュリティ・ITサービス | -3.0% | 2.3倍 | 220.90 | 下 | 81 | 下げ |
| SHOP | AIソフト・セキュリティ・ITサービス | -0.2% | 2.5倍 | 168.26 | 上 | 95 | 上げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

該当なし

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 92.01 | -46.3% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 454.45 | -17.4% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 505.30（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-15の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

本日は該当なし（著者への送信は不要）。


## 6-3. 参考: 条件の成立が目前の銘柄（予約は注文しない・著者には送らない）

2026-10-25 ユーザー決定: 予約（逆指値・指値）の注文はやめ、参考の表示だけにする。毎朝のツールと同じ条件・値段で予約の約定をバックテストに入れると、どの形も年率が下がった（後知恵なし 35.7%→30.7〜34.2%、87銘柄 45.6%→34.2〜42.6%。`バックテスト結果/点検_2026-10-25/`）。引けで条件がそろえば、翌朝の節6に買いの候補（A）として出る。各ルールでRSの高い順に2件まで。

| 参考の銘柄 | グループ | 種類 | 終値 | 前日比 | RS | 当てはまった条件 | 条件がそろう目安の価格（注文はしない） |
|---|---|---|---|---|---|---|---|
| TT | データセンターの電力・冷却・部品・受託製造・建設 | ボリンジャー メソッドIII（%bが0.05未満に近い） | 389.86 | +0.1% | 25 | %b=0.162（0.05まであと少し）、21日II%=+0.015（>0） | 384.48（この値より下で引けると翌朝の買いの候補（A）。目安） |


# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-16の引け時点。調査は見出し中心、検索で日付確認できたものは少ない）

## テーマ全体の上げの原因（この日は4節で30銘柄超が+5%以上＝大きく上げた日）
- きっかけ（見出し）: 中国側の発表で「トランプ氏が半導体分野で協力する意向／チップ輸出の拡大に前向き」と報じられ、NVDA・AVGO・MU・AMDが上昇（TradingView 12/16、Yahoo Finance 12/16、Motley Fool 12/16 "Nvidia Rises After Beijing Readout on Expanded Chip Exports"、Benzinga 12/16 "Trump Backs Jensen Huang"）。
- 同日、Micron がAppleとの85億ドルのメモリ提携を発表し+8%（Bloomberg 12/16、24/7 Wall St. 12/16）。Sandisk・Seagate・WDCなどメモリ・ストレージに波及。
- 市場全体: Nasdaq +1.5%（news.sbs.co.kr 12/16）、ダウ+202ドル（沖縄タイムス 12/16）、「半導体主導でハイテク株に買い」（Reuters 12/16）。Nasdaqは調整局面（Motley Fool/Nasdaq 12/16）。
- 信用: CoreWeaveのCDSが1,300bp付近・149bp拡大との見出し（Kotak Neo、shattered.io 12/16）。ハイイールド債・VIXの値は見出しからは取得不可。
- 「〇〇ショック」: 日本語の見出しに「AIショック」余波（SEVENTIE TWO 12/16）。出典は国内小売株の記事で、詳細は未確認。
- 確かめ方: headlines.md の見出し。WebSearchで「Nvidia chip stocks rally December 16 China…」を検索したが12/16付の記事は取得できず（過去の類似記事のみ）。

## 引け後・時間外の材料
- AMD: 時間外 +0.8%。原因の見出しは見つからなかった（headlines.md 時間外表）。
- SNDK: 時間外 +0.6%。原因の見出しは見つからなかった。
- ±5%以上の監視銘柄の時間外: なし（表に保有2銘柄のみ）。
- 監視外: Lennar -8%（決算未達）、MillerKnoll -18%、Worthington +12〜15%、HEICO下落（Seeking Alpha/株探 12/16）。テーマ外。

## AMD（保有）
- 時間外 +0.8%。原因の見出しは見つからなかった。
- 12/16 前日比+9.3%。Nasdaq記事「Why Advanced Micro Devices Stock Is Up Today」（12/16）と、中国発のチップ輸出拡大報道で半導体全体が上昇（Yahoo Finance/TradingView 12/16）。
- 12/15 BofAが目標株価を引き下げたが買い判断は維持（Yahoo Finance 12/15）。BI分析ではNvidiaのGPU量の予想引き下げが大半（TIKR 12/15）。
- 決算: 確認できず（次回2027-02-02予定、scan.md）。予想の修正（直近30日）: 下方（BofAの目標株価引き下げ、見出しのみ）。
- 悪材料: 確認できず（12/15のBofA目標株価引き下げあり）。

## SNDK（保有）
- 時間外 +0.6%。原因の見出しは見つからなかった。
- 12/16 +11.9%。MicronのApple向け85億ドルのメモリ契約を受けた上昇（24/7 Wall St. 12/16、Investing.com 12/16）。1か月前比では約17%下の水準（同）。
- 12/10 下落（Motley Fool 12/10 "Why Sandisk Stock Just Dropped"）、12/14 上昇（Yahoo Finance 12/14）。
- 悪材料: 確認できず。次回決算予定 2027-02-10（scan.md）。

## JBL
- 12/16 +21.0%（出来高3.8倍）。第1四半期決算が予想超え、ガイダンス引き上げ。AI関連売上が92%成長の見込み（Benzinga/Barron's/Motley Fool/Yahoo Finance 12/16、AP 12/16）。S&P500で当日1位（Barron's）。
- 時間外 -0.0%。

## CRWV
- 12/16 +14.4%。当日の原因の見出しは見つからなかった。市場全体の半導体・AI反発に連動とみられる（推測せず、見出しは12/15 Investing.com「Why is CoreWeave stock climbing today?」のみ）。
- 12/11 -6%（Trefis: 建設会社が一時停止、Benzinga 12/11）。CNBC 12/11「パニックは行き過ぎ」。
- 信用: CDS 1,300bp付近（shattered.io 12/16）、$43億のローン枠があってもCDS拡大（Kotak Neo 12/16）。
- 悪材料: あり（CDS拡大・信用不安の継続）。

## CIEN
- 12/16 +13.7%。当日の原因の見出しは見つからなかった。12/10に決算（利益率の圧迫で下落、$50億の自社株買い、Yahoo/Fierce/Barron's/Benzinga 12/10）。12/15 Barron's「Oracle決算で2つの悪材料」。
- 悪材料: 確認できず（12/10の利益率懸念）。

## STX / WDC
- 12/16 +11.1%（両銘柄）。MicronのApple提携とメモリ・ストレージ反発（24/7 Wall St. 12/16）。WDCは12/14にJPMorganのメモリ強気で+6%（TIKR 12/14）。STXは12/14 2027年まで生産を確保（Yahoo Finance 12/14）、6か月で52%下落（Nasdaq 12/16）。原因の個別の見出し: 上記以外は見つからなかった。

## 他の急騰銘柄（見出しなし。同日の半導体・AI全体の上げに含まれる）
- ALAB ARM SMCI NBIS FLEX TER GEV DELL MPWR LRCX MU LITE QCOM VRT Q ANET MRVL ON GLW FFIV KLAC TXN AMAT: 個別の原因の見出しは取得せず（見出し調査の対象外）。MUはApple提携で+8%（Bloomberg 12/16）。FFIVは出来高2.1倍だが原因は取得不可。
- ACN（-3.0%、出来高2.3倍）、SHOP（-0.2%、出来高2.5倍）: 原因は取得不可。

## 残りの銘柄（AMD・SNDK以外で未記載）
- 候補は該当なし（scan.md 6節）。TT（参考）の見出しは調べていない。
- 他の調査対象は上記以外、ニュース取得不可。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: なし
- 1週で+5%以上のグループ: なし

## 0. 時間外（引け後）の値動き（2026-12-16 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| AMD | 保有 | 453.90 | 457.30（17:18 ET） | +0.8% |
| SNDK | 保有 | 91.98 | 92.56（17:18 ET） | +0.6% |

## 1. 市場全体（2026-12-16）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/16 Nasdaq | The Nasdaq Is in Correction Territory, While the S&P 500 and Dow Are Bordering on It -- and History Says None of These Stock Indexes Is Close to a Bottom
- 12/16 24/7 Wall St. | Stock Market Today: Dow, S&P 500, and Nasdaq in Focus at the Opening Bell
- 12/16 Benzinga | Stock Market Today: Dow Jones, S&P 500, Nasdaq 100 Trade Mixed as Trump Backs Jensen Huang Amid China Chi
- 12/16 news.sbs.co.kr | Wall Street Climbs Together on AI Semiconductor Strength... Nasdaq Up 1.5%

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/16 Investor's Business Daily | Stock Market Today: Stock Market News And Analysis
- 12/16 Kiplinger | Nasdaq Adds 342 Points in Tech Stock Relief Rally: Stock Market Today
- 12/16 The Motley Fool | Stock Market Today, Dec. 16: Stocks Rebound as Chipmakers Rally on U.S.-China Trade Hopes
- 12/16 The Motley Fool | Stock Market Today, Dec. 16: Nvidia Rises After Beijing Readout on Expanded Chip Exports

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/16 Reuters | 米国株式市場＝反発、半導体主導でハイテク株に買い
- 12/16 Yahoo!ファイナンス | 米国株式市場＝反発、半導体主導でハイテク株に買い(ロイター)
- 12/16 沖縄タイムス社 | ＮＹ株反発、２０２ドル高 割安感出た銘柄に買い
- 12/16 大分合同新聞 | ＮＹ株反発、２０２ドル高

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/16 Yahoo Finance | Nvidia leads semiconductor stocks higher after China says Trump vowed to 'cooperate' in chip sector
- 12/16 Reuters | US stocks rally, powered by tech shares
- 12/16 Nasdaq | 3 Unstoppable AI Stocks to Buy Hand Over Fist in December
- 12/16 Bloomberg | Watch Micron Surges 8% on $8.5 Billion Apple Partnership as Chip Stocks Rally | Closing Bell
- 12/16 Seeking Alpha | Cohu climbs 8% as chip stocks rally broadly

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/16 Chief Investment Officer | Corporate Pension Funding Falls as Investment Returns Sour
- 12/16 shattered.io | CoreWeave Debt Insurance Hits 1,300 bp as Big Tech Eases
- 12/16 Egypt Independent | The market is starting to separate the AI winners from the losers
- 12/16 Kotak Neo | CoreWeave Debt Concerns Deepen as CDS Spreads Jump 149 Basis Points Despite a $4.3 Billion Loan Facility
- 12/16 Portfolio Adviser | Fixed income outlook: Geopolitics looms over interest rate predictions

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/16 SEVENTIE TWO | AI投資は本当に利益を生むのか？「AIショック」余波で三越伊勢丹やセイコー、資生堂が軒並み急落｜「SVT インデックス」12月16日
- 12/16 共同通信PRワイヤー | Daicel Corporation HPPs SBU Develops New LAPEROS (R) LCP with Excellent Heat Shock Resistance and...
- 12/16 朝日新聞 | 「政府の借金に限界と代償」 英経済学者が語るトラスショックの教訓
- 12/16 愛知のニュース | 2027年の日本株は「前半は辛抱、秋から再上昇」？ FP歴約40年の深野康彦さんが読む株式市場の行方
- 12/16 BigGo ファイナンス | S&P500の11.6%調整はまだ暴落ではない――独銀が暴落を引き起こし得る3つの引き金を指摘

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/16 TradingView | GRAIL announces $300M stock offering; shares fall after hours
- 12/16 Seeking Alpha | Lennar declines 8% after hours on Q4 earnings miss (LEN)
- 12/16 24/7 Wall St. | Is the Aerospace Aftermarket Peaking? HEICO Stock Slips After Record Results
- 12/16 Seeking Alpha | MillerKnoll declines 18% after hours amid quarterly results miss and outlook cut (MLKN)
- 12/16 Kalkine | Which Factors Powered Worthington Enterprises (NYSE:WOR) to a Roughly 12% After-Hours Gain?
- 12/16 Benzinga | Jabil, Nordson And 3 Stocks To Watch Heading Into Wednesday
- 12/16 Benzinga | CaliberCos Shares Jump Overnight After $3.47 Million Arizona Property Sale - CaliberCos (NASDAQ:CWD)
- 12/16 TradingView | Praxis Precision Medicines Stocks Fall 6.7% After FDA Rejects Epilepsy Drug Application

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/16 Yahoo!ファイナンス | ハイコ、決算受け時間外で下落＝米国株個別(株探ニュース)
- 12/16 株探 | ワージントン、決算受け時間外で１５％高＝米国株個別
- 12/16 Yahoo!ファイナンス | ワージントン、決算受け時間外で１５％高＝米国株個別(株探ニュース)
- 12/16 株探 | ハイコ、決算受け時間外で下落＝米国株個別
- 12/16 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | レナーの株価が時間外取引で急落した理由
- 12/16 BigGo ファイナンス | トランプ大統領がエヌビディアのフアン氏を支持、ミクロン決算控え半導体株が米国市場で反発
- 12/16 Moomoo | ビザV株価リアルタイムチャート・掲示板・時間外取引
- 12/16 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | トロ社、Q4 2026決算は予想超えも株価は3%下落

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/16 TechCrunch | Cognition acquires Zellic, its second cyber acquisition in as many months
- 12/16 WSJ | EU Court Annuls Decision to Probe Nvidia’s Run:ai Takeover
- 12/16 BevNET.com | GoSpotCheck Parent FORM to Acquire EasyPicky, Expanding AI-Powered Retail Execution for Food and Beverage Brands
- 12/16 Unite.AI | SKF Signs Deal to Acquire AI Predictive-Maintenance Firm Dynamox
- 12/16 Law360 | Saxena White To Lead GeneDx AI Acquisition Investor Suits
- 12/16 The Daily Review | DataMEDS AI Agrees to Acquire MD Healthcare Business Units and Real Estate Assets
- 12/16 citybiz | DataMEDS AI to Acquire MD Healthcare Assets in Proposed $150 Million Transaction
- 12/16 TLNT | Nine Predictions for Talent Acquisition in 2027

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-12-10〜2026-12-16 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 +11.9%、1週 -1.5%、時間外 +0.6%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/10 The Motley Fool | Why Sandisk Stock Just Dropped
- 12/10 Nasdaq | Prediction: These Will Be Micron's and Sandisk's Stock Prices by the End of 2027 (Hint: Only 1 Is a Buy)
- 12/14 Yahoo Finance | Why Did Sandisk Stock Pop Today?
- 12/16 Investing.com | Why is SanDisk stock surging today?

#### Yahooファイナンス
検索語: `SNDK`
- 12/16 24/7 Wall St. | Sandisk Surges 12% Alongside Micron’s Rally on an $8.5 Billion Apple Memory Deal, Even as the Stock Sits 17% Below Where It Was a Month Ago
- 12/16 24/7 Wall St. | ‘Lock In Committed Supply of a Critical Component,’ Says Dan Ives. Micron Just Jumped 8% on an $8.5 Billion Memory Deal With Apple
- 12/16 Barrons.com | Nvidia, Micron, GE Vernova, Caterpillar, Jabil, Rocket Lab, and More Stocks That Explain Today’s Market

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 +9.3%、1週 +3.8%、時間外 +0.8%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/14 CNN | AMD Stock Quote Price and Forecast
- 12/14 Trefis | How Low Can AMD Stock Go From Here?
- 12/15 Yahoo Finance | Advanced Micro Devices (AMD): Why BofA Kept Its Buy After a Cut
- 12/16 Nasdaq | Why Advanced Micro Devices Stock Is Up Today

#### Yahooファイナンス
検索語: `AMD`
- 12/16 24/7 Wall St. | Michael Burry Swapped His Last NVIDIA Puts for Long-Dated Calls. Today NVDA Stock Is Up 4%, Even as Burry Warns of an ‘Extended Bear Market’
- 12/16 24/7 Wall St. | ‘The Robust Growth Continues in Q1 2027,’ Says Broadcom CEO Hock Tan. The Stock Just Rose 4%, Extending a 17% One-Week Rally
- 12/16 CNW Group | A $26 Billion Placement Puts Five Chip Names Inside the Claude Developer's Nasdaq Debut

## 4. 引けまでに大きく上げた銘柄（2026-12-10〜2026-12-16 の見出し）

### JBL（Jabil Inc.、データセンターの電力・冷却・部品・受託製造・建設、前日比 +21.0%、1週 +19.7%、時間外 -0.0%）

#### Googleニュース
検索語: `Jabil stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/16 Benzinga | Jabil Stock Jumps on Q1 Earnings Beat, Raised Guidance
- 12/16 Yahoo Finance | Why Is Jabil Stock Surging Today?
- 12/16 Barron's | Jabil Stock Is Today’s Best in S&P 500 as It Expects AI Revenue to Grow 92%
- 12/16 The Motley Fool | Why Jabil Rocketed Over 20% Today

#### Yahooファイナンス
検索語: `JBL`
- 12/16 Associated Press | Jabil: Fiscal Q1 Earnings Snapshot
- 12/16 Investing.com | Jabil earnings analysis: questions answered and next catalysts

### CRWV（CoreWeave, Inc.、AIプラットフォーム・クラウド、前日比 +14.4%、1週 +0.5%、時間外 -0.1%）

#### Googleニュース
検索語: `CoreWeave stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/11 Trefis | CoreWeave Stock Falls 6% As A Builder Pauses. Who’s Next?
- 12/11 Benzinga | Why Is CoreWeave Stock Falling Friday?
- 12/11 CNBC | The CoreWeave panic is overdone. Here's why
- 12/15 Investing.com | Why is CoreWeave stock climbing today?

#### Yahooファイナンス
検索語: `CRWV`
- 12/16 24/7 Wall St. | Oracle Is Down 42% This Year Even After a 15% Rebound in the Past Week. What Will It Take to Get ORCL Stock Back to $125?
- 12/16 24/7 Wall St. | QQQ Holders Start Owning Anthropic on Dec. 21, After the Stock Already Ran 62.2% Above Its $83 IPO Price

### CIEN（Ciena Corporation、光・通信・ネットワーク、前日比 +13.7%、1週 +5.7%、時間外 +0.4%）

#### Googleニュース
検索語: `Ciena stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/10 Yahoo Finance | Ciena (CIEN) Stock Sinks As Q4 Results Expose Margin Strain
- 12/10 Fierce Network | Ciena’s stock drops, but it’s optimistic enough for a $5B share buy-back
- 12/10 Barron's | Ciena Earnings Support the AI Trade, Which Sorely Needs the Help
- 12/10 Benzinga | Why Is Ciena Stock Tanking Today? - Ciena (NYSE:CIEN)

#### Yahooファイナンス
検索語: `CIEN`
- 12/15 Barrons.com | There Are 2 Negatives for This AI Stock in Oracle’s Earnings
- 12/15 Trefis | What Does Ciena Stock's Next Move Hang On?
- 12/16 24/7 Wall St. | Corning or Nokia: Which AI Fiber Buildout Play Will Outperform the Other?

### STX（Seagate Technology Holdings plc、AIサーバー・ストレージ・メモリ・端末、前日比 +11.1%、1週 +5.5%、時間外 +0.0%）

#### Googleニュース
検索語: `Seagate stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/11 Trefis | How Did Seagate Stock Leave Its Industry Behind?
- 12/14 Yahoo Finance | Seagate Technology Holdings (STX) Locks In Output Through 2027, Is The Valuation Gap Too Wide?
- 12/16 Nasdaq | Seagate Stock Plunges 52% in 6 Months: How Should Investors Play Now?

#### Yahooファイナンス
検索語: `STX`
- 12/16 24/7 Wall St. | Prediction: Seagate Could Be a Quiet Winner From the AI Data Boom
- 12/16 24/7 Wall St. | Seagate Technology vs. Unity: Why Stanley Druckenmiller Just Tripled One Bet and 5x’d the Other

### WDC（Western Digital Corporation、AIサーバー・ストレージ・メモリ・端末、前日比 +11.1%、1週 +10.4%、時間外 +0.2%）

#### Googleニュース
検索語: `Western Digital stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/11 Trefis | What Has Changed About Owning Western Digital Stock?
- 12/14 TIKR.com | Western Digital Soars 6% as JPMorgan’s Bullish Memory Call Sparks Storage Rebound
- 12/15 Yahoo Finance | A 65-Year-Old Who Bought 1,000 Western Digital Shares at $172 Just Watched the Stock Rise 4%. Here’s How Much His Gain Has Grown
- 12/16 Seeking Alpha | Western Digital: Now I Get Why The Market Is Looking Beyond 2027

#### Yahooファイナンス
検索語: `WDC`
- （新しい見出しなし）
