# テーマ監視 2026-12-14

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -32.8%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -32.8%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 3つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -49.7% | +1.0% | **売り** | 終値 86.2 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -25.7% | +0.5% | **売り** | 終値 408.5 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

- 並びは上の「買う順番」の表と同じ（RSの高い順。勝率の高い順ではない）。注文の値段・株数・逆指値は上の表を見る。勝率・1回平均は、そのルールの過去の成績（後知恵なしの監視銘柄・2015年〜の全部の合図）。
- 空き枠: 4（同時保有4銘柄まで。保有2、うちルールの売り2）。著者が【様子見】の候補を見送るかはユーザーが決める。

| 順 | 銘柄 | ルール | 過去の勝率 | 過去の1回平均 | RS | 時間外 | ルールの判定 | 著者の判定 |
|---|---|---|---|---|---|---|---|---|
| 1 | DELL（デル・テクノロジーズ） | 逆張り: 急落の底（担当: コナーズ） | 65% | +2.1% | 84 | +0.9% | 買い（指値 292.64、3取引日まで） | 【様子見】（コナーズ） |
| 2 | DELL（デル・テクノロジーズ） | 逆張り: 急落の底（担当: コナーズ）（指値の2日目） | 65% | +2.1% | 84 | +0.9% | 買い（指値 294.78、3取引日まで） | 【様子見】（コナーズ） |

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: ステージ3（30週線横ばい。第2章）[1]。
2. **グループごとの局面**:
- 半導体｜ステージ4｜線下かつ下向き [2]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜線下かつ下向き [2]
- AIサーバー・ストレージ・メモリ・端末｜判定不能｜線+2.0%・乖離-20.3% [2]
- 光・通信・ネットワーク｜ステージ4｜線下かつ下向き [2]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜線下かつ下向き [2]
- AIプラットフォーム・クラウド｜ステージ4｜線下かつ下向き [2]
- AIソフト・セキュリティ・ITサービス｜判定不能｜線横ばい・前局面不明 [2]
3. **転換の兆し**: テーマの30週線横ばい（第2章）、5グループの30週線割れ下落（第3章）、NASDAQ100の30週線下落（第8章）が該当 [1, 3, 4]。50日線・割合・S2・特殊な下げ・ニュースはマニュアルに規定なし [5, 6]。
4. **テーマの外**: 判定不能（ヒートマップの記載なし）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_コナーズ_prompt_1

## DELL
1. **投資判断**: 【様子見】（200日線下）
2. **止める理由の確認**:
- 本が禁じる形・状況｜あり｜第4章（200日線下）[1]
- 避けるべき時期（決算など）｜なし｜マニュアルに規定なし [2]
- 悪材料｜判定不能｜ニュース省略（マニュアルに規定なし）[2]
3. **現状パターンと価格**:
- 現状パターン: A（条件成立）
- 本日の発注: 翌日の寄り付きで成行（見送り）
4. **注意点**: 200日線下は見送り（第4章）[1]。ストップ不使用（第6章）[3]。

## 1_ボリンジャー_prompt_1

## AMD（AMD）
1. **投資判断**: 【保有継続】（早期手じまい理由なし）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜危険な売り形なし（第13・20章）[1, 2]
- 避けるべき時期（決算など）｜なし｜マニュアルに規定なし
- 悪材料｜判定不能｜ニュース省略で判定不能
3. **現状パターンと価格**:
- 現状パターン: 保有中
- 売りの予約注文: 指値521.05（現在値比+27.6%、第20章）[3]
4. **注意点**: 損切り・大陰線条件成立済み、未売却なら翌寄り付き売却。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | -3.7% | -15.3% | -19.0% | 5位 | 6% | 下落（-20.2%、-0.2%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | -3.5% | -15.1% | -19.4% | 6位 | 11% | 下落（-21.9%、-2.1%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | -5.1% | -11.4% | -25.4% | 7位 | 0% | 横ばい（-20.3%、+2.0%） |
| 光・通信・ネットワーク | 9 | -0.0% | +4.6% | -7.0% | 3位 | 67% | 下落（-7.6%、-1.0%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | -3.1% | -7.2% | -7.9% | 4位 | 5% | 下落（-13.0%、-1.8%） |
| AIプラットフォーム・クラウド | 11 | -0.9% | -8.8% | -1.6% | 1位 | 27% | 下落（-10.8%、-1.1%） |
| AIソフト・セキュリティ・ITサービス | 14 | -4.7% | -5.5% | -6.2% | 2位 | 29% | 横ばい（-1.0%、+2.9%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **下落**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 697.43、100日線 754.85、20日前の線 759.18。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 8886.08、直近60取引日の最高値 13217.82 から -32.8%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-12-01〜2026-12-14）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 35件 | 33件 | 4.2 | 41件（2.6） | **悪いニュースが続いている** |
| AIプラットフォーム・クラウド（11） | 16件 | 11件 | 2.5 | 4件（0.4） |  |
| 光・通信・ネットワーク（9） | 9件 | 4件 | 1.4 | 8件（0.9） |  |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 5件 | 16件 | 1.1 | 10件（0.5） |  |
| AIサーバー・ストレージ・メモリ・端末（9） | 3件 | 5件 | 0.9 | 29件（3.2） | **良いニュースが多い** |
| 半導体製造装置・材料・設計ソフト・計測（9） | 3件 | 3件 | 0.7 | 12件（1.3） |  |
| AIソフト・セキュリティ・ITサービス（14） | 6件 | 2件 | 0.6 | 13件（0.9） |  |

