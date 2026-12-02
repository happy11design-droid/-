# テーマ監視 2026-12-02

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -27.2%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -27.2%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 2つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -47.5% | -1.4% | **売り** | 終値 90.07 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -16.8% | -0.1% | **売り** | 終値 457.75 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

- 並びは上の「買う順番」の表と同じ（RSの高い順。勝率の高い順ではない）。注文の値段・株数・逆指値は上の表を見る。勝率・1回平均は、そのルールの過去の成績（後知恵なしの監視銘柄・2015年〜の全部の合図）。
- 空き枠: 4（同時保有4銘柄まで。保有2、うちルールの売り2）。著者が【様子見】の候補を見送るかはユーザーが決める。

| 順 | 銘柄 | ルール | 過去の勝率 | 過去の1回平均 | RS | 時間外 | ルールの判定 | 著者の判定 |
|---|---|---|---|---|---|---|---|---|
| 1 | LH | 順張り: 新高値（V2、担当: ミネルヴィニ） | 45% | +2.1% | 95 | -0.0% | 買い（翌日の寄り付き）（S2なら見送る形・記録だけ） | 【買い】（ミネルヴィニ） |
| 2 | MSI（モトローラ・ソリューションズ） | 順張り: 新高値（V2、担当: ミネルヴィニ） | 45% | +2.1% | 93 | +0.0% | 買い（翌日の寄り付き）（S2なら見送る形・記録だけ） | 【様子見】（ミネルヴィニ） |

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 【ステージ3】（大上昇を経て30週線が横ばい化し天井圏形成。第2章 [1]、第8章 [2]）
2. **グループごとの局面**:
- 半導体｜ステージ3｜30週線横ばい [1]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜30週線下落 [3]
- AIサーバー・ストレージ・メモリ・端末｜ステージ3｜30週線横ばい [1]
- 光・通信・ネットワーク｜ステージ4｜30週線下落 [3]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜30週線下落 [3]
- AIプラットフォーム・クラウド｜ステージ4｜30週線下落 [3]
- AIソフト・セキュリティ・ITサービス｜ステージ2｜30週線上昇 [4]
3. **転換の兆し**: 出ている。30週線水平化と高値-27.2%急落（第2章 [1]）、RS悪化（第4章 [5]）、4群の第4期転落（第3章 [6]）が該当（50日線・警告・特殊下げ等はマニュアルに規定なし [7]）。
4. **テーマの外**: 判定不能（ヒートマップ省略のため）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_ボリンジャー_prompt_1

## AMD
1. **投資判断**: 【保有継続】（早期手じまい理由なし）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜危険な天井型や未確認タグなし（第13・17章）[1, 2]
- 避けるべき時期（決算など）｜なし｜決算前手じまいに規定なし（第12節）[3]
- 悪材料｜判定不能｜記載なし。悪材料手じまいに規定なし（第12節）[3, 4]
3. **現状パターンと価格**:
- 現状パターン: なし（保有中）
- 売りの予約注文: なし
4. **注意点**: 特になし

## 1_ミネルヴィニ_prompt_1

## MSI
1. **投資判断**: 【様子見】（直近減益）
2. **止める理由の確認**:
- 本が禁じる形・状況｜あり｜直近EPS-8%減益で見送り（第7章p.74）[1]。
- 避けるべき時期（決算など）｜なし｜次回決算69日後（第7章）[2]。
- 悪材料｜判定不能｜詳細省略のため
3. **現状パターンと価格**:
- 現状パターン: A（2年高値抜け）
- 本日の発注: 見送り（寄り成行停止）
4. **注意点**: 損切り15%は最大上限10%（第12章）超過[3]。

## 1_ミネルヴィニ_prompt_2

## LH
1. **投資判断**: 【買い】（条件成立で止める理由なし）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜第5章トレンド適合、第10章新高値ブレイク
- 避けるべき時期（決算など）｜なし｜次回決算まで83日（第7章）
- 悪材料｜なし｜固有の悪材料報道なし（第8章）
3. **現状パターンと価格**:
- 現状パターン: A（2年高値378.88ドル突破で条件成立）
- 本日の発注: 翌日の寄り付きで成行
4. **注意点**: 損切りは本の絶対上限である買値から最大10%以内（第13章）に設定すること。

# スキャン（数値と事実）


- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | +10.4% | -5.7% | -3.6% | 2位 | 19% | 横ばい（-13.8%、+1.8%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | +3.5% | -7.6% | -14.6% | 6位 | 0% | 下落（-18.4%、-1.0%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | +13.7% | -9.1% | -27.3% | 7位 | 22% | 横ばい（-11.4%、+3.3%） |
| 光・通信・ネットワーク | 9 | +13.6% | +2.5% | -9.6% | 5位 | 44% | 下落（-8.8%、-0.8%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | +6.9% | -1.0% | -5.5% | 4位 | 37% | 下落（-6.2%、-1.1%） |
| AIプラットフォーム・クラウド | 11 | +9.6% | +3.9% | +2.9% | 1位 | 45% | 下落（-4.4%、-0.1%） |
| AIソフト・セキュリティ・ITサービス | 14 | +6.0% | -8.7% | -4.3% | 3位 | 29% | 上昇（+2.7%、+3.3%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **横ばい**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 738.86、100日線 757.03、20日前の線 758.32。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 9626.80、直近60取引日の最高値 13217.82 から -27.2%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-11-18〜2026-12-02）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 44件 | 24件 | 4.2 | 26件（1.6） | **悪いニュースが続いている** |
| AIサーバー・ストレージ・メモリ・端末（9） | 22件 | 7件 | 3.2 | 33件（3.7） | **良いニュースが多い** |
| AIプラットフォーム・クラウド（11） | 5件 | 2件 | 0.6 | 6件（0.5） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 1件 | 3件 | 0.4 | 3件（0.3） |  |
| 光・通信・ネットワーク（9） | 2件 | 2件 | 0.4 | 2件（0.2） |  |
| AIソフト・セキュリティ・ITサービス（14） | 2件 | 1件 | 0.2 | 1件（0.1） |  |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 1件 | 3件 | 0.2 | 2件（0.1） |  |

印のグループ（半導体）の最近の見出し: 2026-12-02 No One Cares If Nvidia Gets Downgraded（Yahoo Finance）／2026-12-02 Marvell Technology, Inc. Stock 12‑Month Price Target Cut to $260.43, Implies 69% Upside（TradingView）／2026-12-02 Marvell downgraded to Hold at Summit Insights on cannibalization risk（TipRanks）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-02 Seagate stock: Edgewater Research upgrades rating to Outperform（ad-hoc-news.de）／2026-12-02 Western Digital (WDC) Upgraded to Strong Buy: Here's What You Should Know（Yahoo Finance）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -27.2%（−15%以下が条件）、●A 前の1年の上げ +104.3%（+80%以上）、・B 雇用の伸び 137千人/月（2026-10まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝2つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -5.7%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 29%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | +8.9% | +54.7% | +25.3% | -16.3% | -24.5% |
| 2 | Lodging | +2.5% | +3.5% | +21.6% | +12.8% | +32.9% |
| 3 | Discount Stores | -2.8% | +2.2% | +18.6% | +12.8% | +19.2% |
| 4 | REIT - Hotel & Motel | +2.3% | +1.3% | +15.2% | +18.0% | +52.4% |
| 5 | Furnishings, Fixtures & Appliances | +5.8% | +6.0% | +15.1% | +37.0% | +21.4% |
| 6 | Apparel Manufacturing | +0.8% | +0.8% | +13.6% | +2.6% | +5.5% |
| 7 | Home Improvement Retail | +1.1% | +5.4% | +13.4% | +13.6% | -1.7% |
| 8 | Rental & Leasing Services | +9.0% | -0.3% | +12.8% | +7.2% | +26.2% |
| 9 | Auto Manufacturers | +7.9% | +3.8% | +12.7% | -0.1% | -2.5% |
| 10 | Diagnostics & Research | +2.1% | +1.4% | +12.7% | +39.2% | +18.7% |
| 11 | Textile Manufacturing | +4.4% | -7.3% | +12.6% | +5.0% | +38.2% |
| 12 | Broadcasting | +8.3% | +20.1% | +12.6% | +15.4% | +0.3% |
| 13 | Insurance - Diversified | -0.1% | +2.7% | +12.0% | +19.5% | +13.0% |
| 14 | Household & Personal Products | +1.2% | +4.4% | +11.9% | +23.2% | +14.4% |
| 15 | Beverages - Wineries & Distilleries | +2.3% | +3.8% | +11.6% | +7.9% | -8.6% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 131位、Semiconductor Equipment & Materials 134位、Computer Hardware 135位、Communication Equipment 113位、Electronic Components 110位、Software - Infrastructure 86位、Software - Application 98位、Internet Content & Information 106位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| SWKS | 半導体 | -8.4% | 1.4倍 | 77.30 | 下 | 70 | 下げ |
| ALAB | 半導体 | -8.3% | 2.0倍 | 207.54 | 下 | 44 | 下げ |
| NTAP | AIサーバー・ストレージ・メモリ・端末 | -6.8% | 1.7倍 | 167.55 | 下 | 83 | 下げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

| 銘柄 | 種類 | 前日比 | 出来高（50日平均の倍） | RS | 終値 |
|---|---|---|---|---|---|
| TGT | 1年の高値更新 | +2.9% | 1.4倍 | 98 | 176.26 |
| LH | 1年の高値更新 | +2.5% | 1.2倍 | 95 | 381.01 |
| REGN | 1年の高値更新 | +2.1% | 1.4倍 | 95 | 998.61 |
| A | 1年の高値更新 | +2.3% | 0.7倍 | 95 | 183.92 |
| CPAY | 1年の高値更新 | +3.1% | 1.6倍 | 94 | 462.97 |

