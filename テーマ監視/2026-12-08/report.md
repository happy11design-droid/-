# テーマ監視 2026-12-07

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -32.0%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -32.0%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 2つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -47.0% | -0.7% | **売り** | 終値 90.83 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -22.1% | +0.0% | **売り** | 終値 428.69 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

- 並びは上の「買う順番」の表と同じ（RSの高い順。勝率の高い順ではない）。注文の値段・株数・逆指値は上の表を見る。勝率・1回平均は、そのルールの過去の成績（後知恵なしの監視銘柄・2015年〜の全部の合図）。
- 空き枠: 4（同時保有4銘柄まで。保有2、うちルールの売り2）。著者が【様子見】の候補を見送るかはユーザーが決める。

| 順 | 銘柄 | ルール | 過去の勝率 | 過去の1回平均 | RS | 時間外 | ルールの判定 | 著者の判定 |
|---|---|---|---|---|---|---|---|---|
| 1 | REGN | 順張り: 新高値（V2、担当: ミネルヴィニ） | 45% | +2.1% | 97 | +0.4% | 買い（翌日の寄り付き）（S2なら見送る形・記録だけ） | 【買い】（ミネルヴィニ） |
| 2 | CBOE | 順張り: 新高値（V2、担当: ミネルヴィニ） | 45% | +2.1% | 96 | +0.4% | 買い（翌日の寄り付き）（S2なら見送る形・記録だけ） | 【買い】（ミネルヴィニ） |
| 3 | NVDA（エヌビディア） | 逆張り: ボリンジャー メソッドIII | 68% | +1.5% | 3 | -0.3% | 買い（翌日の寄り付き） | 【未判定】（） |

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: ステージ3（30週線横ばい・RS弱化。第2章・第1章 [1, 2]）
2. **グループごとの局面**:
- 半導体｜ステージ3｜30週線下・線横ばい [2]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜30週線下・線下降 [3]
- AIサーバー・ストレージ・メモリ・端末｜ステージ3｜30週線下・線上向き [2]
- 光・通信・ネットワーク｜ステージ4｜30週線下・線下降 [3]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜30週線下・線下降 [3]
- AIプラットフォーム・クラウド｜ステージ4｜30週線下・線下降 [3]
- AIソフト・セキュリティ・ITサービス｜ステージ2｜30週線上・線上昇 [4]
3. **転換の兆し**: 出ている。30週線横ばいと4グループの線下・下降（第2章）、RS弱化（第1章・第7章）が該当 [1-3, 5]。50日線・40%未満・マクロ指標はマニュアルに規定なし、出来高や支持線割れは判定不能。
4. **テーマの外**: 判定不能（ヒートマップ省略のため）

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_ボリンジャー_prompt_1

## AMD（AMD）
1. **投資判断**: 【保有継続】
2. **止める理由の確認**:
   - 本が禁じる形・状況｜なし｜第13・20章の危険形状非該当（出来高指標は判定不能）[1, 2]
   - 避けるべき時期（決算など）｜なし｜マニュアルに規定なし [3]
   - 悪材料｜なし｜12/4・7報道はマニュアルに規定なし [3, 4]
3. **現状パターンと価格**:
   - 現状パターン: 保有中（バンド下半分）
   - 売りの予約注文: 指値 577.12（現在値比 +34.6%）
4. **注意点**: 損切り・大陰線条件が既成立のため規則に従い売却要。

## 1_ボリンジャー_prompt_2

## エヌビディア（NVDA）
1. **投資判断**: 【買い】
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜第20章[1, 2]
- 避けるべき時期（決算など）｜なし｜マニュアルに規定なし[3]
- 悪材料｜なし｜マニュアルに規定なし（12/2・4・7、第19章）[4]
3. **現状パターンと価格**:
- `現状パターン: A（%b・II%成立）`
- `本日の発注: 翌日の寄り付きで成行`
4. **注意点**: 直近安値付近に損切り推奨（第20章）[5, 6]。

## 1_ミネルヴィニ_prompt_1

## REGN
1. **投資判断**: 【買い】（問題なし）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜8基準適合（5章）、高値+1.2%（10章）[1, 2]
- 避けるべき時期（決算など）｜なし｜52日後（規定なし）[3]
- 悪材料｜なし｜12/5報道のみ（7章）[4]
3. **現状パターンと価格**:
- 現状パターン: A（2年高値上抜け）
- 本日の発注: 翌日の寄り付きで成行
4. **注意点**: 損切り規定10%以内（13章）[5]。2〜3%超追随注意[2]。

## 1_ミネルヴィニ_prompt_2

## CBOE
1. **投資判断**: 【買い】停止理由なし[1]。
2. **止める理由の確認**:
   - 本が禁じる形・状況｜なし｜5・10章適合[1]
   - 避けるべき時期（決算など）｜なし｜7章規定なし(60日後)[2]
   - 悪材料｜なし｜7・8章該当なし(12/1-3)[3]
3. **現状パターンと価格**:
   - 現状パターン: A（2年高値上抜き）
   - 本日の発注: 翌日の寄り付きで成行
