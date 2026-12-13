# テーマ監視 2026-12-11

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -30.6%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -30.6%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 3つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -50.1% | +0.8% | **売り** | 終値 85.59 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -23.6% | +0.4% | **売り** | 終値 420.28 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

- 並びは上の「買う順番」の表と同じ（RSの高い順。勝率の高い順ではない）。注文の値段・株数・逆指値は上の表を見る。勝率・1回平均は、そのルールの過去の成績（後知恵なしの監視銘柄・2015年〜の全部の合図）。
- 空き枠: 4（同時保有4銘柄まで。保有2、うちルールの売り2）。著者が【様子見】の候補を見送るかはユーザーが決める。

| 順 | 銘柄 | ルール | 過去の勝率 | 過去の1回平均 | RS | 時間外 | ルールの判定 | 著者の判定 |
|---|---|---|---|---|---|---|---|---|
| 1 | DELL（デル・テクノロジーズ） | 逆張り: 急落の底（担当: コナーズ） | 65% | +2.1% | 86 | +0.7% | 買い（指値 294.78、3取引日まで） | 【様子見】（コナーズ） |

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 判定不能（30週線「横ばい」のみで上下位置や先行局面が不明、S1/S3区別不可。第2章）[1-3]
2. **グループごとの局面**:
- 半導体｜判定不能｜線下・上向きでS1/S3不明[1, 2]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜線下・下向き[3, 4]
- AIサーバー・ストレージ・メモリ・端末｜判定不能｜線下・上向きでS1/S3不明[1, 2]
- 光・通信・ネットワーク｜ステージ4｜線下・下向き[3, 4]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜線下・下向き[3, 4]
- AIプラットフォーム・クラウド｜ステージ4｜線下・下向き[3, 4]
- AIソフト・セキュリティ・ITサービス｜判定不能｜線下・上向きでS1/S3不明[1, 2]
3. **転換の兆し**: あり。4業種とNASDAQ100の30週線「下落」（第3・7・8章のS4基準）[5-7]、RSの市場割れ（第1・7章）[8, 9]が該当。早めの警告やSOX-30.6%はマニュアルに規定なし。
4. **テーマの外**: 判定不能（ヒートマップ省略のため）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_コナーズ_prompt_1

## DELL（DELL）
1. **投資判断**: 【様子見】（200日線下側[1]）
2. **止める理由の確認**:
- 本が禁じる形・状況｜あり｜200日線363.17の下（第4章・ルールブック5節）[1, 2]
- 避けるべき時期（決算など）｜なし｜決算76日後、規定なし（第11・14章）[3, 4]
- 悪材料｜なし｜見送り規定なし（第3章、12/11報道）[5]
3. **現状パターンと価格**:
- 現状パターン: A（RSI(2)=9.4成立）
- 本日の発注: 翌日の寄り付きで成行（見送り）
4. **注意点**: 第6章は損切り逆指値を禁じる[6]。

## 1_ボリンジャー_prompt_1

## AMD（AMD）
1. **投資判断**: 【保有継続】（早期手じまい不要）[1, 2]
2. **止める理由の確認**:
   - 本が禁じる形・状況｜なし｜M型等非該当（第13・20章）[1, 3]
   - 避けるべき時期（決算など）｜なし｜マニュアルに規定なし[4]
   - 悪材料｜判定不能｜個別ニュース省略（第15章）[5]
3. **現状パターンと価格**:
   - 現状パターン: 保有中（バンド内）[1]
   - 売りの予約注文: なし