- ほかに4銘柄: DGX（1年の高値更新、RS 94）、EXPD（1年の高値更新、RS 93）、AMGN（1年の高値更新、RS 93）、PTC（1年の高値更新、RS 92）

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 90.07 | -47.5% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 457.75 | -16.8% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 578.74（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-01の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

保有中のため候補から外した銘柄（合図は出ている）: SNDK

パターン: A＝最新の足で採用ルールの条件が成立（押し目・ミネルヴィニ・新高値V2は翌日の寄り付きで成行、急落の底は合図の日の終値の2%下に指値で3取引日待つ。2026-11-03 ユーザー採用）。条件の成立が目前の銘柄（B）は、予約の注文をやめたので節6-3に参考として出す（2026-10-25 ユーザー決定）。

| 銘柄 | グループ | パターン | 種類 | ルールの過去の成績 | 終値 | 前日比 | RS | 50日線の傾き | 局面 | 当てはまった条件 | 次回決算予定日 | 注文の目安 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MSI | 光・通信・ネットワーク | A | 順張り: 新高値（V2、担当: ミネルヴィニ） | 1位（勝率45%・1回平均+2.1%） | 560.12 | +2.6% | 93 | +5.1% | 上昇相場 | 監視銘柄のRS上位10以内（8位）、トレンドテンプレート8条件、RS 93（≧90）、終値が直前20日の最高値（終値）546.75を上回る、上げ下げの出来高比（50日）1.61（≧1.3）、終値が直前2年の最高値551.72以上（上値のレジスタンスなし） | 2027-02-09（69日後） | 翌日の寄り付きで買い。損切り: 買値の15%下。手じまい: 引けで50日線を割った翌日の寄り付き。**株数の目安: 4株**（2,384ドル÷560.12。今日の終値。寄り付きの値段で変わる）、購入金額 約2,240ドル |
| LH | テーマの外（Diagnostics & Research） | A | 順張り: 新高値（V2、担当: ミネルヴィニ） | 1位（勝率45%・1回平均+2.1%） | 381.01 | +2.5% | 95 | +5.7% | 上昇相場 | テーマの外の強い銘柄のRS上位10以内（5位）、トレンドテンプレート8条件、RS 95（≧90）、終値が直前20日の最高値（終値）376.11を上回る、上げ下げの出来高比（50日）1.67（≧1.3）、終値が直前2年の最高値378.88以上（上値のレジスタンスなし） | 2027-02-23（83日後） | 翌日の寄り付きで買い。損切り: 買値の15%下。手じまい: 引けで50日線を割った翌日の寄り付き。**株数の目安: 6株**（2,384ドル÷381.01。今日の終値。寄り付きの値段で変わる）、購入金額 約2,286ドル |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

- 2倍ETF: 2倍ETFがある銘柄（ユーザーがムームー証券で買えることを確認した38銘柄のうち、目減りが年15%未満のもの）は、株の代わりに2倍ETFを買う（2026-10-04 ユーザー決定。`バックテスト結果/2倍ETFを使う決まり.md`。年率 約27%→約33%、確定した損益だけの最大下落率 約30%→約31%、含み損込みは約33%→約45%）。買う金額は株と同じ（資金の25%）。合図・損切り（元の株の買値の15%下＝ETFでは約30%下）・手じまいはすべて元の株の値段で判定する。指値・逆指値はETFの値段に直して置く。どのETFかは `新分析ツール/2倍ETFの対応表.json`（売買代金が1日500万ドル以上で、直近1年の目減りが一番小さいもの）。**2倍ETFで買うのは、S&P500が20週線（100日線）で「上昇」の局面のときだけ。横ばい・下落の局面では元の株で買う**（案1、2026-10-13 ユーザー採用。買う日に決め、買った後は局面が変わってもそのまま持つ。`バックテスト結果/流れ（市場の局面）を使う形.md`）。

- ルールの過去の成績: 今の売りのルールで、後知恵なしの監視銘柄・2015年〜の全部の合図の1回ごとの成績（2026-10-02計算、`新分析ツール/バックテスト結果/ルールごとの成績.md`）。順位は1回平均（1回の売買で平均いくら増えるか）の順。表はパターン（A→B）ごとに、この順位の良い順に並べた（表示の順番だけ。買う順番・件数の上限は変えていない。候補の選び方を変えても成績は変わらなかったため。2026-10-02 ユーザーの指示）。著者には渡さない。

- 悪いニュースが続いているグループ（半導体）の候補（記録だけ。売買のルールは変えない。著者には渡さない）: なし

- 候補の数: 空き枠4（同時保有4銘柄まで。保有2、うち今日ルールの売りが成立2）＋予備2件まで表に出した（2026-10-25 ユーザー決定）。省いた候補はない。