4. **注意点**: 出来高0.65倍。+3%超追随禁止(10章)[1]。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | -3.6% | +3.3% | -15.2% | 5位 | 12% | 横ばい（-19.0%、+1.2%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | -4.0% | +0.4% | -24.3% | 6位 | 0% | 下落（-21.9%、-1.3%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | -1.3% | +1.8% | -37.3% | 7位 | 22% | 横ばい（-16.4%、+2.9%） |
| 光・通信・ネットワーク | 9 | +1.5% | +17.1% | -1.9% | 3位 | 56% | 下落（-8.2%、-0.8%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | -1.2% | +2.9% | -8.8% | 4位 | 16% | 下落（-11.1%、-1.3%） |
| AIプラットフォーム・クラウド | 11 | -2.5% | +3.6% | -0.7% | 2位 | 18% | 下落（-9.3%、-0.4%） |
| AIソフト・セキュリティ・ITサービス | 14 | +2.2% | +0.0% | +6.9% | 1位 | 36% | 上昇（+3.1%、+3.3%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **横ばい**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 721.14、100日線 756.40、20日前の線 758.32。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 8991.85、直近60取引日の最高値 13217.82 から -32.0%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-11-23〜2026-12-07）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 62件 | 14件 | 4.8 | 30件（1.9） | **悪いニュースが続いている** |
| AIサーバー・ストレージ・メモリ・端末（9） | 13件 | 12件 | 2.8 | 32件（3.6） | **良いニュースが多い** |
| AIプラットフォーム・クラウド（11） | 12件 | 4件 | 1.5 | 2件（0.2） |  |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 25件 | 1件 | 1.4 | 4件（0.2） |  |
| 光・通信・ネットワーク（9） | 4件 | 1件 | 0.6 | 3件（0.3） |  |
| AIソフト・セキュリティ・ITサービス（14） | 7件 | 0件 | 0.5 | 11件（0.8） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 1件 | 1件 | 0.2 | 5件（0.6） |  |

印のグループ（半導体）の最近の見出し: 2026-12-07 Micron Technology Tumbles After Wall Street Downgrade : 기업주식정보 : JKN（재경일보）／2026-12-07 Nvidia stock leads chip sector lower as Micron gets a downgrade（Yahoo Finance）／2026-12-07 A 65-Year-Old Who Bought 1,000 Micron Shares at $237 a Year Ago Just Saw Bernstein’s Downgrade Knock It Lower. Here’s What’s Left of His $490,000 Gain（Yahoo Finance）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-07 Apple Watch Ultra 5 and Series 13 could come with this big convenience upgrade（Stuff）／2026-12-07 Sandisk: The Market Is Getting The NAND Cycle Wrong (Rating Upgrade) (NASDAQ:SNDK)（Seeking Alpha）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -32.0%（−15%以下が条件）、●A 前の1年の上げ +97.0%（+80%以上）、・B 雇用の伸び 111千人/月（2026-10まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝2つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -8.5%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 22%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Lodging | +1.1% | +2.1% | +23.9% | +9.4% | +34.8% |
| 2 | Advertising Agencies | -2.2% | +9.2% | +21.1% | -19.7% | -33.2% |
| 3 | Discount Stores | -1.3% | +1.4% | +19.4% | +10.6% | +17.0% |
| 4 | REIT - Hotel & Motel | +4.1% | +6.7% | +19.1% | +16.4% | +58.2% |
| 5 | Beverages - Wineries & Distilleries | +5.3% | +3.1% | +18.9% | +5.6% | -4.3% |
| 6 | Consulting Services | +3.9% | -0.1% | +18.1% | +18.6% | -2.8% |
| 7 | Furnishings, Fixtures & Appliances | +5.0% | +6.6% | +16.8% | +40.1% | +24.2% |
| 8 | Broadcasting | +2.1% | +14.5% | +16.7% | +16.5% | -0.5% |
| 9 | Household & Personal Products | +2.0% | +3.5% | +15.4% | +21.2% | +17.4% |
| 10 | Medical Distribution | -0.3% | +1.7% | +15.0% | +34.1% | +24.1% |
| 11 | Diagnostics & Research | +1.8% | +3.0% | +14.8% | +39.7% | +19.4% |
| 12 | Insurance Brokers | -0.1% | +1.4% | +13.3% | +26.9% | +8.7% |
| 13 | Drug Manufacturers - General | +1.5% | +1.8% | +13.2% | +19.8% | +27.9% |
| 14 | Information Technology Services | +4.7% | +1.7% | +13.1% | +5.8% | -16.7% |
| 15 | Home Improvement Retail | -1.1% | +1.1% | +13.1% | +13.2% | -1.6% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 140位、Semiconductor Equipment & Materials 138位、Computer Hardware 142位、Communication Equipment 106位、Electronic Components 127位、Software - Infrastructure 91位、Software - Application 82位、Internet Content & Information 109位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| SNDK | AIサーバー・ストレージ・メモリ・端末 | -11.4% | 1.3倍 | 90.83 | 下 | 77 | 下落相場 |
| TSLA | AIプラットフォーム・クラウド | -10.4% | 2.0倍 | 368.12 | 下 | 21 | レンジ |
| VRT | データセンターの電力・冷却・部品・受託製造・建設 | -8.8% | 1.1倍 | 174.77 | 下 | 3 | 下げ |
| CRWD | AIソフト・セキュリティ・ITサービス | -8.2% | 1.3倍 | 245.47 | 上 | 98 | 上げ |
| NBIS | AIプラットフォーム・クラウド | -7.8% | 0.8倍 | 93.71 | 下 | 2 | 下落相場 |
| ALAB | 半導体 | -7.4% | 0.8倍 | 186.61 | 下 | 20 | 下げ |
| GEV | データセンターの電力・冷却・部品・受託製造・建設 | -6.8% | 1.2倍 | 731.42 | 下 | 15 | 下落相場 |
| MU | 半導体 | -6.7% | 1.0倍 | 678.12 | 下 | 96 | 下げ |
| DDOG | AIソフト・セキュリティ・ITサービス | -6.4% | 1.3倍 | 174.64 | 下 | 32 | 下げ |
| STX | AIサーバー・ストレージ・メモリ・端末 | -6.2% | 0.5倍 | 509.63 | 下 | 36 | 下落相場 |
| FLEX | データセンターの電力・冷却・部品・受託製造・建設 | -6.0% | 0.7倍 | 69.55 | 下 | 7 | 下げ |
| DELL | AIサーバー・ストレージ・メモリ・端末 | -5.9% | 1.0倍 | 334.14 | 下 | 96 | 下げ |
| SMCI | AIサーバー・ストレージ・メモリ・端末 | -5.9% | 0.7倍 | 23.08 | 下 | 2 | 下落相場 |
| TER | 半導体製造装置・材料・設計ソフト・計測 | -5.9% | 0.9倍 | 221.81 | 下 | 4 | 下落相場 |
| NVDA | 半導体 | -5.7% | 1.5倍 | 130.87 | 下 | 3 | 下落相場 |
| CRWV | AIプラットフォーム・クラウド | -5.7% | 1.0倍 | 45.23 | 下 | 0 | 下落相場 |
| FTNT | AIソフト・セキュリティ・ITサービス | -5.5% | 1.5倍 | 168.39 | 上 | 98 | 上げ |
| WDC | AIサーバー・ストレージ・メモリ・端末 | -5.3% | 0.5倍 | 298.83 | 下 | 28 | 下落相場 |
| GLW | 光・通信・ネットワーク | -5.2% | 0.6倍 | 107.10 | 下 | 8 | 下落相場 |
| JCI | データセンターの電力・冷却・部品・受託製造・建設 | -5.0% | 1.3倍 | 137.04 | 下 | 40 | 下げ |
| FFIV | 光・通信・ネットワーク | -0.0% | 2.2倍 | 395.88 | 上 | 82 | 上げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