印のグループ（半導体）の最近の見出し: 2026-12-14 Nvidia Price Target Cut Over Growing AI Financing Risks（TradingView）／2026-12-14 Nvidia Price Target Cut to $151 by Top-Rated Analyst on Neocloud Funding Risks（TipRanks）／2026-12-14 Broadcom: Upside Just Got Cut In Half (Rating Downgrade)（Seeking Alpha）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-14 Apple price target raised to $400 from $365 at Citi（TipRanks）／2026-12-14 Apple Plans Major AI Server Upgrade in 2027 to Improve Siri and Apple Intelligence（The Mac Observer）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -32.8%（−15%以下が条件）、●A 前の1年の上げ +91.3%（+80%以上）、●B 雇用の伸び 47千人/月（2026-11まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝3つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -8.8%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 18%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | +6.7% | +7.8% | +24.1% | -9.3% | -32.2% |
| 2 | Lodging | -2.6% | -1.9% | +19.5% | +4.1% | +29.9% |
| 3 | Consulting Services | -0.0% | +2.9% | +16.2% | +20.2% | -4.7% |
| 4 | Beverages - Wineries & Distilleries | -3.9% | -0.2% | +14.9% | +3.6% | -5.9% |
| 5 | Discount Stores | -3.6% | -2.3% | +14.6% | +5.3% | +12.2% |
| 6 | Medical Distribution | -1.4% | -1.6% | +13.9% | +26.9% | +21.6% |
| 7 | Mortgage Finance | +3.5% | +12.2% | +13.8% | +3.7% | -27.4% |
| 8 | Furnishings, Fixtures & Appliances | -7.5% | +1.6% | +13.6% | +19.2% | +10.7% |
| 9 | Household & Personal Products | -2.9% | +0.8% | +13.3% | +12.8% | +15.5% |
| 10 | REIT - Hotel & Motel | -4.7% | -2.2% | +12.9% | +7.9% | +43.9% |
| 11 | Home Improvement Retail | -3.6% | -2.1% | +12.2% | +2.6% | -6.5% |
| 12 | Restaurants | -1.1% | +3.2% | +11.9% | +3.9% | +4.9% |
| 13 | Leisure | -2.6% | -3.2% | +11.8% | -0.6% | -4.7% |
| 14 | Security & Protection Services | -1.4% | +0.8% | +10.9% | +22.0% | +15.9% |
| 15 | Apparel Manufacturing | -3.7% | -5.8% | +10.0% | -11.7% | -3.8% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 139位、Semiconductor Equipment & Materials 135位、Computer Hardware 141位、Communication Equipment 82位、Electronic Components 120位、Software - Infrastructure 104位、Software - Application 85位、Internet Content & Information 116位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| DDOG | AIソフト・セキュリティ・ITサービス | +6.4% | 1.3倍 | 176.00 | 下 | 36 | 下げ |
| MPWR | 半導体 | -5.4% | 0.8倍 | 1288.30 | 下 | 72 | 下げ |
| INTC | 半導体 | -5.1% | 0.7倍 | 51.86 | 下 | 8 | 下落相場 |
| TXN | 半導体 | -5.1% | 0.8倍 | 261.85 | 下 | 77 | 下げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