- テーマの外の候補（グループが「テーマの外」）: 監視銘柄の候補で枠が埋まらないときに使う（監視銘柄の候補を先に買う）。S&P500の今の構成銘柄のうち監視銘柄でない銘柄から、RS≧90・30週線が上向きで終値がその上・業種の3カ月の強さが上位20%の13銘柄を調べ、空き枠2つ分まで出した。バックテストでは、テーマの外の強い銘柄で空き枠を埋めると、テーマが弱い時期の成績が支えられた（`バックテスト結果/半導体・AIに特化した場合.md`。2026-10-01 ユーザー決定）。

- RS≧80の押し目（ボリンジャーIII）は、バックテストで成績がより安定していた（PF3.27、最大下落20%）。

## 6-3. 参考: 条件の成立が目前の銘柄（予約は注文しない・著者には送らない）

2026-10-25 ユーザー決定: 予約（逆指値・指値）の注文はやめ、参考の表示だけにする。毎朝のツールと同じ条件・値段で予約の約定をバックテストに入れると、どの形も年率が下がった（後知恵なし 35.7%→30.7〜34.2%、87銘柄 45.6%→34.2〜42.6%。`バックテスト結果/点検_2026-10-25/`）。引けで条件がそろえば、翌朝の節6に買いの候補（A）として出る。各ルールでRSの高い順に2件まで。

| 参考の銘柄 | グループ | 種類 | 終値 | 前日比 | RS | 当てはまった条件 | 条件がそろう目安の価格（注文はしない） |
|---|---|---|---|---|---|---|---|
| EMR | データセンターの電力・冷却・部品・受託製造・建設 | ミネルヴィニ（ピボットの手前） | 167.80 | -1.4% | 80 | ピボット（ベースの高値、2026-11-04）171.39まで2.1%、ベース19日・調整幅12% | 171.39（この値を上回って引け、ほかの条件もそろうと翌朝の買いの候補（A）。目安） |


# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-02引け時点）出典は見出し（媒体 日付）
## 引け後・時間外の材料
- CRM: 時間外 -10.4%。売上・利益のガイダンスが予想未達、AIが自社事業を侵食する懸念（CNBC・Yahoo Finance・MarketWatch 12/2）。
- 同じ引け後: Okta -8%（24/7 Wall St. 12/2）、Marvell -5%・Credo -9%（株探 12/2）、GitLab +28%、Netskope +10%。
- WDAY: 時間外 -3.3%。原因の見出しは見つからなかった。保有・候補は±5%未満。

## テーマ全体の下げの原因（監視3銘柄が-5%以下のため）
- きっかけ: Nvidiaが約-3%（Benzinga 12/2）。米議員がNvidia幹部を追及（AFP 12/2）、DOJの中国向け密輸捜査の召喚状でSanDisk -5%・Micron -2%・Seagate -3%（24/7 Wall St. 12/2）。
- 広がった先: Marvell CEOが「UALinkスイッチはもう市場がない」と発言しALAB下落（24/7 Wall St. 12/2）。MarvellはHold格下げ（TipRanks 12/2）。SWKSは半導体の弱さ（Quiver 12/2）。
- 信用: AI債の売りでデータセンター債が最も下落（New Orleans CityBusiness 12/2）、Reuters 12/2。ゴールドマンKaplan氏は「スプレッド拡大は健全」（Bloomberg 12/2）。
- 市場全体: まちまち。ダウ上昇、NASDAQ下落、NY株7日続伸（Reuters・京都新聞 12/2）。半導体は12月の滑り出しが1997年以来の好調（24/7 Wall St. 12/2）。
- 呼び名: 「〇〇ショック」の報道は見つからなかった（検索: ショック 株）。

## SWKS
- -8.4%。半導体の弱さと合併後の慎重論（Quiver 12/2）。悪材料: 確認できず。
## ALAB
- -8.3%。Marvell CEOのUALink発言、イーサネットへの移行（24/7 Wall St.・Stocks Down Under 12/2）。1週は+8.5%（Yahoo Finance 12/2）。悪材料: あり（競合の発言）。
## NTAP
- -6.8%。原因となるニュースは見つからなかった（検索: NetApp NTAP stock falls December 2 2026）。悪材料: 確認できず。
## SNDK（保有）
- -4.6%。DOJのNvidia召喚状でAI関連が下落（24/7 Wall St. 12/2）。11/27は2桁上昇（Benzinga）。悪材料: 確認できず。
## AMD（保有）
- 12/1にWaymoが採用、複数年契約（TradingView 12/1、Just Auto 12/2）。悪材料: 確認できず。
## MSI（候補）
- インサイダー売却 約3,100万ドル超（TradingView 12/2）。IBDの注目リスト入り（11/30）。
- 決算: 取得不可。予想の修正（直近30日）: 確認できず。悪材料: 確認できず（インサイダー売却の報道あり）。
## LH（候補）
- 機関投資家の売買の記事のみ（MarketBeat 11/29）。決算: 取得不可。予想の修正: 確認できず。悪材料: 確認できず。
## 監視外（TGT・LH・REGN・A・CPAY）
- TGT・A・CPAY: 12/2付の原因の見出しは見つからなかった。
- REGN: 10/30に決算が予想超えで+13.3%、52週高値（Benzinga）。次回決算 2027-01-29。
- LH・Aの業種 Diagnostics & Research は3カ月 +12.7%（scan.md）。

# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: なし
- 1週で+5%以上のグループ: AIサーバー・ストレージ・メモリ・端末（+13.7%）、光・通信・ネットワーク（+13.6%）、半導体（+10.4%）、AIプラットフォーム・クラウド（+9.6%）、データセンターの電力・冷却・部品・受託製造・建設（+6.9%）、AIソフト・セキュリティ・ITサービス（+6.0%）

## 0. 時間外（引け後）の値動き（2026-12-02 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| CRM | 監視 | 192.13 | 172.23（17:18 ET） | **-10.4%** |
| WDAY | 監視 | 176.24 | 170.40（16:40 ET） | -3.3% |
| SNDK | 保有 | 90.03 | 88.80（17:18 ET） | -1.4% |
| AMD | 保有 | 457.84 | 457.40（17:18 ET） | -0.1% |
| MSI | 候補 | 560.09 | 560.12（16:00 ET） | +0.0% |
| LH | 候補 | 381.04 | 380.99（16:05 ET） | -0.0% |

## 1. 市場全体（2026-12-02）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/2 Reuters | Wall Street ends mixed; Nvidia weighs on Nasdaq
- 12/2 Investor's Business Daily | Stock Market Today: Stock Market News And Analysis
- 12/2 WPTF | THE CLOSING BELL: Much of Wall Street rises, but Nvidia’s drop keeps the US stock market in check
- 12/2 24/7 Wall St. | Fear Is Draining Out of the Stock Market at a Pace Rarely Seen in 36 Years
- 12/2 Benzinga | Stock Market Today: Dow, S&P 500, Nasdaq Futures Trade Mixed as Trump Hails ‘Most Significant Bipartisan

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/2 Bloomberg.com | US Stocks Mixed as Chipmakers Halt Blistering Run: Markets Wrap
- 12/2 The Motley Fool | Stock Market Today, Dec. 2: Dow Surges While Nasdaq Slides as Investors Flee Tech Stocks
- 12/2 Eurasia Business News | Stock Market Today, December 2, 2026: Stocks Waver as Investors Mourn Buffett and AI Rally Faces Pressure

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/2 Reuters | 米国株式市場＝まちまち、エヌビディア下落がナスダック圧迫
- 12/2 Yahoo!ニュース | 米国株式市場＝まちまち、エヌビディア下落がナスダック圧迫（ロイター）
- 12/2 京都新聞デジタル | ＮＹ株７日続伸、３２１ドル高
- 12/2 47NEWS | NY株、続伸して始まる
- 12/2 沖縄タイムス社 | ＮＹ株、続伸して始まる

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/2 Yahoo Finance | Nvidia leads chip stocks lower after a $2 trillion rebound as Washington scrutiny builds: AlphaCheck
- 12/2 The Motley Fool | Don't Panic Over the AI Sell-Off: 4 Chip Stocks to Buy on the Dip
- 12/2 Nasdaq | Stocks Mixed as Investors Rotate Out of Chipmakers and AI Stocks
- 12/2 24/7 Wall St. | Chip Stocks Just Had Their Best Start to December Since 1997

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/2 Reuters | AI debt selloff exposes growing divide in financing its growth
- 12/2 Seeking Alpha | 2008 DéJà Vu: The Alarming Gap Between AI Credit Ratings And CDS Spreads (SP500)
- 12/2 New Orleans CityBusiness | AI debt selloff hits data center bonds hardest
- 12/2 Bloomberg.com | Goldman’s Kaplan Says Credit Spreads Widening Is Healthy Sign
- 12/2 Funds Europe | BlackRock upgrades US equities as AI opportunity shifts to adoption

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/2 三井住友DSアセットマネジメント | 日本株運用一筋27年～熟練ファンドマネージャーが語る ファンド運用のリアルと企業取材～
- 12/2 日本経済新聞 | 今こそ「投資の神様」 バフェット氏に学ぶ ヴェリタスEYE（12月2日）
- 12/2 BigGo ファイナンス | ゴールドマン・サックス・アセット・マネジメント、現金利回りの高さが2027年のリスク資産のハードルを引き上げると警告
- 12/2 四季報オンライン | 【バフェット氏が死去】億り人5人が胸に刻む｢5つの格言｣
- 12/2 日経ビジネス電子版 | ウォーレン・バフェット氏の名言から振り返る長期投資の神髄

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/2 Seeking Alpha | Stocks to watch on Wednesday after hours: SNOW, CRM, CBIO, FIVE (SNOW:NYSE)
- 12/2 24/7 Wall St. | Okta Stock Beat, Topped $5 Billion in Backlog, and Still Dropped 8% After Hours
- 12/2 AskTraders.com | Salesforce Beats Q3 Estimates but Stock Plunges After Hours
- 12/2 Pluang | Okta shares fell after-hours despite beating es...
- 12/2 24/7 Wall St. | GitLab Stock Soars 28% After Earnings Crush Its Own Guidance
- 12/2 24/7 Wall St. | Marvell Stock Falls Even as Its CEO Sees "Over $22 Billion" in Fiscal 2028 Sales
- 12/2 24/7 Wall St. | Credo Stock Sinks After Earnings: The Margin Guide That Spoiled a Blowout Quarter
- 12/2 24/7 Wall St. | MongoDB Added Its Fewest Atlas Customers in 2 Years, and the Stock Is Falling

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/2 Yahoo!ファイナンス | セールスフォース、決算受け時間外で９％安＝米国株個別(株探ニュース)
- 12/2 株探 | クレド、決算を受け時間外で９％安＝米国株個別
- 12/2 Moomoo | マーベル、好決算も時間外で５％安＝米国株個別
- 12/2 BigGo ファイナンス | 米ファイブ・ビロウ、第3四半期好決算で株価10%上昇 年末商戦見通しを引き上げ
- 12/2 Yahoo!ファイナンス | マーベル、好決算も時間外で５％安＝米国株個別(株探ニュース)
- 12/2 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | Netskopeが決算でアナリスト予想を上回り、株価が時間外取引で10%上昇
- 12/2 Yahoo!ファイナンス | オクタ、決算受け時間外で下落＝米国株個別(株探ニュース)
- 12/2 BigGo ファイナンス | マイクロンが3%下落、エヌビディアへの監視強化で半導体株が動揺 12月17日の決算発表を前に

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/2 Barron's | How Marvell’s Merger Plan Is Rattling AI Chip and Networking Stocks
- 12/2 Seeking Alpha | A Tesla/SpaceX Merger Would Create The Dominant Force In AI Physical Infrastructure (SPCX)
- 12/2 Decode39 | Leonardo expands US defense AI footprint with $450 million Raft acquisition
- 12/2 Yahoo Finance | Glow Holdings Unveils AI-Driven Acquisition Strategy to Accelerate Growth Across the Americas
- 12/2 shattered.io | Kimbal Musk: Few AI Winners, 1 Merger Could Change It
- 12/2 FF News | Vanguard Completes Acquisition of Altruist to Scale AI-Driven Wealth Management
- 12/2 TradingView | Character.ai Says Smirks And Pangs Acquisition Agrees To Acquire Co's Platform, Brand & App
- 12/2 Short Term Rentalz | Hosthub to acquire Primehost and expand AI automation

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-11-26〜2026-12-02 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 -4.6%、1週 -18.6%、時間外 -1.4%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/27 Benzinga | SanDisk Stock Jumps Double Digits as Memory Names Roar Back
- 12/2 Yahoo Finance | Why Sandisk Stock Is Down Today