| 銘柄 | 種類 | 前日比 | 出来高（50日平均の倍） | RS | 終値 |
|---|---|---|---|---|---|
| TGT | 1年の高値更新 | +1.1% | 0.9倍 | 97 | 178.70 |
| REGN | 1年の高値更新 | +1.6% | 1.3倍 | 97 | 1035.23 |
| CBOE | 1年の高値更新 | +3.3% | 0.6倍 | 96 | 383.52 |
| A | 1年の高値更新 | +0.3% | 0.7倍 | 95 | 184.95 |
| LH | 1年の高値更新 | +0.7% | 0.7倍 | 95 | 384.33 |

- ほかに3銘柄: ADP（1年の高値更新、RS 93）、DGX（1年の高値更新、RS 93）、DIS（1年の高値更新、RS 92）

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 90.83 | -47.0% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 428.69 | -22.1% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 577.12（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-04の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

パターン: A＝最新の足で採用ルールの条件が成立（押し目・ミネルヴィニ・新高値V2は翌日の寄り付きで成行、急落の底は合図の日の終値の2%下に指値で3取引日待つ。2026-11-03 ユーザー採用）。条件の成立が目前の銘柄（B）は、予約の注文をやめたので節6-3に参考として出す（2026-10-25 ユーザー決定）。

| 銘柄 | グループ | パターン | 種類 | ルールの過去の成績 | 終値 | 前日比 | RS | 50日線の傾き | 局面 | 当てはまった条件 | 次回決算予定日 | 注文の目安 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NVDA | 半導体 | A | 逆張り: ボリンジャー メソッドIII | 3位（勝率68%・1回平均+1.5%） | 130.87 | -5.7% | 3 | -12.3% | 下落相場 | %b=0.045（<0.05）、21日II%=+0.025（>0） | 2027-02-24（79日後） | 翌日の寄り付きで買い。損切り: 買値の15%下。手じまい: 買った日の夜から、売りの指値をその日の上部バンド（今日 179.61）に置き、毎晩その日の値に置き直す。**元の株で買う**（2倍ETF NVDU のある銘柄だが、S&P500が20週線で「下落」の局面のため。案1）。**株数の目安: 18株**（2,384ドル÷130.87。今日の終値。寄り付きの値段で変わる）、購入金額 約2,356ドル |
| REGN | テーマの外（Biotechnology） | A | 順張り: 新高値（V2、担当: ミネルヴィニ） | 1位（勝率45%・1回平均+2.1%） | 1035.23 | +1.6% | 97 | +8.2% | 上昇相場 | テーマの外の強い銘柄のRS上位10以内（6位）、トレンドテンプレート8条件、RS 97（≧90）、終値が直前20日の最高値（終値）1018.84を上回る、上げ下げの出来高比（50日）1.60（≧1.3）、終値が直前2年の最高値1022.69以上（上値のレジスタンスなし） | 2027-01-28（52日後） | 翌日の寄り付きで買い。損切り: 買値の15%下。手じまい: 引けで50日線を割った翌日の寄り付き。**株数の目安: 2株**（2,384ドル÷1035.23。今日の終値。寄り付きの値段で変わる）、購入金額 約2,070ドル |
| CBOE | テーマの外（Financial Data & Stock Exchanges） | A | 順張り: 新高値（V2、担当: ミネルヴィニ） | 1位（勝率45%・1回平均+2.1%） | 383.52 | +3.3% | 96 | +11.0% | 上昇相場 | テーマの外の強い銘柄のRS上位10以内（7位）、トレンドテンプレート8条件、RS 96（≧90）、終値が直前20日の最高値（終値）376.58を上回る、上げ下げの出来高比（50日）2.07（≧1.3）、終値が直前2年の最高値378.83以上（上値のレジスタンスなし） | 2027-02-05（60日後） | 翌日の寄り付きで買い。損切り: 買値の15%下。手じまい: 引けで50日線を割った翌日の寄り付き。**株数の目安: 6株**（2,384ドル÷383.52。今日の終値。寄り付きの値段で変わる）、購入金額 約2,301ドル |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