4. **注意点**: 損切り・大陰線条件が成立済みに留意。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | -3.9% | -11.4% | -13.1% | 5位 | 19% | 横ばい（-17.6%、+0.1%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | -2.4% | -14.4% | -15.8% | 6位 | 0% | 下落（-20.8%、-1.9%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | -8.5% | -10.4% | -28.8% | 7位 | 0% | 横ばい（-20.2%、+2.2%） |
| 光・通信・ネットワーク | 9 | -0.5% | +2.6% | -3.0% | 3位 | 67% | 下落（-7.7%、-0.9%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | -5.2% | -7.2% | -8.6% | 4位 | 0% | 下落（-13.2%、-1.7%） |
| AIプラットフォーム・クラウド | 11 | -0.8% | -8.3% | -2.7% | 2位 | 27% | 下落（-9.8%、-1.0%） |
| AIソフト・セキュリティ・ITサービス | 14 | -5.5% | -10.3% | -1.7% | 1位 | 36% | 横ばい（-0.7%、+3.0%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **下落**
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 705.29、100日線 755.24、20日前の線 758.95。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ）: あり**（SOX -30.6%）
- **特殊な下げ（記録だけ）: あり**（SOX 直近60取引日の最高値から -30.6%）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -8.4%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 20%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | +10.3% | +8.2% | +26.5% | -3.3% | -29.2% |
| 2 | Lodging | -0.7% | -1.5% | +20.3% | +5.9% | +35.2% |
| 3 | REIT - Hotel & Motel | -1.9% | -0.7% | +15.4% | +10.7% | +49.9% |
| 4 | Discount Stores | -3.1% | -0.9% | +14.4% | +6.3% | +15.8% |
| 5 | Consulting Services | +1.4% | +3.4% | +14.3% | +19.6% | -2.4% |
| 6 | Medical Distribution | -0.1% | -0.6% | +14.1% | +28.5% | +23.6% |
| 7 | Furnishings, Fixtures & Appliances | -5.7% | +0.9% | +14.0% | +23.1% | +14.8% |
| 8 | Beverages - Wineries & Distilleries | -3.9% | -0.4% | +13.2% | +2.6% | -5.6% |
| 9 | Household & Personal Products | -2.2% | +0.9% | +13.0% | +13.5% | +16.4% |
| 10 | Home Improvement Retail | -3.4% | -1.5% | +12.2% | +4.7% | -3.3% |
| 11 | Security & Protection Services | -1.4% | +0.8% | +11.7% | +23.5% | +19.6% |
| 12 | Leisure | -1.5% | -5.1% | +11.1% | +1.0% | -2.8% |
| 13 | Mortgage Finance | +1.7% | +5.9% | +10.6% | +7.5% | -27.8% |
| 14 | Apparel Manufacturing | -4.4% | -5.1% | +10.3% | -8.3% | +0.9% |
| 15 | Drug Manufacturers - General | -3.0% | -3.4% | +9.5% | +14.9% | +25.8% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 137位、Semiconductor Equipment & Materials 132位、Computer Hardware 142位、Communication Equipment 83位、Electronic Components 121位、Software - Infrastructure 103位、Software - Application 94位、Internet Content & Information 118位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| SHOP | AIソフト・セキュリティ・ITサービス | +10.3% | 10.6倍 | 161.28 | 上 | 89 | 上げ |
| DELL | AIサーバー・ストレージ・メモリ・端末 | -8.8% | 1.8倍 | 300.80 | 下 | 86 | 下げ |
| AVGO | 半導体 | +8.7% | 2.2倍 | 350.80 | 上 | 38 | レンジ |
| CRWV | AIプラットフォーム・クラウド | -7.2% | 0.9倍 | 40.75 | 下 | 0 | 下げ |
| COHR | 光・通信・ネットワーク | +7.0% | 0.9倍 | 255.83 | 上 | 39 | 上げ |
| TER | 半導体製造装置・材料・設計ソフト・計測 | +6.8% | 1.2倍 | 225.77 | 下 | 6 | 下落相場 |
| MU | 半導体 | +6.6% | 1.3倍 | 756.75 | 下 | 97 | 下げ |
| NBIS | AIプラットフォーム・クラウド | -6.6% | 0.9倍 | 84.29 | 下 | 1 | 下落相場 |
| FLEX | データセンターの電力・冷却・部品・受託製造・建設 | +6.4% | 1.1倍 | 70.91 | 下 | 8 | 下げ |
| META | AIプラットフォーム・クラウド | +5.9% | 1.2倍 | 687.34 | 上 | 65 | 上げ |
| MPWR | 半導体 | +5.6% | 0.8倍 | 1361.21 | 上 | 83 | 上げ |
| NOW | AIソフト・セキュリティ・ITサービス | -5.5% | 2.3倍 | 75.55 | 下 | 1 | 下げ |
| ASML | 半導体製造装置・材料・設計ソフト・計測 | +5.3% | 1.0倍 | 1313.11 | 下 | 22 | 下落相場 |
| DDOG | AIソフト・セキュリティ・ITサービス | -5.2% | 4.3倍 | 165.35 | 下 | 24 | 下げ |
| CIEN | 光・通信・ネットワーク | +4.0% | 3.1倍 | 243.01 | 下 | 7 | 下落相場 |
| CARR | データセンターの電力・冷却・部品・受託製造・建設 | -2.0% | 3.2倍 | 50.17 | 下 | 17 | 下げ |
| ADBE | AIソフト・セキュリティ・ITサービス | +1.9% | 2.0倍 | 207.89 | 下 | 9 | 下げ |
| NXPI | 半導体 | +0.3% | 2.6倍 | 252.00 | 上 | 69 | 上げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

該当なし

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 85.59 | -50.1% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 420.28 | -23.6% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 533.94（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-10の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

パターン: A＝最新の足で採用ルールの条件が成立（押し目・ミネルヴィニ・新高値V2は翌日の寄り付きで成行、急落の底は合図の日の終値の2%下に指値で3取引日待つ。2026-11-03 ユーザー採用）。条件の成立が目前の銘柄（B）は、予約の注文をやめたので節6-3に参考として出す（2026-10-25 ユーザー決定）。

| 銘柄 | グループ | パターン | 種類 | ルールの過去の成績 | 終値 | 前日比 | RS | 50日線の傾き | 局面 | 当てはまった条件 | 次回決算予定日 | 注文の目安 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DELL | AIサーバー・ストレージ・メモリ・端末 | A | 逆張り: 急落の底（担当: コナーズ） | 2位（勝率65%・1回平均+2.1%） | 300.80 | -8.8% | 86 | -17.5% | 下げ | 直前5日の最高値（終値）から-15.3%下落（−15%以上）、RSI(2)=9.4（≦10）、急落の前は50日線＞200日線。市場全体の局面: S&P500 横ばい／NASDAQ100 下落 | 2027-02-25（76日後） | 指値買い 294.78（合図の日 2026-12-11 の終値 300.80 の2%下。今日から3取引日。届かなければ見送り、途中で終値が5日線を上回ったら取り消す）。損切り: 約定した値段の15%下。手じまい: 終値が5日線（今日 332.19）を上回った翌日の寄り付き（コナーズ）。**元の株で買う**（2倍ETF DLLL のある銘柄だが、S&P500が20週線で「下落」の局面のため。案1）。**株数の目安: 8株**（2,384ドル÷294.78。注文の価格）、購入金額 約2,358ドル |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

- 2倍ETF: 2倍ETFがある銘柄（ユーザーがムームー証券で買えることを確認した38銘柄のうち、目減りが年15%未満のもの）は、株の代わりに2倍ETFを買う（2026-10-04 ユーザー決定。`バックテスト結果/2倍ETFを使う決まり.md`。年率 約27%→約33%、確定した損益だけの最大下落率 約30%→約31%、含み損込みは約33%→約45%）。買う金額は株と同じ（資金の25%）。合図・損切り（元の株の買値の15%下＝ETFでは約30%下）・手じまいはすべて元の株の値段で判定する。指値・逆指値はETFの値段に直して置く。どのETFかは `新分析ツール/2倍ETFの対応表.json`（売買代金が1日500万ドル以上で、直近1年の目減りが一番小さいもの）。**2倍ETFで買うのは、S&P500が20週線（100日線）で「上昇」の局面のときだけ。横ばい・下落の局面では元の株で買う**（案1、2026-10-13 ユーザー採用。買う日に決め、買った後は局面が変わってもそのまま持つ。`バックテスト結果/流れ（市場の局面）を使う形.md`）。