#### Yahooファイナンス
検索語: `SNDK`
- 12/2 24/7 Wall St. | Micron Just Gained 16% in a Week. Will MU Stock Hit $500 or $1,000 First?
- 12/2 24/7 Wall St. | Wall Street’s AI Wunderkind Lost 67% in One Month. His Latest 167-Page Manifesto Reveals He’s Still Betting Big on AI.
- 12/2 Associated Press | BC-Most Active Stocks

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 -1.3%、1週 +10.8%、時間外 -0.1%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/27 24/7 Wall St. | Broadcom Makes More AI Money Than AMD—So Why Is AMD’s Stock Crushing It?
- 12/1 Yahoo Finance | Why AMD Stock Is Up Today
- 12/1 TradingView | AMD Stock Soars After Waymo Chooses Advanced Micro’s Processors To Power Robotaxi Fleet

#### Yahooファイナンス
検索語: `AMD`
- 12/2 AFP | Tech stock rebound stalls after US lawmakers grill Nvidia execs
- 12/2 Insider Monkey | 10 Most Popular AI Stocks on Wall Street Right Now
- 12/2 Just Auto | Waymo signs multiyear AMD deal for autonomous driving compute

### MSI（Motorola Solutions, Inc.、候補、光・通信・ネットワーク、前日比 +2.6%、1週 +5.7%、時間外 +0.0%）