- 2倍ETF: 2倍ETFがある銘柄（ユーザーがムームー証券で買えることを確認した38銘柄のうち、目減りが年15%未満のもの）は、株の代わりに2倍ETFを買う（2026-10-04 ユーザー決定。`バックテスト結果/2倍ETFを使う決まり.md`。年率 約27%→約33%、確定した損益だけの最大下落率 約30%→約31%、含み損込みは約33%→約45%）。買う金額は株と同じ（資金の25%）。合図・損切り（元の株の買値の15%下＝ETFでは約30%下）・手じまいはすべて元の株の値段で判定する。指値・逆指値はETFの値段に直して置く。どのETFかは `新分析ツール/2倍ETFの対応表.json`（売買代金が1日500万ドル以上で、直近1年の目減りが一番小さいもの）。**2倍ETFで買うのは、S&P500が20週線（100日線）で「上昇」の局面のときだけ。横ばい・下落の局面では元の株で買う**（案1、2026-10-13 ユーザー採用。買う日に決め、買った後は局面が変わってもそのまま持つ。`バックテスト結果/流れ（市場の局面）を使う形.md`）。

- ルールの過去の成績: 今の売りのルールで、後知恵なしの監視銘柄・2015年〜の全部の合図の1回ごとの成績（2026-10-02計算、`新分析ツール/バックテスト結果/ルールごとの成績.md`）。順位は1回平均（1回の売買で平均いくら増えるか）の順。表はパターン（A→B）ごとに、この順位の良い順に並べた（表示の順番だけ。買う順番・件数の上限は変えていない。候補の選び方を変えても成績は変わらなかったため。2026-10-02 ユーザーの指示）。著者には渡さない。

- 悪いニュースが続いているグループ（半導体）の候補（記録だけ。売買のルールは変えない。著者には渡さない）: NVDA

- 候補の数: 空き枠4（同時保有4銘柄まで。保有2、うち今日ルールの売りが成立2）＋予備2件まで表に出した（2026-10-25 ユーザー決定）。省いた候補はない。

- テーマの外の候補（グループが「テーマの外」）: 監視銘柄の候補で枠が埋まらないときに使う（監視銘柄の候補を先に買う）。S&P500の今の構成銘柄のうち監視銘柄でない銘柄から、RS≧90・30週線が上向きで終値がその上・業種の3カ月の強さが上位20%の19銘柄を調べ、空き枠2つ分まで出した。バックテストでは、テーマの外の強い銘柄で空き枠を埋めると、テーマが弱い時期の成績が支えられた（`バックテスト結果/半導体・AIに特化した場合.md`。2026-10-01 ユーザー決定）。

- RS≧80の押し目（ボリンジャーIII）は、バックテストで成績がより安定していた（PF3.27、最大下落20%）。

## 6-3. 参考: 条件の成立が目前の銘柄（予約は注文しない・著者には送らない）

2026-10-25 ユーザー決定: 予約（逆指値・指値）の注文はやめ、参考の表示だけにする。毎朝のツールと同じ条件・値段で予約の約定をバックテストに入れると、どの形も年率が下がった（後知恵なし 35.7%→30.7〜34.2%、87銘柄 45.6%→34.2〜42.6%。`バックテスト結果/点検_2026-10-25/`）。引けで条件がそろえば、翌朝の節6に買いの候補（A）として出る。各ルールでRSの高い順に2件まで。

| 参考の銘柄 | グループ | 種類 | 終値 | 前日比 | RS | 当てはまった条件 | 条件がそろう目安の価格（注文はしない） |
|---|---|---|---|---|---|---|---|
| AAPL | AIサーバー・ストレージ・メモリ・端末 | ミネルヴィニ（ピボットの手前） | 349.46 | +1.0% | 80 | ピボット（ベースの高値、2026-11-13）360.83まで3.3%、ベース15日・調整幅6% | 360.83（この値を上回って引け、ほかの条件もそろうと翌朝の買いの候補（A）。目安） |
| ALAB | 半導体 | ボリンジャー メソッドIII（%bが0.05未満に近い） | 186.61 | -7.4% | 20 | %b=0.076（0.05まであと少し）、21日II%=+0.193（>0） | 185.16（この値より下で引けると翌朝の買いの候補（A）。目安） |
| AMAT | 半導体製造装置・材料・設計ソフト・計測 | ボリンジャー メソッドIII（%bが0.05未満に近い） | 312.06 | -3.0% | 9 | %b=0.175（0.05まであと少し）、21日II%=+0.029（>0） | 299.95（この値より下で引けると翌朝の買いの候補（A）。目安） |


# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-07 米国引け時点。調査日 2026-12-08 JST）

## テーマ全体の下げの原因
- 確かめた方法: headlines.md の1節・2節・3節の見出しを読んだ。検索は個別銘柄と決算の確認のみ。
- きっかけ（見出しより）: 12/4 AMD下落「OpenAIが第4四半期の目標を下回った」（Benzinga 12/4）、「OpenAIの売上不足報道でAI光通信が下落、Coherent -7%・ALAB -7%」（TIKR 12/4）。12/2 ALAB下落はマーベルCEOが「UALinkスイッチの市場はもうない」と発言（24/7 Wall St. 12/2）。
- 12/7（月）: テスラとSpaceXが経営統合協議を打ち切り、TSLA -10.4%（CNBC・MarketWatch 12/7）。Nvidiaが半導体株を主導して下落（Yahoo Finance 12/7）。Bernstein がマイクロンを「ホールド」に格下げ（BigGo・Yahoo Finance 12/7）。Goldman が NAND価格の懸念でSNDKの目標株価を引き下げ、SNDK -11.9%（GuruFocus 12/7）。
- 広がった先: ネオクラウド。CoreWeave が30億ドルの株式募集（24/7 Wall St. 12/7）、Nebius はデータセンターの遅れと資金調達の懸念で下落（Benzinga 12/7）、IREN -8%。Bloomberg Intelligence「AIクラウド支出の追い風はほぼ弱まった」（24/7 Wall St. 12/7）。
- 信用: オラクルのCDSが過去最高、12/14の決算を前に株が -3.7%（TradingView 12/7）。BISはAI債務の拡大が国債利回りにほとんど影響していないと指摘、無秩序な売りは見ていない（MLQ.ai・Crypto Briefing 12/7）。
- 市場全体: ナスダック約360ポイント安、NYダウ340ドル安で3日続落、「AIの収益懸念」（ロイター・福井新聞 12/7）。暗号資産の下落がAI懸念を再燃（WSJ 12/7）。トランプ氏がFRBに大幅利下げを要求（Benzinga 12/7）。
- 報道の呼び名: 「〇〇ショック」の名前は見つからなかった（日本語見出し「ショック 株」で確認、該当なし）。