該当なし

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 86.20 | -49.7% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 408.50 | -25.7% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 521.05（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-11の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

パターン: A＝最新の足で採用ルールの条件が成立（押し目・ミネルヴィニ・新高値V2は翌日の寄り付きで成行、急落の底は合図の日の終値の2%下に指値で3取引日待つ。2026-11-03 ユーザー採用）。条件の成立が目前の銘柄（B）は、予約の注文をやめたので節6-3に参考として出す（2026-10-25 ユーザー決定）。

| 銘柄 | グループ | パターン | 種類 | ルールの過去の成績 | 終値 | 前日比 | RS | 50日線の傾き | 局面 | 当てはまった条件 | 次回決算予定日 | 注文の目安 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DELL | AIサーバー・ストレージ・メモリ・端末 | A | 逆張り: 急落の底（担当: コナーズ） | 2位（勝率65%・1回平均+2.1%） | 298.61 | -0.7% | 84 | -18.0% | 下げ | 直前5日の最高値（終値）から-15.6%下落（−15%以上）、RSI(2)=8.6（≦10）、急落の前は50日線＞200日線。市場全体の局面: S&P500 横ばい／NASDAQ100 下落 | 2027-02-25（73日後） | 指値買い 292.64（合図の日 2026-12-14 の終値 298.61 の2%下。今日から3取引日。届かなければ見送り、途中で終値が5日線を上回ったら取り消す）。損切り: 約定した値段の15%下。手じまい: 終値が5日線（今日 325.08）を上回った翌日の寄り付き（コナーズ）。**元の株で買う**（2倍ETF DLLL のある銘柄だが、S&P500が20週線で「下落」の局面のため。案1）。**株数の目安: 8株**（2,384ドル÷292.64。注文の価格）、購入金額 約2,341ドル |
| DELL | AIサーバー・ストレージ・メモリ・端末 | A | 逆張り: 急落の底（担当: コナーズ）（指値の2日目） | 2位（勝率65%・1回平均+2.1%） | 298.61 | -0.7% | 84 | -18.0% | 下げ | 2026-12-11の合図: 直前5日の最高値（終値）から-15.3%下落（−15%以上）、RSI(2)=9.4（≦10）、急落の前は50日線＞200日線。市場全体の局面: S&P500 横ばい／NASDAQ100 下落。その後まだ指値に届かず、終値は5日線以下 | 2027-02-25（73日後） | 指値買い 294.78（合図の日 2026-12-11 の終値 300.80 の2%下。今日から2取引日。届かなければ見送り、途中で終値が5日線を上回ったら取り消す）。損切り: 約定した値段の15%下。手じまい: 終値が5日線（今日 325.08）を上回った翌日の寄り付き（コナーズ）。**元の株で買う**（2倍ETF DLLL のある銘柄だが、S&P500が20週線で「下落」の局面のため。案1）。**株数の目安: 8株**（2,384ドル÷294.78。注文の価格）、購入金額 約2,358ドル |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

- 2倍ETF: 2倍ETFがある銘柄（ユーザーがムームー証券で買えることを確認した38銘柄のうち、目減りが年15%未満のもの）は、株の代わりに2倍ETFを買う（2026-10-04 ユーザー決定。`バックテスト結果/2倍ETFを使う決まり.md`。年率 約27%→約33%、確定した損益だけの最大下落率 約30%→約31%、含み損込みは約33%→約45%）。買う金額は株と同じ（資金の25%）。合図・損切り（元の株の買値の15%下＝ETFでは約30%下）・手じまいはすべて元の株の値段で判定する。指値・逆指値はETFの値段に直して置く。どのETFかは `新分析ツール/2倍ETFの対応表.json`（売買代金が1日500万ドル以上で、直近1年の目減りが一番小さいもの）。**2倍ETFで買うのは、S&P500が20週線（100日線）で「上昇」の局面のときだけ。横ばい・下落の局面では元の株で買う**（案1、2026-10-13 ユーザー採用。買う日に決め、買った後は局面が変わってもそのまま持つ。`バックテスト結果/流れ（市場の局面）を使う形.md`）。

- ルールの過去の成績: 今の売りのルールで、後知恵なしの監視銘柄・2015年〜の全部の合図の1回ごとの成績（2026-10-02計算、`新分析ツール/バックテスト結果/ルールごとの成績.md`）。順位は1回平均（1回の売買で平均いくら増えるか）の順。表はパターン（A→B）ごとに、この順位の良い順に並べた（表示の順番だけ。買う順番・件数の上限は変えていない。候補の選び方を変えても成績は変わらなかったため。2026-10-02 ユーザーの指示）。著者には渡さない。