- ルールの過去の成績: 今の売りのルールで、後知恵なしの監視銘柄・2015年〜の全部の合図の1回ごとの成績（2026-10-02計算、`新分析ツール/バックテスト結果/ルールごとの成績.md`）。順位は1回平均（1回の売買で平均いくら増えるか）の順。表はパターン（A→B）ごとに、この順位の良い順に並べた（表示の順番だけ。買う順番・件数の上限は変えていない。候補の選び方を変えても成績は変わらなかったため。2026-10-02 ユーザーの指示）。著者には渡さない。

- 悪いニュースが続いているグループ（半導体）の候補（記録だけ。売買のルールは変えない。著者には渡さない）: なし

- 候補の数: 空き枠4（同時保有4銘柄まで。保有2、うち今日ルールの売りが成立2）＋予備2件まで表に出した（2026-10-25 ユーザー決定）。省いた候補はない。

- テーマの外の候補（グループが「テーマの外」）: 監視銘柄の候補で枠が埋まらないときに使う（監視銘柄の候補を先に買う）。S&P500の今の構成銘柄のうち監視銘柄でない銘柄から、RS≧90・30週線が上向きで終値がその上・業種の3カ月の強さが上位20%の21銘柄を調べ、空き枠2つ分まで出した。バックテストでは、テーマの外の強い銘柄で空き枠を埋めると、テーマが弱い時期の成績が支えられた（`バックテスト結果/半導体・AIに特化した場合.md`。2026-10-01 ユーザー決定）。

- RS≧80の押し目（ボリンジャーIII）は、バックテストで成績がより安定していた（PF3.27、最大下落20%）。

## 6-2. 参考: ワインスタイン10週の合図（売買には使わない・著者には送らない）

後知恵なしのバックテストで、今の4つのルールに加えると年率が下がった（27.1%→22.9〜26.3%。`バックテスト結果/ワインスタイン10週を加えるか.md`）ため、2026-10-04 から参考の表示だけにした（ユーザー決定）。強い銘柄が10週の高値に近づいている、という事実として見る。

| 参考の銘柄 | グループ | パターン | 種類 | 終値 | 前日比 | RS | 当てはまった条件 |
|---|---|---|---|---|---|---|---|
（Bは監視銘柄を先に、RSの高い順に10件まで。ほかに4件）

| MSI | 光・通信・ネットワーク | B | 予約: ワインスタイン（10週の高値の手前） | 549.02 | +0.8% | 93 | 直前10週の高値574.52まで4.6%、10週線が上向き |
| CSCO | 光・通信・ネットワーク | B | 予約: ワインスタイン（10週の高値の手前） | 117.58 | +1.3% | 89 | 直前10週の高値118.65まで0.9%、10週線が上向き |
| IBM | AIプラットフォーム・クラウド | B | 予約: ワインスタイン（10週の高値の手前） | 275.30 | -1.1% | 56 | 直前10週の高値280.28まで1.8%、10週線が上向き |
| BIIB | テーマの外（Drug Manufacturers - General） | B | 予約: ワインスタイン（10週の高値の手前） | 301.84 | +0.1% | 98 | 直前10週の高値310.84まで3.0%、10週線が上向き |
| PTC | テーマの外（Software - Application） | B | 予約: ワインスタイン（10週の高値の手前） | 196.20 | +0.0% | 97 | 直前10週の高値197.08まで0.4%、10週線が上向き |
| CBOE | テーマの外（Financial Data & Stock Exchanges） | B | 予約: ワインスタイン（10週の高値の手前） | 374.47 | +0.2% | 97 | 直前10週の高値378.83まで1.2%、10週線が上向き |
| LH | テーマの外（Diagnostics & Research） | B | 予約: ワインスタイン（10週の高値の手前） | 377.94 | -0.0% | 96 | 直前10週の高値385.51まで2.0%、10週線が上向き |
| AMGN | テーマの外（Drug Manufacturers - General） | B | 予約: ワインスタイン（10週の高値の手前） | 472.32 | +0.1% | 96 | 直前10週の高値488.53まで3.4%、10週線が上向き |
| ABNB | テーマの外（Travel Services） | B | 予約: ワインスタイン（10週の高値の手前） | 189.61 | +3.0% | 96 | 直前10週の高値197.87まで4.4%、10週線が上向き |
| ADP | テーマの外（Software - Application） | B | 予約: ワインスタイン（10週の高値の手前） | 311.30 | -1.0% | 94 | 直前10週の高値322.51まで3.6%、10週線が上向き |


## 6-3. 参考: 条件の成立が目前の銘柄（予約は注文しない・著者には送らない）

2026-10-25 ユーザー決定: 予約（逆指値・指値）の注文はやめ、参考の表示だけにする。毎朝のツールと同じ条件・値段で予約の約定をバックテストに入れると、どの形も年率が下がった（後知恵なし 35.7%→30.7〜34.2%、87銘柄 45.6%→34.2〜42.6%。`バックテスト結果/点検_2026-10-25/`）。引けで条件がそろえば、翌朝の節6に買いの候補（A）として出る。各ルールでRSの高い順に2件まで。

| 参考の銘柄 | グループ | 種類 | 終値 | 前日比 | RS | 当てはまった条件 | 条件がそろう目安の価格（注文はしない） |
|---|---|---|---|---|---|---|---|
| TSLA | AIプラットフォーム・クラウド | ボリンジャー メソッドIII（%bが0.05未満に近い） | 349.17 | +0.4% | 20 | %b=0.155（0.05まであと少し）、21日II%=+0.080（>0） | 338.53（この値より下で引けると翌朝の買いの候補（A）。目安） |
| NVDA | 半導体 | ボリンジャー メソッドIII（%bが0.05未満に近い） | 127.53 | +1.6% | 3 | %b=0.135（0.05まであと少し）、21日II%=+0.008（>0） | 123.36（この値より下で引けると翌朝の買いの候補（A）。目安） |


# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-11の米国引け時点。調査日 2026-12-13 JST）