## 引け後・時間外の材料
- テーマの銘柄で時間外±5%以上の動きは headlines.md の表に出ていない（SNDK -0.7%、AMD +0.0%、NVDA -0.3%、REGN +0.4%、CBOE +0.4%）。
- 他社: テスラとSpaceXの協議打ち切りでTSLAは時間外 -8%（株探 12/7）、Anthropic関連銘柄が時間外 -5%（株探 12/7）、Salesforce は弱い第4四半期見通しで時間外 -11%（TIKR 12/7）。F5が AIエージェント・セキュリティのZenityを7億ドルで買収（SDxCentral 12/7）。

## SNDK
- 12/7 -11.4%。GoldmanがNAND価格の懸念で目標株価を引き下げ（GuruFocus 12/7）。BernsteinのMark Li氏のメモリ価格警告でも下落との報道（24/7 Wall St. 12/7）。
- 同日、Bernsteinのマイクロン格下げ（ホールド、自社株買いとDRAM上昇は織り込み済み）が出てメモリ株全体が下落（BigGo・Yahoo Finance 12/7）。
- 反対の材料: Seeking Alpha が格上げ「市場はNANDサイクルを誤解している」（12/7）。Benzingaは「ストラテジストは25%の戻りを見る」と報じた（12/7）。
- 悪材料: あり（アナリストの目標引き下げ、メモリ価格への懸念）。

## AMD
- 12/7 -5.0%。「AI支出への疑念と買われ過ぎの警告」（GuruFocus 12/7）、12/4は OpenAI の第4四半期目標未達で下落（Benzinga・Yahoo Finance 12/4）。
- 悪材料: あり（OpenAIの目標未達報道）。会社固有の不祥事・下方修正は確認できず。

## NVDA
- 12/7 -5.7%、1週 -14.1%。12/4 のAI取引への不安（Yahoo Finance）、ジェンセン・フアン氏への精査が続く（Axios 12/4）、ワシントンでの問題（Barron's 12/2）。12/7はマイクロン格下げを受け半導体株を主導して下落（Yahoo Finance 12/7）。
- 次回決算: 2027-02-24（scan.md）。公式発表の確認は取得不可。
- 悪材料: あり（規制・政治面の報道、AI支出への懸念）。

## REGN
- 直近の材料: 12/5 ヘルスケアは11月にS&P500より堅調、REGNが上昇を主導（Seeking Alpha 12/5）。12/4 第3四半期決算を評価する記事（FXEmpire）。
- 決算: 直近（2026年10月30日発表）EPS Beat（調整後 $20.07、予想 約$16.1〜16.3）、売上 Beat（$5.1B、予想 $4.56〜4.60B）、ガイダンス: 通期の粗利率見通しを提示。売上・EPSの見通し上方修正の明確な記載は確認できず。
- 予想の修正（直近30日）: 確認できず。格上げ・格下げも確認できず。
- 悪材料: 確認できず。

## CBOE
- 12/3 11月の取引高が前年比増（MT Newswires）、12/3 取締役2名の選任（PR Newswire）、12/1 Interactive Brokersが Cboe の予測市場向けバイナリーオプションを提供（Seeking Alpha）。
- 決算: 直近（2026年10月30日発表）EPS Beat（調整後 $3.63、予想 $3.43）、売上 Beat（純収益 $712.2M、予想 $708.9M）、ガイダンス: 通期の純収益成長率の目標を「10代後半」へ引き上げ（上回る）。
- 予想の修正（直近30日）: 確認できず。
- 悪材料: 確認できず。

## 監視外の注目銘柄（4-2節）
- TGT: 1年高値更新。新CEOの再建計画、アナリストの目標引き上げ、55年連続の増配（Nasdaq・247WallSt 2026-11-30）。12月の高値更新を直接説明する見出しは見つからなかった。
- A（アジレント）: 第4四半期（10月期）決算が予想を上回り、決算日に約6%上昇、年初来 +35.6%、1年高値（Barchart、日付は12月初めと推定）。
- LH（ラボコープ）: 第3四半期決算が予想を上回り通期見通しを引き上げて過去最高値（Stocktwits 2026-10-28）。12月の更新理由は見つからなかった。
- REGN・CBOE は上記の節を参照。

## 主要な急落銘柄（scan.md 4節。下記以外の銘柄は原因の見出しなし）
- TSLA: SpaceXとの統合協議の打ち切り（価格・評価額の不一致）で -10.4%（CNBC・MarketWatch・SiliconANGLE 12/7）。
- NBIS: データセンターの遅れと資金調達の懸念（Benzinga 12/7）。同日、CoreWeaveの30億ドルの株式募集（24/7 Wall St. 12/7）。
- VRT: 原因の見出しは見つからなかった。GE Vernova は高値から33%安（24/7 Wall St. 12/7）。
- CRWD: 12/7 下落、Benzinga・TradingView が報じたが理由は確認できず。Barron's は Anthropic 関連の下げを列挙（12/7）。IBD は Anthropic が Dario Amodei 氏の警告で下落と報じた。
- ALAB: 12/2 のマーベルCEO発言（UALink）、12/4 OpenAI売上不足の報道（上記）。
- MU: Bernsteinの格下げ（ホールド）で下落（Yahoo Finance・BigGo 12/7）。
- 他（GEV・DDOG・STX・FLEX・DELL・SMCI・TER・CRWV・FTNT・WDC・GLW・JCI）: 個別の原因の見出しは見つからなかった。FFIV は F5 が Zenity を7億ドルで買収（SDxCentral 12/7）。