- 悪いニュースが続いているグループ（半導体）の候補（記録だけ。売買のルールは変えない。著者には渡さない）: なし

- 候補の数: 空き枠4（同時保有4銘柄まで。保有2、うち今日ルールの売りが成立2）＋予備2件まで表に出した（2026-10-25 ユーザー決定）。省いた候補はない。

- テーマの外の候補（グループが「テーマの外」）: 監視銘柄の候補で枠が埋まらないときに使う（監視銘柄の候補を先に買う）。S&P500の今の構成銘柄のうち監視銘柄でない銘柄から、RS≧90・30週線が上向きで終値がその上・業種の3カ月の強さが上位20%の16銘柄を調べ、空き枠2つ分まで出した。バックテストでは、テーマの外の強い銘柄で空き枠を埋めると、テーマが弱い時期の成績が支えられた（`バックテスト結果/半導体・AIに特化した場合.md`。2026-10-01 ユーザー決定）。

- RS≧80の押し目（ボリンジャーIII）は、バックテストで成績がより安定していた（PF3.27、最大下落20%）。

## 6-3. 参考: 条件の成立が目前の銘柄（予約は注文しない・著者には送らない）

2026-10-25 ユーザー決定: 予約（逆指値・指値）の注文はやめ、参考の表示だけにする。毎朝のツールと同じ条件・値段で予約の約定をバックテストに入れると、どの形も年率が下がった（後知恵なし 35.7%→30.7〜34.2%、87銘柄 45.6%→34.2〜42.6%。`バックテスト結果/点検_2026-10-25/`）。引けで条件がそろえば、翌朝の節6に買いの候補（A）として出る。各ルールでRSの高い順に2件まで。

| 参考の銘柄 | グループ | 種類 | 終値 | 前日比 | RS | 当てはまった条件 | 条件がそろう目安の価格（注文はしない） |
|---|---|---|---|---|---|---|---|
| INTC | 半導体 | ボリンジャー メソッドIII（%bが0.05未満に近い） | 51.86 | -5.1% | 8 | %b=0.127（0.05まであと少し）、21日II%=+0.088（>0） | 50.89（この値より下で引けると翌朝の買いの候補（A）。目安） |


# ニュース（サブエージェントの調査）

# ニュース調査（米国取引日 2026-12-14、本日JST 2026-12-15）
出典は headlines.md の見出し（媒体・日付）。見出しの題名だけを根拠にし、本文は読んでいない。

## テーマ全体の下げの原因
当たる条件: 2節のS2（SOX 最高値から-32.8%）、早めの警告あり。確認は headlines.md の見出しで行い、足りない銘柄だけWebSearchした。
- 市場全体: 「ＮＹ株４日続落、494ドル安 ＡＩ先行き懸念で売り優勢」（京都新聞・沖縄タイムス 12/14）、「半導体株に売り ＡＩ巡る懸念根強く」（ロイター 12/14）、「Stocks End Lower as Chip Stocks Crumble」（Barchart 12/14）、S&P500は一時上げたが-1.2%で引け（Globe and Mail 12/14）。
- 信用（借金）: 「Nvidia Price Target Cut Over Growing AI Financing Risks／…on Neocloud Funding Risks」（TradingView・TipRanks 12/14）、「AI Infrastructure Buildout Might Slow But Won't Stop, Yardeni Research Says — Flags Debt Financing Risks」（TradingView 12/14）、「Oracle Earnings Due After the Bell: Debt Fears Loom Over $664 Billion Backlog」（Around Prague 12/14）。「Nscale explored Ionic Digital merger as financial pressures mounted」（WTVB/Reuters 12/14）。社債利回り・CDS・格付けの数字を示す見出しは見つからなかった。
- 同日に別業界: 「Dow's Rebound Fails as JPMorgan, Goldman Sachs Slump」（Kiplinger 12/14）。「Anthropic Falls On OpenAI, IPO Lockup Expiry」（IBD 12/14）。
- 材料: 引け後にOracleが決算、クラウド売上+80%（OCI 約100億ドル）・AI関連売上+146%で予想を上回り時間外+3%前後、一方で設備投資308億ドルでフリーキャッシュフローがマイナス（CNBC・bloomingbit・BigGo 12/14）。Micronの決算（木曜）とNvidiaの輸出規制審査が控える（BigGo 12/14）。11月PPIも今週（トウシル 12/14）。
- Broadcom格下げ「Upside Just Got Cut In Half (Rating Downgrade)」（Seeking Alpha 12/14）。ハードウェア系: JPMorganがHPを格下げ（Investing.com・Invezz 12/14）。
- 「〇〇ショック」の呼び名: 見出しに該当するものは見つからなかった（検索語「ショック 株」）。Dell・SMCIについては「Nvidiaの証言と台湾の輸出調査」「Nvidiaが取引を止めた」「AIサーバーのリースへ移行」（24/7 Wall St. 12/11、同 12/8、Beinsure 12/12）。
- まとめ: AIの資金調達（借金）への懸念が続き、半導体が売られた。市場全体（S&P500 -1.2%）にも広がった。VIX・ハイイールド債の数字は確認していない。