調べ方: headlines.md を先に読み、見出しで分からないものだけWebSearchを9回行った（検索の要約のみ。記事本文は直接開いていない）。検索で確認できなかったものは「確認できず」「取得不可」と書く。

## テーマ全体の下げの原因
当たる日（1週−5%以下のグループが3つ、S2あり）。headlines.md の見出しで5観点を確かめた。
- きっかけ（見出し）: Nvidiaが中国へのAIチップの流出を防ぐため販売・供給の方式を変える（Dellなどのサーバー各社の需要に影響する懸念）と、台湾の輸出調査。「Nvidia Makes Changes To Block China's Access To Its AI Chips」（IBD 12/11）、「Super Micro Is Down 22% in a Month as Dell Sinks 8% Today … NVIDIA's Testimony and a Taiwan Export Probe」（24/7 Wall St. 12/11）。12/7にはBernsteinのMicron格下げ（Market Perform、目標$1,300→$760、メモリ価格のピーク）でMU・SNDKが下げた（Motley Fool 12/7、Benzinga 12/7）。
- 信用: 「AI debt binge is starting to rattle credit markets」（Reuters 12/11）、「The debt market is slamming the brakes on the AI trade」（Business Insider 12/11）、「Credit Is Signaling an AI Capex Slowdown」（Apollo 12/11）、「AIの借入ブームは利上げで細っている」（Fortune 12/12）。数値の中身は未確認。
- 金利・経済: 「Wall Street wraps up turbulent week as interest rates and AI nerves roil markets」（CNN 12/11）、「米追加利上げ懸念で売り」（福井新聞 12/11）、「米銀行株が弱気相場入り、AIや利上げ懸念」（Bloomberg 12/12）。
- 大手の決算: Broadcom（12/9発表）はEPS $3.91（予想$3.81）、売上約$35.4B、AI半導体売上 前年比+245%（SiliconANGLE 12/9ほか）。Adobe（12/9発表）はQ4は予想超えだが、FY2027売上見通し$27.9〜28.1Bが予想を下回り、ARR成長も目標未達で時間外−8%前後（stockanalysis、Stocktwits 12/9〜10）。ServiceNowが52週安値を更新（TIKR 12/12「Adobeの見通しの後」）。Oracle・Micronの決算が次の注目点（TradingView 12/12。Micronは12/17引け後との報道、Motley Fool系の検索要約）。
- 呼び名: 「Xマス・ショック」再来を警戒（日本経済新聞 12/11、日経平均2000円安への言及）、「2018年型株安」（日本経済新聞 12/12）。AI関連専用の「〇〇ショック」の呼び名は見つからなかった。
- 市場全体: 12/11はNasdaq +1.1%反発、S&P500も上昇、ハイテク売り一服・原油安（Reuters 12/11、Eurasia Business News 12/12）。ただし週間では「年内で最も広い売り」の週（Eurasia 12/11）。VIX・ハイイールド債の数値は取得不可。

## 引け後・時間外の材料
- SNDK: 時間外 +0.8%。原因の見出しは見つからなかった。
- DELL: 時間外 +0.7%。原因の見出しは見つからなかった。
- AMD: 時間外 +0.4%。原因の見出しは見つからなかった。
- ±5%以上の時間外の監視銘柄: なし（headlines.md 0節）。テーマ外の時間外: GameStop −13〜14%（自社株600M株の売り出し計画）、RH −12%（損失・見通し引き下げ）、Optimum Communications −25%（破産申請報道）（Yahoo Finance/Kalkine 12/11）。

## テーマ全体が上げた銘柄（12/11）
- 4節で+5%以上は10銘柄（SHOP・AVGO・COHR・TER・MU・FLEX・META・MPWR・ASML ほか）。Reuters「ハイテク売り一服」（12/11）、Bloomberg「Tech Rout Calms as Nvidia Lifts Chip Stocks」（12/11）。TIKRに「Meta Soars 6% … AI Stocks Rebound With Jensen Huang Back at Nvidia」という見出しがある（検索結果で日付は確認できず）。

## AMD（保有）
- 12/11: AMDが$8.2BのAI案件（Fei-Fei Li氏のスタートアップ）を獲得という見出し（Yahoo Finance 12/11）。ただし検索では、World Labs買収（全株式、$8.2B）の発表は2026-09-28で、年内の完了予定（TechCrunch、Fortune 9/28）。12/11の見出しの新しい内容は確認できず。
- 「1カ月で−19%」（24/7 Wall St. 12/11）。12/7に下げた（Nasdaq 12/7）、12/9に反発（Investing.com 12/9）。
- 次回決算: scan.mdでは2027-02-02。公式発表の確認は取得不可。
- 悪材料: 個別の不祥事・下方修正は確認できず（Nvidia関連の業界の下げの影響を受けている）。

## SNDK（保有）
- 12/7: BernsteinのMicron格下げ（メモリ価格のピーク）を受け約−11〜12%、終値$90.83（Benzinga・Crypto Briefing・TradingNews 12/7）。12/8・12/10にも下落の記事（Yahoo Finance 12/8、Motley Fool 12/10）。
- アナリスト: Goldman Sachsが目標を$250→$180（Buy維持、12/3）、Evercoreが$200→$175（Outperform維持、株式分割後 11月）（検索の要約）。
- 決算: 直近の決算の詳細（Beat/Miss）は確認できず。次回は2027-02-10（scan.md）。
- 悪材料: 個別の不祥事は確認できず。メモリ価格のピーク懸念が材料。

## DELL（候補）
- 12/11 前日比 −8.8%: 「Dell Sinks 9% as Nvidia Rents Rather Than Sells AI Systems」（TIKR）、「Dell Stock Falls Nearly 10% Intraday. These Two Threats …」（Moomoo 12/11）、「Why Is Dell Technologies Stock Falling Friday?」（Benzinga 12/11）。内容は、Nvidiaが地域クラウド向けに供給方式を変える計画（チップの所在を追跡する仕組み、大手クラウドは対象外）で、サーバー各社の需要に影響する懸念（Finviz 12/11の要約）。財務への影響は不明と報じられている。
- 決算: 直近の10月期末のAIバックログは過去最高$132.3B（TIKRの要約、日付未確認）。Beat/Missの詳細は確認できず。次回決算 2027-02-25（scan.md）。
- 11/27にもNvidiaのアジア4か国向け出荷停止報道でDell・Super Microが下げた（24/7 Wall St. 11/27）。
- 悪材料: あり（Nvidiaの供給方式の変更、中国向け規制の強化。財務への影響は不明）。