## テーマ全体の大きなニュース（直近1週間）
- 12/7 NYSE・ナスダックが1日23時間の取引を開始（CBS・NYT・BBC 12/7）。
- 12/15 は Anthropic 関連で大きな日になるとの予想記事（Nasdaq/Motley Fool 12/7）。マイクロン決算は12/17、オラクル決算は12/14（TradingView・報道）。


# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: なし
- 1週で+5%以上のグループ: なし

## 0. 時間外（引け後）の値動き（2026-12-07 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| SNDK | 保有 | 90.86 | 90.27（17:18 ET） | -0.7% |
| REGN | 候補 | 1035.42 | 1039.00（16:47 ET） | +0.4% |
| CBOE | 候補 | 383.22 | 384.56（16:52 ET） | +0.4% |
| NVDA | 候補 | 130.83 | 130.48（17:18 ET） | -0.3% |
| AMD | 保有 | 428.76 | 428.81（17:17 ET） | +0.0% |

## 1. 市場全体（2026-12-07）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/7 Nasdaq | Prediction: Dec. 15 Will Be a Massive Day for the Stock Market (Hint: Anthropic Is Why)
- 12/7 CBS News | Stock trading is expanding to 23 hours a day. Here's how it works.
- 12/7 ABC News - Breaking News, Latest News and Videos | What to know about the new stock market trading hours
- 12/7 The New York Times | Wall Street’s Biggest Stock Markets Introduce Round-the-Clock Trading
- 12/7 BBC | New 23-hour-a-day Wall Street trading kicks off

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/7 Benzinga | Stock Market Today: Dow, S&P 500, Nasdaq Futures Mixed After Trump Calls for a ‘Giant’ Fed Rate Cut — MOD
- 12/7 The Motley Fool | Stock Market Today, Dec. 7: Nasdaq Slides as Nvidia's Troubles Deepen and Tesla Plunges 10% on SpaceX Merger Fallout
- 12/7 Kiplinger | Nvidia, Tesla Drag the Nasdaq Down 360 Points: Stock Market Today
- 12/7 Investor's Business Daily | Techs Tumble: Nvidia Hits AI. Tesla, SpaceX End Merger Talks.
- 12/7 Yahoo Finance | S&P 500 Today: What Investors Need to Know Before the Stock Market Opens

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/7 Reuters | 米国株式市場＝続落、ＡＩ成長巡る懸念が重し テスラ急落
- 12/7 Yahoo!ファイナンス | 米国株式市場＝続落、ＡＩ成長巡る懸念が重し テスラ急落(ロイター)
- 12/7 沖縄タイムス社 | ＮＹ株３日続落、３４０ドル安
- 12/7 福井新聞社 | ＮＹ株続落、３４０ドル安 ＡＩ収益懸念で売り優勢 | 全国のニュース

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/7 Yahoo Finance | Nvidia stock leads chip sector lower as Micron gets a downgrade
- 12/7 The Motley Fool | The Best 3 AI Chip Stocks to Buy With $1,000 Heading Into 2027
- 12/7 Nasdaq | 5 Stocks to Boost Your Portfolio on Robust Jump in Semiconductor Sales
- 12/7 WSJ | Asian Markets Turn Lower as Crypto Crash Revives AI Fears
- 12/7 ETF Database | 100 Consistently Profitable Stocks Held Up as Tech Slid

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/7 Crypto Briefing | BIS says AI debt boom has barely moved sovereign yields
- 12/7 CEO Magazyn | Higher borrowing costs hit companies as BIS flags mounting AI credit risk
- 12/7 CTOL Digital Solutions | Fed, BOJ and ECB Set for December Hikes as Real Yields and AI Credit Spreads Squeeze 2027 Refinancing
- 12/7 TradingView | Oracle Stocks Fall 3.69% as Record CDS Spreads Shadow December 14 Results
- 12/7 MLQ.ai | BIS sees no disorderly AI selloff as hyperscaler bond sales jump eightfold

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/7 TBS NEWS DIG | 【株価はFRBの"ハト派転換"次第】エコノミスト末廣徹／政治不安と利上げが招く調整局面／米雇用統計が示す“停滞感”／米金利5%は「買い」の水準か／日銀 利上げ“伝達”の思惑【The Priority】
- 12/7 三菱マテリアル GOLDPARK | 雇用統計ショックで金急騰
- 12/7 ブルーモ証券 | 【金融占星術×相場分析】ダブル逆行の答え合わせと2027年の展望、2040年まで日本株が強気な理由
- 12/7 Yahoo!ファイナンス | キオクシア：自社株買いはインパクト大だが、目標株価は維持(トウシル)
- 12/7 note | 「減益決算」の見出しだけで売った人は損をした？テルモ（4543）の調整後営業利益24%増という実力と、975億円ショックを買い場に変えるための3つのチェックポイント｜日本個別株デューデリジェンスセンター

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/7 Yahoo Finance | NYSE Introduces Extended Trading Hours, Expanding Market Access for Global Investors
- 12/7 WHEC.com | Wall Street is staying open nearly 24 hours a day during the week
- 12/7 BigGo Finance | J.P. Morgan Securities Admits Erroneous Order That Sent 16 Taiwan Weighted Stocks to Limit-Down in After-Hours Odd-Lot Trading, Absorbs NT$19.8 Million Loss
- 12/7 TIKR.com | Salesforce Sinks 11% After Hours as a Soft Q4 Guide Overshadows a Record $11.6 Billion Quarter
- 12/7 BusinessToday Malaysia | US Stocks Begin Extended Trading, But Thin Volumes Remain A Concern
- 12/7 Vietnam.vn | Some Wall Street stock exchanges have extended trading hours to 23 hours a day.
- 12/7 qz.com | Nasdaq and NYSE Arca's overnight trading follows a 25-year push
- 12/7 Saxo | Extended Trading Hours

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/7 株探 | ロブロックスが時間外で６％高＝米国株個別
- 12/7 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | オイル・ドリ株、コスト高の逆風にもかかわらず増収で上昇
- 12/7 BigGo ファイナンス | バーンスタイン、米マイクロンを「ホールド」に格下げ－自社株買いとDRAM上昇は既に株価に織り込み済み
- 12/7 株探 | 米株価指数先物 時間外取引 ナスダックは引き続き軟調
- 12/7 BigGo ファイナンス | 米バンク・オブ・アメリカ、ロブロックスを「買い」に格上げ AIによるゲーム供給ブームで目標株価を67%引き上げ80ドルに
- 12/7 株探 | アンソロピック、時間外で５％安＝米国株個別
- 12/7 株探 | テスラとスペースＸ、経営統合協議を打ち切り テスラ株は時間外で８％安＝米国株個別
- 12/7 株探 | 東京株式（大引け）＝３２１円安、ＡＩ・半導体株中心に下値模索続く

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/7 Bloomberg.com | Watch AI Worries Continue, Tesla and SpaceX Call Off Merger Talks
- 12/7 SDxCentral | F5 to acquire AI agent security startup Zenity for $700M
- 12/7 SiliconANGLE | SpaceX, Tesla end merger talks after price disagreements
- 12/7 Cox Automotive Inc. | AI Works For You. Make Sure It Understands the Job
- 12/7 CRN | The 10 Biggest Merger And Acquisition Deals In 2026
- 12/7 TechCrunch | Tesla, SpaceX call off merger over disagreements on valuation
- 12/7 CTech | Tesla and SpaceX abandon mega-merger talks, dealing blow to Musk's AI ambitions
- 12/7 BigGo Finance | SpaceX-Tesla Merger Rumors Ignite Rally; Space Satellites, Robots, AI Security Emerge as Three Bright Spots

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-12-01〜2026-12-07 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 -11.4%、1週 +1.1%、時間外 -0.7%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/2 Yahoo Finance | Why Sandisk Stock Is Down Today
- 12/3 Investing.com | Why is SanDisk stock surging today?
- 12/7 Benzinga | SanDisk Stock Drops 12% Today — And Why Some Strategists See 25% Rebound