## 引け後・時間外の材料
- SNDK: 時間外 +1.0%（87.00）。原因の見出しは見つからなかった（市場全体はOracle決算後の上げ）。
- DELL: 時間外 +0.9%（301.30）。原因の見出しは見つからなかった。
- AMD: 時間外 +0.5%（410.50）。原因の見出しは見つからなかった。
- 時間外 ±5%以上の監視銘柄: 表になし。テーマの材料: Oracle決算（上記）で時間外+3%前後（bloomingbit 12/14）。

## SNDK（保有）
- 時間外 +1.0%。±5%未満。
- 12/9 Benzinga「Why Is Sandisk Stock Falling Wednesday?」、12/10 Motley Fool「Why Sandisk Stock Just Dropped」、12/10 Investing.com「…sliding today?」。中身は読んでいない。
- 12/14 GuruFocus「Sandisk +9.18% メモリ反発、Micron決算前」、24/7 Wall St.「Susquehannaのメモリ強気で+5%」。
- 悪材料: 確認できず（下げの原因を示す見出しの題名のみ）。

## AMD（保有）
- 時間外 +0.5%。前日比-2.8%。
- 12/14 24/7 Wall St.「ARKが先週AMDを1,100万ドル購入。AMDは1カ月で-25%」。12/10 Yahoo Finance「AMDは市場全体より大きく下落」。
- 個別の悪材料の見出しは見つからなかった。半導体全体の下げ。
- 悪材料: 確認できず。

## DELL（候補）
- 時間外 +0.9%。1週 -10.6%。
- 12/11 Barron's「The 2 Threats That Are Dragging Dell Stock Down」、12/12 Beinsure「Nvidiaが AIサーバーのリースに移行し、Dell -9%」、12/11 24/7 Wall St.「Dell -8%、NvidiaのTestimonyと台湾の輸出調査でAIサーバー株が下落」。
- 次回決算: 2027-02-25（scan.mdの値。公式発表の見出しは確認していない）。
- 悪材料: あり（Nvidia関連の需要・供給への懸念報道。上の見出しの題名のみ）。

## DDOG（前日比 +6.4%）
- 原因となる見出しは headlines.md にない。WebSearch（「Datadog DDOG stock jumps December 14 2026」）でも12/14の記事は出なかった。原因となるニュースは見つからなかった。
- 同グループ（AIソフト）は1週-4.7%。12/14は「Anthropicは下げ相場に逆行」（Benzinga 12/14）の見出しがあるが、DDOGとの関連は確認できていない。

## MPWR（前日比 -5.4%）
- WebSearch（「Monolithic Power Systems MPWR stock falls December 14 2026」）で12/14の記事は出なかった。原因となるニュースは見つからなかった。
- 半導体全体の売り（Reuters・Barchart 12/14）と同日。個別材料は確認できず。

## INTC（前日比 -5.1%）
- 12/14 24/7 Wall St.「Intelは本日-4%、1カ月で-16%。2026年の上げの一部を消した」。
- WebSearch（「Intel INTC stock down December 14 2026 why」）で12/14の個別記事は出なかった。12/2 Motley Fool「Terafabが遅れている」、12/7「OpenAIの売上が予想を下回った報道でAI株安」の見出しが近い時期にあるが、12/14の原因とは確認できていない。
- 原因となる個別ニュースは見つからなかった。半導体全体の売りと同日。