## ADBE
- 12/9 発表のQ4: EPS $6.38（予想$6.33）、売上$6.87B（+11%）。FY2027売上見通しが予想を下回り、ARR成長が目標未達で下落（stockanalysis、StockStory、Stocktwits）。12/10の終値は$204.02（−1.96%）との報道と、12/9に−5.66%との報道があり、数字は媒体で食い違う。
- 12/11は前日比+1.9%。原因の見出しは見つからなかった。CEOはAnil Chakravarthy氏が12/1に就任。

## AMD・DELL・SNDK以外（5節 候補・保有以外は直近1週間の事実のみ）

## AVGO
- 12/11 +8.7%: 「Why Broadcom Stock Is Jumping Again」（Motley Fool 12/11）、「Stock Market Today, Dec. 11: Broadcom Jumps Nearly 9%」（Yahoo Finance 12/11）。12/9発表のQ4はEPS・売上とも予想超え、AI半導体売上+245%（SiliconANGLE 12/9）。
- 12/11: BofAが目標を$425に引き下げ（富途牛牛 12/11）との見出しがあるが、検索の要約では別の目標額（$500）の記事もあり、食い違い。
- 悪材料: 確認できず。

## MU
- 12/11 +6.6%。Nvidia関連の反発の流れ（Bloomberg 12/11）。個別の材料は確認できず。
- 12/7: Bernsteinが格下げ（Market Perform、目標$760、メモリ価格が2028年に下落との見方）、約−7〜10%（TIKR・Motley Fool 12/7）。12/3にGoldmanが格上げ（Buy、目標$1,100）。12/11: Deutsche Bankが目標を$1,550→$1,000（Buy維持、AI投資の不確実性）（investinglive、富途牛牛 12/11）。
- 次回決算: 2026-12-17引け後との報道（検索要約。公式は未確認）。

## MPWR
- 12/11 +5.6%。個別の材料は見つからなかった（半導体の反発に連れた動きとみられるが、見出しでは確認できず）。

## NXPI
- 12/11 +0.3%（出来高2.6倍）。原因となるニュースは見つからなかった。

## ASML
- 12/11 +5.3%。個別の材料は見つからなかった。

## TER
- 12/11 +6.8%。個別の材料は見つからなかった（半導体の反発）。

## COHR
- 12/11 +7.0%。個別の材料は見つからなかった。

## CIEN
- 12/11 +4.0%（出来高3.1倍）。原因となるニュースは見つからなかった。

## FLEX
- 12/11 +6.4%。個別の材料は見つからなかった。

## CARR
- 12/11 −2.0%（出来高3.2倍）。直近の見出し: Frost & Sullivanのアジア太平洋データセンター冷却企業賞（PR Newswire 12/9）、液冷の機会に関するSeeking Alpha（12/10）。下げの原因は見つからなかった。グループ全体は1週−5.2%（VRT・GEVも1週−10〜13%、AI電力の見通し引き下げ報道: TIKR 12/11「SemiAnalysisが2028年のAI電力予測を38GWへ下方修正と報道」）。

## CRWV
- 12/11 −7.2%。個別の見出しは見つからなかった（12/11の検索では別の日付の記事のみ）。信用関連の一般記事は上記のとおり。

## NBIS
- 12/11 −6.6%。個別の見出しは見つからなかった（12/11の検索では別の日付の記事のみ）。

## DDOG
- 12/11 −5.2%（出来高4.3倍）。12/8に反発（Benzinga 12/8）。12/11の原因の見出しは見つからなかった。ソフト全体の下げ（NOWが52週安値、Benzinga 12/11「Software Sell-Off Deepens」）と同じ流れ。

## NOW
- 12/11 −5.5%（出来高2.3倍）、新安値（Benzinga 12/11「Hits New Low as Software Sell-Off Deepens」）。TIKR 12/12はAdobeの見通し後の売りと説明。3カ月で約−40%（24/7 Wall St. 12/11）。AI利用13倍増・売上$30B目標（MarketBeat 12/11）。

## META
- 12/11 +5.9%。Shopifyと組んだAI買い物エージェントの欧州拡大の報道は12/7（Benzinga・StreetInsider 12/7）。12/11当日の原因は確認できず（TIKRの「Meta Soars 6% …」は日付未確認）。

## SHOP
- 12/11 +10.3%（出来高10.6倍）: 「Shopify Jumps on Strong Holiday Sales Momentum and Broadening Growth」（Motley Fool 12/11）。12/7にMetaの欧州展開と目標引き上げ（StreetInsider 12/7）。

## テーマ全体のニュース（直近1週間）
- Nvidiaの中国向け規制・供給方式の変更、台湾の輸出調査（上記）。
- 信用: AI向け借入が信用市場を揺らしている（Reuters 12/11 ほか）。
- 利上げ懸念: 米銀行株が弱気相場入り（Bloomberg 12/12）。
- ソフトウェア: Adobeの見通し後の売り（NOWが新安値）。
- 次の注目: Oracle・Micronの決算（TradingView 12/12）。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: AIサーバー・ストレージ・メモリ・端末（-8.5%）、AIソフト・セキュリティ・ITサービス（-5.5%）、データセンターの電力・冷却・部品・受託製造・建設（-5.2%）
- 1週で+5%以上のグループ: なし

## 0. 時間外（引け後）の値動き（2026-12-11 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| SNDK | 保有 | 85.56 | 86.25（19:59 ET） | +0.8% |
| DELL | 候補 | 300.37 | 302.46（19:59 ET） | +0.7% |
| AMD | 保有 | 419.90 | 421.70（19:59 ET） | +0.4% |