#### Yahooファイナンス
検索語: `SNDK`
- 12/7 24/7 Wall St. | A 65-Year-Old Who Bought 1,000 SanDisk Shares at $228 a Year Ago Just Watched a Memory-Price Warning From Bernstein’s Mark Li Send It Down 12%. Here’s What’s Left of His $591,000 Gain
- 12/7 Barrons.com | Micron Stock Is Waiting on Buybacks. What Happens When They Come.
- 12/7 GuruFocus.com | Sandisk Stocks Fall 11.87% as Goldman Cuts Target on NAND Pricing Worries

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 -5.0%、1週 +0.2%、時間外 +0.0%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Yahoo Finance | Why Advanced Micro Devices Stock Is Down Today
- 12/4 Benzinga | AMD Stock Sinks as OpenAI Misses Q4 Targets
- 12/7 Nasdaq | Why Advanced Micro Devices Stock Was Falling Today

#### Yahooファイナンス
検索語: `AMD`
- 12/7 24/7 Wall St. | $1,000 in Nvidia Stock vs. $1,000 in AMD: Which Could Be Worth More by 2030?
- 12/7 24/7 Wall St. | The DOJ Just Blew Up the Bear Case on Nvidia—Why I Can’t Stop Buying a 103%-Growth Monopoly at $139
- 12/7 GuruFocus.com | AMD Stocks Fall 6.01% as Overbought Warning Meets AI Spending Doubts

### NVDA（NVIDIA Corporation、候補、半導体、前日比 -5.7%、1週 -14.1%、時間外 -0.3%）

#### Googleニュース
検索語: `NVIDIA stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/2 Barron's | Nvidia Stock Falls: Its Washington Problem Isn’t Over
- 12/4 Yahoo Finance | Nvidia stock drops amid renewed AI trade jitters
- 12/4 Axios | Jensen Huang scrutiny lingers as Nvidia stock plunges
- 12/7 Nasdaq | Nvidia Stock Falls Below $140: Is Now the Time to Buy?

#### Yahooファイナンス
検索語: `NVDA`
- 12/7 AFP | AI worries pull down stocks again ahead of Fed meeting
- 12/7 Investor's Business Daily | Dow Jones Futures: Nasdaq Nears Bearish Signal; Tesla, Nvidia, Anthropic, CrowdStrike Lead Big Losers
- 12/7 Investor's Business Daily | Stock Market Today: Dow Falls, Megacaps Shine; Anthropic Skids Amid This Dario Amodei Warning (Live Coverage)

### REGN（Regeneron Pharmaceuticals, Inc.、候補、時間外 +0.4%）

#### Googleニュース
検索語: `Regeneron Pharmaceuticals stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/2 MarketWatch | Regeneron Pharmaceuticals Inc. stock underperforms Wednesday when compared to competitors despite daily gains
- 12/4 Trefis | What Could Send Regeneron Stock Higher In The Next Six Months?
- 12/4 FXEmpire | Regeneron Pharmaceuticals Rises on Strong Q3 Earnings and Institutional Buying
- 12/5 Seeking Alpha | Healthcare sector holds up better than S&P 500 in November; IDEXX, Regeneron lead gains

#### Yahooファイナンス
検索語: `REGN`
- 12/4 Investing.com | Alvotech stock jumps after FDA approves JYELEI as interchangeable biosimilar
- 12/4 MT Newswires | Sector Update: Healthcare

### CBOE（Cboe Global Markets, Inc.、候補、時間外 +0.4%）