## TXN（前日比 -5.1%）
- 12/14の個別見出しなし。WebSearch（「Texas Instruments TXN stock drop December 14 2026」）でも出なかった。原因となるニュースは見つからなかった。半導体全体の売りと同日。

## テーマ全体に関わる大きなニュース（直近1週間）
- Oracle決算（12/14引け後）: クラウド売上急増、設備投資・フリーキャッシュフロー懸念。
- Nvidiaの目標株価引き下げ（AI資金調達リスク、12/14）、Broadcom格下げ（12/14）。
- NvidiaのTestimony・台湾の輸出調査・輸出規制審査（24/7 Wall St. 12/11、BigGo 12/14）。Micron決算が木曜。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: AIサーバー・ストレージ・メモリ・端末（-5.1%）
- 1週で+5%以上のグループ: なし

## 0. 時間外（引け後）の値動き（2026-12-14 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| SNDK | 保有 | 86.17 | 87.00（17:19 ET） | +1.0% |
| DELL | 候補 | 298.57 | 301.30（17:18 ET） | +0.9% |
| AMD | 保有 | 408.37 | 410.50（17:19 ET） | +0.5% |

## 1. 市場全体（2026-12-14）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/14 Eurasia Business News | Wall Street Falls as AI Concerns Pressure Global Markets
- 12/14 Kiplinger | Dow's Rebound Fails as JPMorgan, Goldman Sachs Slump: Stock Market Today
- 12/14 Forbes | Stock Market Outlook For 2027— What Investors Can Expect In The First 6 Months
- 12/14 24/7 Wall St. | Stock Market Today: Dow, S&P 500, and Nasdaq in Focus at the Opening Bell
- 12/14 Benzinga | Stock Market Today: Wall Street Sinks at Midday, Anthropic Bucks the Selloff Ahead of Oracle Earnings

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/14 The Motley Fool | Stock Market Today, Dec. 14: Stellantis Slides After Production Cuts and Analyst Downgrades
- 12/14 Benzinga | Stock Market Today: Dow Jones, S&P 500, Nasdaq 100 Futures Rise as Trump Hints at Renewed US Offensive Ag
- 12/14 Investor's Business Daily | Dow Jones Futures Rise, Anthropic Falls On OpenAI, IPO Lockup Expiry. Oracle, Micron Earnings Ahead.
- 12/14 The Motley Fool | Stock Market Today, Dec. 14: Oracle's AI Revenue Surges 146%, but Massive Spending Raises Questions

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/14 Yahoo!ニュース | 米国株式市場＝下落、半導体株に売り ＡＩ巡る懸念根強く（ロイター）
- 12/14 Reuters | 米国株式市場＝下落、半導体株に売り ＡＩ巡る懸念根強く
- 12/14 沖縄タイムス社 | ＮＹ株続落、４９４ドル安 ＡＩ先行き懸念で売り優勢
- 12/14 京都新聞デジタル | ＮＹ株４日続落、４９４ドル安

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/14 Reuters | Wall Street falls with chip stocks; AI concerns linger
- 12/14 Yahoo Finance | Wall St up as megacaps, chip stocks recoup losses
- 12/14 Barchart.com | Stocks End Lower as Chip Stocks Crumble
- 12/14 The Motley Fool | Taiwan Semiconductor Manufacturing vs. ASML: Which AI Stock Will Outperform in 2027?

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/14 9fin | The price of extreme weather — When climate risk moves credit spreads
- 12/14 investingLive | Four things Oracle's results tell markets about a bruised AI trade
- 12/14 01net | New York Life Investment Management Unpacks the “AI Trade” to Identify Opportunities in 2027 Global Fixed Income Outlook
- 12/14 Forbes | The Best CD Rates Of December 2026 (Up To 5.40% APY)
- 12/14 TradingView | AI Infrastructure Buildout Might Slow But Won’t Stop, Yardeni Research Says — Flags Debt Financing Risks

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/14 トウシル | 今週はオラクル決算と11月PPIが試金石に。不安定な米国株は反転できるか
- 12/14 Bloomberg | 予想外の展開続いた株式市場、混沌の1年－翻弄されたストラテジスト
- 12/14 マネーポストWEB | 《リーマン・ショック時も「フルポジ」を貫いた億り人が警鐘》下落相場で絶対にやってはいけない「値ごろ感」買い 「キオクシアHDは機関投資家も手を出しにくい状況」と指摘
- 12/14 Yahoo!ファイナンス | 米国株に連動するETFに詳しい方いますか。 銘柄コード2243の... - お金にまつわるお悩みなら【教えて！ お金の先生 証券編】
- 12/14 週プレNEWS［週刊プレイボーイのニュースサイト］ | 【画像・写真】かつて写真の現像用機械を作っていたノーリツ鋼機のサバイバル戦術とは？【坂本慎太郎の街歩き投資ラボ】 (2ページ目)

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/14 CNBC | Oracle stock pops on earnings beat and 80% jump in cloud revenue
- 12/14 ChartMill | After-Hours Market Movers: Biggest Gainers and Losers Following Today's US Close
- 12/14 The Defiant | QCP Posts Tokenized Fund Shares as After-Hours Margin
- 12/14 Seeking Alpha | Kestra Medical Technologies loses 13% after hours on fiscal Q2 results (KMTS)
- 12/14 The Globe and Mail | S&P 500 drops 1.2% after an early gain for US stocks quickly evaporates
- 12/14 bloomingbit | Oracle Cloud Infrastructure Revenue More Than Doubles to $10 Billion, Tops Estimates; Shares Rise 3% After Hours
- 12/14 Around Prague | Oracle Earnings Due After the Bell: Debt Fears Loom Over $664 Billion Backlog

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/14 BigGo ファイナンス | 米オラクル、クラウド売上146%増で予想上回るも308億ドルの設備投資でフリーキャッシュフローがマイナスに
- 12/14 トウシル | 日経平均は不安定な展開。AI株の乱高下続く中で、オラクル決算と防衛関連株が相場の鍵に
- 12/14 kabu-ir.com | 【米国株式】ＮＹダウ４９４ドル安、主要３指数下落、オラクルは好決算で時間外上昇
- 12/14 Moomoo | メモリ関連株の買い支えは持続、エヌビディアは依然として上値抑制
- 12/14 BigGo ファイナンス | オラクル第2四半期決算が注目の的、アナリストが目標株価を引き下げる中、AIセンチメントはAstra投入が鍵に
- 12/14 BigGo ファイナンス | Oracle上昇・Anthropic下落、テック株で明暗分かれる…G20開幕にFRB理事の公聴会も
- 12/14 BigGo ファイナンス | マイクロンの決算とエヌビディアの輸出規制審査が交錯、AI半導体株の攻防が激化

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/14 WTVB | Exclusive-Nscale explored Ionic Digital merger in recent days as financial pressures mounted, sources say
- 12/14 MedTech Dive | Oura closes acquisition of Counsel Health
- 12/14 Reuters | UK antitrust regulator blocks Nexfibre's takeover of rival Netomnia
- 12/14 WardsAuto | How AI is helping dealers drive customer vehicle acquisition
- 12/14 Yahoo Finance | SciSparc Signs Non-Binding Agreement to Acquire Approximately 52% Stake in AI-Powered Drone Technology Company
- 12/14 FF News | Alloy Report: Account Takeover Overtakes Synthetic Fraud as AI Reshapes Financial Risk
- 12/14 remio | AI Korea Factory Acquisition Adds Indiana Base
- 12/14 OrangeSlices AI | HHS Acquisition Transformation Briefing & HHS FY27 Expiring Contracts

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-12-08〜2026-12-14 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 +0.7%、1週 -5.1%、時間外 +1.0%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/9 Benzinga | Why Is Sandisk Stock Falling Wednesday?
- 12/10 The Motley Fool | Why Sandisk Stock Just Dropped
- 12/10 Investing.com | Why is SanDisk stock sliding today?
- 12/14 24/7 Wall St. | SanDisk Stock Could Be Entering a Different Kind of Memory Supercycle