## 1. 市場全体（2026-12-11）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/11 Nasdaq | Stock Market News for Dec 11, 2026
- 12/11 Reuters | Nasdaq, S&P 500 end higher with pause in tech selling, decline in oil
- 12/11 CNN | Wall Street wraps up turbulent week as interest rates and AI nerves roil markets
- 12/12 Eurasia Business News | Stock Market at Close, December 11, 2026: Nasdaq Rebounds 1.1% but Wall Street Ends a Rough Week
- 12/12 ABC News - Breaking News, Latest News and Videos | How will the stock market end 2026? Analysts weigh in

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/11 Investor's Business Daily | Stock Market Today: Stock Market News And Analysis
- 12/11 Eurasia Business News | Stock Market Today, December 11 : Wall Street Rebounds After the Year’s Broadest Selloff, Gold at $ 3,726
- 12/11 Yahoo Finance | Stock Market Today, Dec. 11: Broadcom Jumps Nearly 9% as Nasdaq Bounces, but Dow Slips
- 12/11 Benzinga | Stock Market Today: Dow, S&P 500, Nasdaq 100 Futures Trade Mixed as Trump’s Council Hails ‘Fantastic’ Nov
- 12/11 Yahoo Finance | Why Trane Technologies (TT) Outpaced the Stock Market Today

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/11 Reuters | 米国株式市場＝ナスダック・Ｓ＆Ｐ反発、ハイテク売り一服 原油安も支援 | ロイター
- 12/11 47NEWS | 【速報】NY株3日続落、154ドル安
- 12/11 福井新聞社 | ＮＹ株続落、１５４ドル安 米追加利上げ懸念で売り | 全国のニュース
- 12/11 BigGo ファイナンス | 米国株式市場の夜間取引、初週に6.5兆円が殺到…半導体3倍ETFとNvidiaに集中
- 12/12 TradingView | 米国株式市場見通し：AI関連の不透明感続く中、オラクルやマイクロンの決算に注目

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/11 Bloomberg | Tech Rout Calms as Nvidia Lifts Chip Stocks
- 12/11 Seeking Alpha | Chip Stocks Bounce But Week’s Damage Is Done
- 12/11 24/7 Wall St. | AMD Is Down 19% in a Month as NVIDIA's Turmoil Hits AI Chip Stocks. What Will It Take to Get AMD Stock Back to $500?
- 12/12 Yahoo Finance | 3 AI Chip Stocks Retail Investors May Watch as Funding Risks Hit Infrastructure
- 12/12 Nasdaq | Not Nvidia. Not Micron. The AI Chip Stock I'm Buying on the Dip Heading Into 2027.

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/11 Reuters | AI debt binge is starting to rattle credit markets
- 12/11 Apollo Global Management | Credit Is Signaling an AI Capex Slowdown | The Daily Spark
- 12/11 Business Insider | The debt market is slamming the brakes on the AI trade
- 12/12 AdvisorHub | Janus Henderson’s John Lloyd Sees Bargains in AI Debt
- 12/12 Fortune | The AI boom's debt bonanza is drying up amid Fed rate hikes, raising fears of a credit bust and contagion

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/11 野村證券 | 原油高が続く局面で、相場連動性の低い銘柄に偏重すべきでない理由 野村證券ストラテジストが解説
- 12/11 日本経済新聞 | 日経平均2000円安「Xマス・ショック」再来を警戒 景気減速に懸念
- 12/11 株探 | ＜マ－ケット日報＞ 2026年12月11日
- 12/12 Bloomberg.com | 米銀行株が弱気相場入り、株式と景気に危険信号－AIや利上げ懸念
- 12/12 日本経済新聞 | 軟調の米国株、景気減速シナリオ意識 「2018年型株安」市場身構え

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/11 AskTraders.com | GameStop Shares Drop 14% After Hours on 600m-Share Sale Plan
- 12/11 Kalkine | Why Have RH (NYSE:RH) Shares Tumbled 12% in After-Hours Trading Following a Loss and Lower Outlook?
- 12/11 Yahoo Finance | Optimum Communications Stock Plunges as Much as 25% After Hours on a Chapter 11 Report
- 12/11 kalkine.com | Why Did GameStop Slide 13% After Hours on a 600 Million Share Offering Tied to Its eBay Bid, and What Does It Mean for GameStop (NYSE:GME)?
- 12/11 Kalkine | Why Are Stitch Fix (NASDAQ:SFIX) Shares Rising 15% After Hours on Quarterly Revenue and a Brighter Second Quarter Guide?
- 12/11 Kalkine | What Lifted Timken (NYSE:TKR) About 4.9% in Extended Trading After Its 2027 Outlook and Buyback?
- 12/11 24/7 Wall St. | GameStop Wants to Sell More Shares Than It Has Right Now

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/11 野村證券 | AI規制が注目される中でのエヌビディア決算 マーケットへの影響と今後の注目点を解説 野村證券・村山誠
- 12/11 野村證券 | エヌビディア・セールスフォース決算通過 AI半導体市場へのインプリケーション 野村證券・村山誠
- 12/11 野村證券 | GAFAM決算解説 ハイパースケーラーのフリーキャッシュフローの動向が焦点に 野村證券・村山誠
- 12/12 TradingKey | エヌビディア、決算を控えさらに1％下落 ジェンスン・ファン氏退任後初の決算説明会は中国のコンピューティング規制の試練に直面

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/11 Modern Healthcare | Oura completes $625M acquisition of AI-enabled virtual care company
- 12/11 Yahoo Finance | Advanced Micro Devices (AMD) Lands $8.2 Billion AI Deal With Fei Fei Li Startup
- 12/11 citybiz | Oura Completes Counsel Health Acquisition to Expand AI-Enabled Primary Care
- 12/11 Fierce Healthcare | Fabric notches 6th acquisition, acquires virtual primary care provider PlushCare
- 12/11 CRN | Cisco Quietly Acquires AI Security Startup Crimson Ray in Fourth Deal Of 2026
- 12/11 MarkHub24 | HubSpot to Acquire AI Marketing Company Tofu: What We Know
- 12/12 AI Weekly | Oura Closes $625M Cash Acquisition of AI Primary Care Startup Counsel Health
- 12/12 The Verge | Why the SpaceX-Tesla merger fell apart

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-12-05〜2026-12-11 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 +0.2%、1週 -16.5%、時間外 +0.8%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/7 Benzinga | SanDisk Stock Drops 12% Today — And Why Some Strategists See 25% Rebound
- 12/7 Crypto Briefing | Sandisk stock drops 12% after Bernstein’s bearish call on memory sector
- 12/8 Yahoo Finance | Why Did Sandisk Stock Drop Today?
- 12/10 The Motley Fool | Why Sandisk Stock Just Dropped