#### Googleニュース
検索語: `Motorola Solutions stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/26 Trefis | How Hard Was It To Hold Motorola Solutions Stock?
- 11/30 Investor's Business Daily | Motorola, Zscaler Among 9 Hot Prospects On Various IBD Best Stock Lists
- 12/2 Yahoo Finance | Ken Fisher and 5 Other Big Funds Sold Motorola Solutions Last Quarter, While 8 Bought. Who’s Right?
- 12/2 TradingView | Motorola Solutions Insiders Sold Shares Worth Over $31M

#### Yahooファイナンス
検索語: `MSI`
- 11/27 GuruFocus.com | ETFs Are Net Sellers of Motorola Solutions (MSI) on Wednesday
- 11/27 Trefis | Is Axon Stock Priced Right Against Its Peers?

### LH（Labcorp Holdings Inc.、候補、時間外 -0.0%）

#### Googleニュース
検索語: `Labcorp stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/27 Yahoo Finance | Why Is Labcorp (LH) Up 0.2% Since Last Earnings Report?
- 11/29 MarketBeat | Labcorp Holdings Inc. $LH Shares Sold by First Trust Advisors LP
- 11/29 MarketBeat | Labcorp Holdings Inc. $LH Shares Purchased by Goldman Sachs Group Inc.

#### Yahooファイナンス
検索語: `LH`
- 11/26 Barchart | Is Wall Street Bullish or Bearish on Labcorp Holdings Stock?
- 11/29 Simply Wall St. | 3 AI Healthcare Stocks With Up To 24% Earnings Growth

### CRM（Salesforce, Inc.、AIソフト・セキュリティ・ITサービス、前日比 -1.1%、1週 -0.5%、時間外 -10.4%）

#### Googleニュース
検索語: `Salesforce stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/2 CNBC | Salesforce stock sinks 10% on weak earnings and revenue forecast
- 12/2 Yahoo Finance | Salesforce stock falls sharply after Q4 revenue, profit guidance miss estimates
- 12/2 MarketWatch | Salesforce’s stock sinks as earnings stoke Wall Street’s fears about AI growth
- 12/2 Barron's | Salesforce’s Earnings Need to Prove AI Won’t Eat Its Lunch

#### Yahooファイナンス
検索語: `CRM`
- 12/2 Barrons.com | Salesforce Stock Tumbles On Disappointing Guidance and AI Fears
- 12/2 Investing.com | Salesforce and Snowflake earnings: AI metrics and guidance in focus
- 12/2 Investor's Business Daily | Dow Jones Futures Fall As Salesforce Leads Earnings Movers; Nvidia's Huang Faces Senate Hearing

## 3. 引けまでに大きく下げた銘柄（2026-11-26〜2026-12-02 の見出し）

### SWKS（Skyworks Solutions, Inc.、半導体、前日比 -8.4%、1週 -4.5%、時間外 -0.4%）

#### Googleニュース
検索語: `Skyworks Solutions stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/27 MarketWatch | These stocks soared the most during a wild week highlighted by Huang’s return to Nvidia
- 12/2 MarketBeat | Skyworks Solutions (NASDAQ:SWKS) Stock Price Down 5.8% - Here's Why
- 12/2 Quiver Quantitative | Skyworks Solutions falls as chip-sector weakness compounds post-merger caution
- 12/2 Benzinga | Nvidia Slides 3% on Subpoenas, Health Care Rallies: Stock Market Today

#### Yahooファイナンス
検索語: `SWKS`
- 11/27 GuruFocus.com | Skyworks (SWKS) Stock Is Up 6.5% Today Along With Chip Rally
- 11/30 Simply Wall St. | Is Skyworks Solutions (SWKS) Priced For Perfection On Earnings?

### ALAB（Astera Labs, Inc.、半導体、前日比 -8.3%、1週 +8.5%、時間外 -0.9%）

#### Googleニュース
検索語: `Astera Labs stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/2 24/7 Wall St. | Astera Labs Stock Sinks After Marvell's CEO Says There's "No Longer a Market" for UALink Switches
- 12/2 Investing.com | Why is Astera Labs stock sliding today?
- 12/2 Yahoo Finance | Astera Labs Soars 18% in a Week. Is Amazon Selling Trainium to Outsiders Really That Good?
- 12/2 Stocks Down Under | Astera Labs (NASDAQ:ALAB) Stock Slides 10% as Marvell Flags Shift to Ethernet

#### Yahooファイナンス
検索語: `ALAB`
- （新しい見出しなし）

## 4. 引けまでに大きく上げた銘柄（2026-11-26〜2026-12-02 の見出し）

### DELL（Dell Technologies Inc.、AIサーバー・ストレージ・メモリ・端末、前日比 +1.2%、1週 +21.0%、時間外 -0.7%）

#### Googleニュース
検索語: `Dell stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/28 24/7 Wall St. | Dell Stock Shrugged Off the Nvidia Shipment Pause Reports and Jumped 6.7%
- 11/30 Yahoo Finance | Dell Technologies Inc. (DELL) Is a Trending Stock: Facts to Know Before Betting on It
- 11/30 Investing.com Canada | Why is Dell Technologies stock rallying today? By Investing.com
- 12/1 Benzinga | Why Is Dell Stock Surging Tuesday?