#### Yahooファイナンス
検索語: `SNDK`
- 12/14 24/7 Wall St. | A 67-Year-Old Who Bought 1,000 SanDisk Shares at $30 Just Watched a Susquehanna Memory Call Send It Up 5%. Here’s How Much His Gain Has Grown
- 12/14 GuruFocus.com | SanDisk Stocks Surge 9.18% in a Memory Rebound Before Micron's Thursday Report
- 12/14 GuruFocus.com | Seagate Stocks Climb 5.18% as Storage Rallies Despite Its CFO's Pricing Warning

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 -2.8%、1週 -4.7%、時間外 +0.5%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/9 Investing.com | Why is Advanced Micro Devices stock rallying today?
- 12/10 Yahoo Finance | Advanced Micro Devices (AMD) Suffers a Larger Drop Than the General Market: Key Insights
- 12/11 Benzinga | Advanced Micro Devices Short Interest Falls From November Peak
- 12/14 Trefis | How Low Can AMD Stock Go From Here?

#### Yahooファイナンス
検索語: `AMD`
- 12/14 24/7 Wall St. | Broadcom Is Up 11% in a Week, and Nomura Sees Custom AI Chip Shipments Roughly Doubling. What Will It Take to Get AVGO Stock Back to $400?
- 12/14 24/7 Wall St. | Cathie Wood’s ARK Bought $11 Million of AMD Last Week While Selling NVIDIA. AMD Stock Has Sunk 25% in a Month Despite a 94% Gain This Year
- 12/14 24/7 Wall St. | Intel Is Down 4% Today and 16% Over the Past Month, Erasing Part of Its Big 2026 Rally. What Will It Take to Get INTC Stock Back to $60?