#### Yahooファイナンス
検索語: `SNDK`
- （新しい見出しなし）

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 +3.1%、1週 -6.8%、時間外 +0.4%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/7 Nasdaq | Why Advanced Micro Devices Stock Was Falling Today
- 12/9 Investing.com | Why is Advanced Micro Devices stock rallying today?
- 12/10 Yahoo Finance | Advanced Micro Devices (AMD) Suffers a Larger Drop Than the General Market: Key Insights

#### Yahooファイナンス
検索語: `AMD`
- 12/12 Motley Fool | Jensen Huang Says Nvidia's Vera Rubin Platform Will Generate $40 Billion in Revenue Per Gigawatt, Up From $25 Billion for Grace Blackwell. What That Means for Nvidia's Growth Runway.
- 12/12 Motley Fool | Prediction: This Artificial Intelligence (AI) Stock Will Beat Nvidia and AMD in 2027
- 12/12 Motley Fool | Why AMD Could Be a Top AI Stock for 2027

### DELL（Dell Technologies Inc.、候補、AIサーバー・ストレージ・メモリ・端末、前日比 -8.8%、1週 -15.3%、時間外 +0.7%）

#### Googleニュース
検索語: `Dell stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/6 Yahoo Finance | Dell Technologies (DELL) Stock Fair Value Falls As Analysts Turn More Cautious On AI Valuation
- 12/11 Benzinga | Why Is Dell Technologies Stock Falling Friday?
- 12/11 Investing.com | Why is Dell Technologies stock sliding today?
- 12/11 Moomoo | Dell Stock Falls Nearly 10% Intraday. These Two Threats Are Dragging It Down

#### Yahooファイナンス
検索語: `DELL`
- 12/11 Barrons.com | Dell, Nvidia, Chevron, United, GameStop, and More Stocks That Explain Today’s Market
- 12/11 Investor's Business Daily | Nvidia Makes Changes To Block China's Access To Its AI Chips
- 12/11 MT Newswires | Sector Update: Tech Stocks Gain Late Afternoon

## 3. 引けまでに大きく下げた銘柄（2026-12-05〜2026-12-11 の見出し）

### SMCI（Super Micro Computer, Inc.、AIサーバー・ストレージ・メモリ・端末、前日比 -3.5%、1週 -12.0%、時間外 +0.6%）

#### Googleニュース
検索語: `Super Micro Computer stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/7 Benzinga | Why Did Super Micro Computer Stock Fall on Monday?
- 12/8 Yahoo Finance | Why Super Micro Computer Stock Slumped Today
- 12/8 24/7 Wall St. | Super Micro Stock Slides After Nvidia Reveals It Blocked Deals
- 12/10 Yahoo Finance | Super Micro Computer (SMCI) Falls More Steeply Than Broader Market: What Investors Need to Know

#### Yahooファイナンス
検索語: `SMCI`
- 12/11 24/7 Wall St. | Super Micro Is Down 22% in a Month as Dell Sinks 8% Today and AI Server Stocks Reel From NVIDIA’s Testimony and a Taiwan Export Probe
- 12/11 24/7 Wall St. | The Average Social Security Check Will Be $2,170 a Month in 2027. Here’s How Much It Takes in PFFD’s Preferred Stocks to Match It
- 12/11 Simply Wall St. | Can Super Micro Computer (SMCI) Turn 99.9% Uptime Into An AI Services Edge?

### CRWD（CrowdStrike Holdings, Inc.、AIソフト・セキュリティ・ITサービス、前日比 -1.4%、1週 -13.4%、時間外 +0.1%）

#### Googleニュース
検索語: `CrowdStrike stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/7 Benzinga | Why Is CrowdStrike Stock Falling on Monday?
- 12/8 Nasdaq | Why CrowdStrike Stock Rallied on Tuesday
- 12/10 Yahoo Finance | Why Is Everyone Talking About CrowdStrike Stock Right Now?
- 12/10 MarketWatch | CrowdStrike Holdings Inc. Cl A stock falls Thursday, underperforms market

#### Yahooファイナンス
検索語: `CRWD`
- 12/11 Barchart | Up 100% YTD: The CrowdStrike Stock Rally Continues as Billionaire Bill Gates Warnings of Cyberattacks ‘Every Week’ by 2027
- 12/11 Barrons.com | Cloudflare’s Upgrade Signals More Room to Run for Cybersecurity Stocks
- 12/11 Financial Times | Cyber security stocks soar as AI fears mount

### DDOG（Datadog, Inc.、AIソフト・セキュリティ・ITサービス、前日比 -5.2%、1週 -11.4%、時間外 +0.5%）

#### Googleニュース
検索語: `Datadog stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/8 Yahoo Finance | Why Datadog Stock Rallied on Tuesday
- 12/8 Benzinga | Datadog Stock Soars as Industry Recovers from Monday's Sell-Off
- 12/9 Trefis | Why Did Datadog Stock Jump?

#### Yahooファイナンス
検索語: `DDOG`
- 12/9 Business Wire | LatentWorlds Raises $31M Seed to Build the Modern Data Infrastructure Stack for Physical AI
- 12/9 Trefis | Two Reasons To Stay Away From Datadog Stock Now