#### Yahooファイナンス
検索語: `DELL`
- 12/2 24/7 Wall St. | Supermicro Just Reported $19.9 Billion in Quarterly Sales. Its Growth Story Is Far From Over
- 12/2 ACCESS Newswire | Aible Minimum Viable Agency(TM), Built on NVIDIA and Benchmarked Across Dell Technologies, HPE, and Independent Testing, Delivers 1,000 Times More Cost-Efficient AI Agents at Scale
- 12/2 GlobeNewswire | WatchGuard Appoints Oscar Chavez-Arrieta as Head of Latin America

### STX（Seagate Technology Holdings plc、AIサーバー・ストレージ・メモリ・端末、前日比 -2.7%、1週 +19.7%、時間外 -0.3%）

#### Googleニュース
検索語: `Seagate stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/27 StreetInsider | Seagate stock jumps on analyst upgrade, oversold bounce
- 11/30 TradingView | Seagate Stock Jumps 10% as Nasdaq Leads Wall Street Higher
- 11/30 Barron's | Seagate Stock Plunged, but AI Still Needs Hard Drives
- 12/2 Investing.com | Why is Seagate Technology stock climbing today?

#### Yahooファイナンス
検索語: `STX`
- 12/1 Insider Monkey | Morgan Stanley’s 5 Best Data Center and Memory Stocks To Buy for 2027
- 12/2 24/7 Wall St. | SanDisk Falls 5%, Micron Dips 2% as DOJ’s NVIDIA Subpoena in China Smuggling Probes Hits AI Chip Stocks; Seagate Slides 3%

### WDC（Western Digital Corporation、AIサーバー・ストレージ・メモリ・端末、前日比 -4.2%、1週 +18.0%、時間外 -0.2%）

#### Googleニュース
検索語: `Western Digital stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/26 24/7 Wall St. | Western Digital Just Slid 21% in a Month. Can WDC Stock Hit $800 in 2027?
- 11/29 Yahoo Finance | Western Digital Corporation (NASDAQ:WDC): Strong AI Storage Demand Meets an Attractive Valuation
- 11/30 TradingView | Why Western Digital Stock Is Surging Today as Wall Street Sees Big Upside Ahead
- 11/30 StreetInsider | Western Digital stock jumps on memory market rally

#### Yahooファイナンス
検索語: `WDC`
- 12/1 Trefis | What Is Driving Micron Stock?
- 12/1 Trefis | What Sent Seagate Stock Higher On Monday?

### COHR（Coherent Corp.、光・通信・ネットワーク、前日比 -2.0%、1週 +32.8%、時間外 -1.1%）

#### Googleニュース
検索語: `Coherent stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/27 24/7 Wall St. | Coherent Jumps 12% as Optical Stocks Rebound From Wednesday's AI Selloff; Applied Optoelectronics and Lumentum Rise 7%
- 11/29 EBC Financial Group | Coherent Stock Surges 14% as AI Demand Fuels Growth and Spending
- 11/30 Coinpedia | Coherent Stock Soars 14% As AI Optical Chip Stocks Rally
- 11/30 Yahoo Finance | Coherent Cascaded 40% Lower Over 6 Months: This Massive Bank Predicts 96% Gains From Here

#### Yahooファイナンス
検索語: `COHR`
- 11/30 Barrons.com | Anthropic, Sandisk, Tesla, Bloom Energy, Palo Alto, and More Stocks That Explain Today’s Market
- 12/1 Zacks | AXTI Ramps Up InP Capacity: Can It Fuel Sustained Revenue Growth?
- 12/1 Zacks | Here's How Much a $1000 Investment in Coherent Made 10 Years Ago Would Be Worth Today

### CIEN（Ciena Corporation、光・通信・ネットワーク、前日比 -1.6%、1週 +21.8%、時間外 -0.6%）

#### Googleニュース
検索語: `Ciena stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 11/30 StockStory | NextNav, Keel Infrastructure, Coherent, Everpure, and Ciena stocks trade up, what you need to know
- 12/1 Trefis | Is Ciena Stock’s Slide A Bargain Or A Warning?
- 12/1 kalkine.com | Inside the Fiscal Third Quarter Results, Backlog and Fourth Quarter Outlook: Ciena (NYSE:CIEN) Stock Trades on Heavy Volume
- 12/2 TradingView | Corning Stock Slides 41.1% in Six Months: Buy, Hold or Sell?

#### Yahooファイナンス
検索語: `CIEN`
- 11/26 Insider Monkey | Morgan Stanley’s 8 Best Networking & Optical Communications Stocks to Buy for 2027
- 11/28 Simply Wall St. | 3 AI Infrastructure Stocks With Revenue Growth Up To 62%
- 11/28 Simply Wall St. | Nvidia And AI Infrastructure Stocks Worth Watching For Data Center Demand