### DELL（Dell Technologies Inc.、候補、AIサーバー・ストレージ・メモリ・端末、前日比 -0.7%、1週 -10.6%、時間外 +0.9%）

#### Googleニュース
検索語: `Dell stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/11 Benzinga | Why Is Dell Technologies Stock Falling Friday?
- 12/11 Investing.com | Why is Dell Technologies stock sliding today?
- 12/11 Barron's | The 2 Threats That Are Dragging Dell Stock Down
- 12/12 Beinsure | Dell stock falls 9% as Nvidia shifts to AI server leasing

#### Yahooファイナンス
検索語: `DELL`
- 12/14 GlobeNewswire | Data Center Storage Market Forecast to Grow from $64.94 Billion (2026) to $132.64 Billion by 2032, Profiling Dell, NetApp, Pure Storage, HPE, IBM & 21 Other Key Players
- 12/14 Simply Wall St. | US Stock Market Today: S&P 500 Futures Rise As Bond Yield Relief Builds
- 12/14 TIKR | Apple Used to “Squeeze Component Suppliers.” AI Buyers “Cannot Secure Enough Memory,” per SemiAnalysis. Micron Holds the Leverage Now

## 3. 引けまでに大きく下げた銘柄（2026-12-08〜2026-12-14 の見出し）

### HPQ（HP Inc.、AIサーバー・ストレージ・メモリ・端末、前日比 -3.1%、1週 -11.0%、時間外 +0.0%）

#### Googleニュース
検索語: `HP stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/8 Business Insider | HP Inc. (HPQ) Stock Price and Data
- 12/11 Yahoo Finance | Is HP Stock Outperforming the Nasdaq?
- 12/14 Investing.com | HP stock falls as JPMorgan warns of tougher PC, print markets
- 12/14 Invezz | HP stock falls as JPMorgan downgrade flags tougher outlook for 2027

#### Yahooファイナンス
検索語: `HPQ`
- 12/11 Simply Wall St. | HP (HPQ) Stock Fair Value Edges Higher After Split Analyst Views On Q4
- 12/11 Yahoo Finance | Soaring prices of smartphones, laptops, and game consoles hit holiday shoppers' wallets thanks to AI

### SMCI（Super Micro Computer, Inc.、AIサーバー・ストレージ・メモリ・端末、前日比 -1.8%、1週 -8.1%、時間外 +0.6%）

#### Googleニュース
検索語: `Super Micro Computer stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/8 Yahoo Finance | Why Super Micro Computer Stock Slumped Today
- 12/8 24/7 Wall St. | Super Micro Stock Slides After Nvidia Reveals It Blocked Deals
- 12/9 Trefis | Should You Sell Super Micro Computer Stock Now?
- 12/10 TIKR.com | Super Micro Falls 4%, Dell Down 6% as Rate-Hike Sell-Off Hits AI Server Stocks

#### Yahooファイナンス
検索語: `SMCI`
- 12/11 24/7 Wall St. | Super Micro Is Down 22% in a Month as Dell Sinks 8% Today and AI Server Stocks Reel From NVIDIA’s Testimony and a Taiwan Export Probe
- 12/11 24/7 Wall St. | The Average Social Security Check Will Be $2,170 a Month in 2027. Here’s How Much It Takes in PFFD’s Preferred Stocks to Match It
- 12/11 Simply Wall St. | Can Super Micro Computer (SMCI) Turn 99.9% Uptime Into An AI Services Edge?