### NOW（ServiceNow, Inc.、AIソフト・セキュリティ・ITサービス、前日比 -5.5%、1週 -10.5%、時間外 +0.4%）

#### Googleニュース
検索語: `ServiceNow stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/8 Trefis | 6 Red Days In A Row: ServiceNow Stock Is Down 10%
- 12/9 Benzinga | ServiceNow Stock Slides Into Oversold Territory: What's Going On?
- 12/11 Benzinga | ServiceNow Stock Hits New Low as Software Sell-Off Deepens: What's Going On?
- 12/12 TIKR.com | ServiceNow Sinks 11% in a Week to a New 52-Week Low After Adobe’s Guide. Is the Selling Overdone?

#### Yahooファイナンス
検索語: `NOW`
- 12/11 24/7 Wall St. | ServiceNow Dropped Nearly 40% Over 3 Months: This Analyst Predicts 130% Gains Following Post-Earnings Adjustments
- 12/11 MarketBeat | ServiceNow AI Use Surges 13-Fold as CFO Backs $30 Billion Revenue Goal

### GEV（GE Vernova Inc.、データセンターの電力・冷却・部品・受託製造・建設、前日比 -1.0%、1週 -12.8%、時間外 +0.6%）

#### Googleニュース
検索語: `GE Vernova stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/7 Yahoo Finance | Why GE Vernova Stock Got Mashed on Monday
- 12/7 Investing.com | Why is GE Vernova stock sliding today?
- 12/11 Trefis | Does GE Vernova Stock Have A Future?

#### Yahooファイナンス
検索語: `GEV`
- 12/11 24/7 Wall St. | Bloom Energy Stock Is Up Over 83%. Here’s the Next Price Target
- 12/11 24/7 Wall St. | Jim Cramer Buys GE Vernova Stock Below $700, 42% Off Its High
- 12/11 Motley Fool | If GE Vernova Hits Its $250 Billion Backlog Target, Here's What a $10,000 Investment Could Be Worth by 2030.

### CARR（Carrier Global Corporation、データセンターの電力・冷却・部品・受託製造・建設、前日比 -2.0%、1週 -10.5%、時間外 +0.0%）

#### Googleニュース
検索語: `Carrier Global stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/8 Deloitte | What’s happening this week in economics?
- 12/10 StockInvest.us | Carrier Global Stock Price Forecast. Should You Buy CARR?
- 12/10 Seeking Alpha | Carrier: Improving Growth Visibility, Liquid Cooling Opportunity, And Attractive Valuation
- 12/12 Yahoo Finance | Did WeatherMaker Launch Just Shift Carrier's (CARR) Investment Narrative?

#### Yahooファイナンス
検索語: `CARR`
- 12/8 Zacks | 3 Data Center Cooling Stocks to Watch as AI Power Needs Grow in 2027
- 12/9 PR Newswire | Carrier Named 2026 Asia Pacific Data Centre Cooling Company of the Year by Frost & Sullivan
- 12/9 Zacks | AAON Stock Surges 15% in a Month: Right Time to Buy or Wait?

### VRT（Vertiv Holdings Co、データセンターの電力・冷却・部品・受託製造・建設、前日比 +1.1%、1週 -10.1%、時間外 +0.7%）

#### Googleニュース
検索語: `Vertiv stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/7 Investing.com | Why is Vertiv stock sliding today?
- 12/8 Trefis | Can Vertiv Stock Double From Here?
- 12/9 Yahoo Finance | Is Vertiv Holdings Stock Underperforming the Dow?
- 12/9 TIKR.com | Vertiv Sinks 12% in a Week on AI Spending Fears. Is a Capex “Plateau” Already in the Price?

#### Yahooファイナンス
検索語: `VRT`
- 12/11 GlobeNewswire | Power Distribution Unit Market Forecast to Grow from $4.69 Billion (2026) to $6.65 Billion by 2032, Profiling Vertiv, Schneider Electric, Eaton, Legrand, nVent & 25 Other Key Players
- 12/11 MT Newswires | Karman Industries Raises $320 Million in Series B Funding Round
- 12/11 TIKR | Dylan Patel’s SemiAnalysis Reportedly Cut Its 2028 AI Power Forecast to “38 Gigawatts.” So Where Does That Leave Nvidia?

## 4. 引けまでに大きく上げた銘柄（2026-12-05〜2026-12-11 の見出し）

### SHOP（Shopify Inc.、AIソフト・セキュリティ・ITサービス、前日比 +10.3%、1週 +13.8%、時間外 +0.4%）

#### Googleニュース
検索語: `Shopify stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/7 StreetInsider | Shopify stock jumps on Meta EU expansion and target hike
- 12/7 Benzinga | Shopify Stock Rises as Meta Expands AI Shopping Agent in Europe
- 12/10 MarketWatch | Shopify Inc. Cl A stock falls Thursday, underperforms market
- 12/11 The Motley Fool | Stock Market Today, Dec. 11: Shopify Jumps on Strong Holiday Sales Momentum and Broadening Growth

#### Yahooファイナンス
検索語: `SHOP`
- 12/11 Insider Monkey | Shopify (SHOP) Just Scored a Major Win From These Twin Catalysts
- 12/11 Stocktwits | HIMS Stock Drops 13% This Week On Price Target Cuts: JPMorgan Says It Favors Internet Companies With ‘Strong Fundamental Execution’

### AVGO（Broadcom Inc.、半導体、前日比 +8.7%、1週 +10.6%、時間外 +0.3%）

#### Googleニュース
検索語: `Broadcom stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/6 Yahoo Finance | Why Are Broadcom (AVGO) Shares Falling On AI Demand And Regulatory Worries?
- 12/9 Investor's Business Daily | Broadcom Tops Q4 Targets, Continues Quickening Growth Streak
- 12/9 Benzinga | Broadcom Stock Drops Premarket Ahead of Q4 Report - Broadcom (NASDAQ:AVGO)
- 12/11 The Motley Fool | Why Broadcom Stock Is Jumping Again

#### Yahooファイナンス
検索語: `AVGO`
- （新しい見出しなし）