#### Googleニュース
検索語: `Cboe Global Markets stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/1 Seeking Alpha | Interactive Brokers adds Cboe KPI binary options to prediction markets offerings (IBKR:NASDAQ)
- 12/3 Briefs Finance | Cboe Posts November Trading Volumes, with Footnotes Investors Should Not Skip
- 12/3 Yahoo Finance | What is the VIX? The fear index explained.
- 12/6 Investor's Business Daily | NYSE, Nasdaq Launch 23-Hour Trading: What You Need To Know

#### Yahooファイナンス
検索語: `CBOE`
- 12/3 MT Newswires | Cboe Global Markets Reports Higher November Trading Volume
- 12/3 PR Newswire | Cboe Enhances Trading Floor Visitor Experience with Opening of New State-of-the-Art Customer Experience Center
- 12/3 PR Newswire | Cboe Global Markets Announces Election of Japan Mehta and Thomas Stoddard to Board of Directors

## 3. 引けまでに大きく下げた銘柄（2026-12-01〜2026-12-07 の見出し）

### TSLA（Tesla, Inc.、AIプラットフォーム・クラウド、前日比 -10.4%、1週 -11.0%、時間外 -0.1%）

#### Googleニュース
検索語: `Tesla stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/7 MarketWatch | Tesla’s stock slides as SpaceX merger talks are called off, but one analyst sees a ‘silver lining’
- 12/7 CNBC | Tesla stock sinks after SpaceX merger talks end. What investors can expect next
- 12/7 Benzinga | Tesla Stock Plunges 11% As Elon Musk's SpaceX Merger Dream Falls Apart
- 12/7 Schaeffer's Investment Research | Tesla Stock Plunges After SpaceX Merger Talks Collapse

#### Yahooファイナンス
検索語: `TSLA`
- 12/7 Associated Press | How major US stock indexes fared Monday 12/7/2026

### VRT（Vertiv Holdings Co、データセンターの電力・冷却・部品・受託製造・建設、前日比 -8.8%、1週 -6.9%、時間外 +0.1%）

#### Googleニュース
検索語: `Vertiv stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/2 Yahoo Finance Singapore | Vertiv Drops 14% in a Month: Should You Buy the Stock on the Dip?
- 12/3 Trefis | Is Vertiv Stock Still A Buy After Its Slide?
- 12/4 Nasdaq | Wall Street Analysts See a 53.61% Upside in Vertiv (VRT): Can the Stock Really Move This High?

#### Yahooファイナンス
検索語: `VRT`
- 12/7 24/7 Wall St. | GE Vernova Stock Is Down 33% From Its Record. Time to Buy the Dip?
- 12/7 GlobeNewswire | Data Center Liquid Cooling Market Forecast to Grow from $6.30 Billion (2026) to $14.95 Billion by 2032, Profiling Vertiv, Schneider Electric, CoolIT Systems & 31 Other Key Players
- 12/7 GlobeNewswire | Trends & Strategies in the $3.9+ Bn Data Center Rack Enclosures Market 2026-2031, Featuring Vertiv, Schneider Electric, Eaton, Rittal, nVent, Legrand, Chenbro Micom, Hammond Manufacturing, Chatsworth Products

### CRWD（CrowdStrike Holdings, Inc.、AIソフト・セキュリティ・ITサービス、前日比 -8.2%、1週 +4.3%、時間外 -0.1%）

#### Googleニュース
検索語: `CrowdStrike stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/3 Yahoo Finance | Why Is CrowdStrike Stock Surging Today?
- 12/3 Yahoo Finance | CrowdStrike Stock Soars After Frost & Sullivan Names It a Visionary Leader
- 12/7 TradingView | CrowdStrike stock falls 7%: why is this analyst bullish on the stock?
- 12/7 Benzinga | Why Is CrowdStrike Stock Falling on Monday?

#### Yahooファイナンス
検索語: `CRWD`
- 12/7 Barrons.com | Tesla, SpaceX, Nvidia, Oracle, CoreWeave, Coinbase, and More Stocks That Explain Today’s Market
- 12/7 GuruFocus.com | Wall Street Spots New Winners in the AI Stock Boom
- 12/7 Insider Monkey | CrowdStrike Holdings (CRWD) Positioned to Secure Expanding Enterprise AI Agent Ecosystem

### NBIS（Nebius Group N.V.、AIプラットフォーム・クラウド、前日比 -7.8%、1週 -1.7%、時間外 +0.8%）

#### Googleニュース
検索語: `Nebius stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/4 Seeking Alpha | Nebius: Deep Dive After Q3 Results And Why I'm Back In The Stock (Rating Upgrade)
- 12/7 Investor's Business Daily | Nebius Soars As Bigger Loss Tops Views, Revenue Beats
- 12/7 Benzinga | Nebius Group Stock Tumbles on Data Center Delays and Funding Concerns—What’s Next?
- 12/7 Investing.com | Why is Nebius stock sliding today?

#### Yahooファイナンス
検索語: `NBIS`
- 12/7 24/7 Wall St. | CoreWeave CFO Nitin Agrawal Says ‘We’ve Spent Years Developing and Proving This Model.’ The Stock Is Down 3% After a $3 Billion Share Offering, and Nebius Is Falling 5%
- 12/7 24/7 Wall St. | ‘Eye-Wateringly High,’ Says Elon Musk of Offers to Rent SpaceX’s GPU Clusters. The Stock Is Down 2% Anyway. Here’s What It Means for a 65-Year-Old With $150,000 in SpaceX
- 12/7 24/7 Wall St. | ‘Nearly Every Enabling Condition Has Since Weakened,’ Says Bloomberg Intelligence’s Mandeep Singh of AI Cloud Spending. IREN Is Down 8% and Has Lost 65% This Year

### ALAB（Astera Labs, Inc.、半導体、前日比 -7.4%、1週 -14.9%、時間外 -0.1%）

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
- 12/4 TIKR | Coherent Sinks 7%, Astera Labs Down 7% as OpenAI Revenue Shortfall Report Hits AI Optics
