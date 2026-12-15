# テーマ監視 2026-12-15

# 判定のまとめ（ルールの判定と著者の判定を分けて表示）

- **ルールの判定**: 採用した売買ルール（スクリプト）が数値で決めたもの。損切りは買値の15%下の逆指値（日中に届けばその場で売れる）。
- **著者の判定**: ノートブックの著者の回答。買いは注文を止める理由があるときだけ【様子見】、保有はルールより早く手じまう理由があるときだけ【売り】。根拠は下の「著者の回答（全文）」。
- 2つが食い違うときに、どちらに従うかはユーザーが決める。

- **テーマ全体の急落（S2・記録だけ）: あり（S2）**（SOXが直近60取引日の最高値から -33.1%）。S2の日の順張りの候補には「S2なら見送る形」と付ける（売買のルールは変えない。記録してから採用を決める。2026-10-14）

- **特殊な下げ（記録だけ）: あり（特殊な下げ）**（2026-10-16から）（SOXが直近60取引日の最高値から -33.1%、前の1年の大きな上げ・雇用の弱さ・物価の再加速のうち 3つ）。1995年〜では、この形の後にSOXの下げが長引くことが多かった（後知恵を含む）。売買のルールは変えない（2026-11-03）

## 保有銘柄

| 銘柄 | ルール | 損益 | 時間外 | ルールの判定 | ルールの判定の理由 | 著者の判定 |
|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | -52.0% | -0.6% | **売り** | 終値 82.25 が損切り価格 145.7 以下 | 【未判定】（） |
| AMD | ボリンジャーIII | -24.4% | +0.3% | **売り** | 終値 415.79 が損切り価格 467.47 以下 | 【保有継続】（ボリンジャー） |

## 候補の判定（並びは上の「買う順番」の表と同じ）

- 並びは上の「買う順番」の表と同じ（RSの高い順。勝率の高い順ではない）。注文の値段・株数・逆指値は上の表を見る。勝率・1回平均は、そのルールの過去の成績（後知恵なしの監視銘柄・2015年〜の全部の合図）。
- 空き枠: 4（同時保有4銘柄まで。保有2、うちルールの売り2）。著者が【様子見】の候補を見送るかはユーザーが決める。

| 順 | 銘柄 | ルール | 過去の勝率 | 過去の1回平均 | RS | 時間外 | ルールの判定 | 著者の判定 |
|---|---|---|---|---|---|---|---|---|
| 1 | DELL（デル・テクノロジーズ） | 逆張り: 急落の底（担当: コナーズ）（指値の3日目） | 65% | +2.1% | 91 | -0.0% | 買い（指値 294.78、3取引日まで） | 【様子見】（コナーズ） |

- 時間外: 前の取引日の引けから、引け後（米国東部時間16〜20時）の最後の値までの騰落率（Yahoo。±5%以上は太字）。寄り付きの値段は、表の注文の目安（前日の終値で計算）から大きくずれることがある。原因の見出しは「ニュースの見出し」の節。

# 著者の回答（全文）

## 0_テーマの局面_ワインスタイン

1. **テーマ全体の局面**: 判定不能（第2章）[1, 2]。30週線「横ばい」だが線の上下・直前局面が不明で1・3を判別不能[3]。
2. **グループごとの局面**:
- 半導体｜ステージ4｜線下・下向き[3]
- 半導体製造装置・材料・設計ソフト・計測｜ステージ4｜線下・下向き[3]
- AIサーバー・ストレージ・メモリ・端末｜判定不能｜線下・上向きで局面不明[3]
- 光・通信・ネットワーク｜ステージ4｜線下・下向き[3]
- データセンターの電力・冷却・部品・受託製造・建設｜ステージ4｜線下・下向き[3]
- AIプラットフォーム・クラウド｜ステージ4｜線下・下向き[3]
- AIソフト・セキュリティ・ITサービス｜判定不能｜線上付近・上向きで局面不明[3]
3. **転換の兆し**: 崩れ（ステージ4）の兆しあり[4, 5]。NASDAQ100の30週線下落・S&P500横ばい（第8章）[4]、5グループの30週線下落（第3章）[5]が該当。50日線・20週線・割合・ニュース・マクロは規定なし[6-8]。
4. **テーマの外**: 判定不能（ヒートマップ省略）。

（全体の版が空の応答だったため、1〜2節だけの短い版で送り直した回答。ヒートマップ・急騰急落・ニュースは渡していない）

## 1_コナーズ_prompt_1

## DELL（DELL）
1. **投資判断**: 【様子見】（200日線下のため見送り）
2. **止める理由の確認**:
   - 本が禁じる形・状況｜あり｜200日線(364.64)下側での買い禁止（第4章・ルールブック5節）[1, 2]
   - 避けるべき時期（決算など）｜なし｜決算は規定なし・月初非該当（第11章）[3]
   - 悪材料｜判定不能｜ニュース調査なし
3. **現状パターンと価格**:
   - 現状パターン: A（条件成立・200日線下）
   - 本日の発注: 翌日の寄り付きで成行（見送り）
4. **注意点**: 本書はストップ不使用が原則（第6章）[4]。

## 1_ボリンジャー_prompt_1

## AMD（AMD）
1. **投資判断**: 【保有継続】（早期手じまい不要）
2. **止める理由の確認**:
- 本が禁じる形・状況｜なし｜危険な形なし（第17章）[1]
- 避けるべき時期（決算など）｜なし｜マニュアルに規定なし
- 悪材料｜判定不能｜調査なし
3. **現状パターンと価格**:
- 現状パターン: 保有中（バンド内）
- 売りの予約注文: 指値 513.11（現在値比 +23.4%）[1]
4. **注意点**: 損切り・大陰線条件は成立済み。

# 送信上の注意（Routineが加えた事実）

- 著者プロンプトが8,000文字上限を超えたため、ボリンジャー・コナーズへは「グループごとの悪いニュースの流れ」の表と「テーマ全体のニュース」を省いた短縮版（約7,000文字）を送った。最初の送信（全体版）は空の応答で失敗。

# スキャン（数値と事実）

- 監視銘柄 87（判定できたのは 87）。
- この一覧は数値と事実だけ。売買の判断は著者のノートブックが行う。

## 1. テーマ（グループ）の強さ

| グループ | 銘柄数 | 1週 | 1カ月 | 3カ月 | 3カ月の順位 | 50日線より上の銘柄の割合 | グループ指数の30週線の局面（線との乖離、4週前からの線の傾き） |
|---|---|---|---|---|---|---|---|
| 半導体 | 16 | -1.5% | -14.7% | -17.8% | 5位 | 6% | 下落（-20.2%、-0.4%） |
| 半導体製造装置・材料・設計ソフト・計測 | 9 | -4.3% | -12.7% | -20.5% | 6位 | 0% | 下落（-22.6%、-2.2%） |
| AIサーバー・ストレージ・メモリ・端末 | 9 | -7.4% | -8.0% | -24.9% | 7位 | 0% | 横ばい（-20.8%、+1.9%） |
| 光・通信・ネットワーク | 9 | -1.6% | +2.1% | -3.6% | 2位 | 67% | 下落（-7.4%、-1.0%） |
| データセンターの電力・冷却・部品・受託製造・建設 | 19 | -4.6% | -6.6% | -7.7% | 4位 | 11% | 下落（-13.2%、-1.8%） |
| AIプラットフォーム・クラウド | 11 | -3.5% | -6.2% | -2.2% | 1位 | 27% | 下落（-9.7%、-1.1%） |
| AIソフト・セキュリティ・ITサービス | 14 | -7.5% | -2.4% | -4.0% | 3位 | 29% | 横ばい（-0.8%、+2.8%） |

## 2. テーマ全体の状態と早めの警告

- 市場全体の30週線による局面: S&P500指数 **横ばい**／NASDAQ100指数 **下落**（急落の底で買うルールは、過去の検証で下落相場で特に強く、横ばいの相場では負けていた）
- **2倍ETFを使う局面（案1、2026-10-13 採用）: S&P500の20週線（100日線）で 下落** → 新しく買う銘柄は、2倍ETFのある銘柄も元の株で買う（保有中のETFはそのまま）（SPY 688.57、100日線 754.37、20日前の線 759.25。上昇＝線より上かつ線が上向き）
- **テーマ全体の急落（S2、記録だけ。売買のルールは変えない）: あり（S2）**（SOX 8840.19、直近60取引日の最高値 13217.82 から -33.1%。S2＝最高値から−10%以上）。S2のときに「順張りの新しい買いだけ止める」形を記録で比べる（2026-10-14 ユーザー決定。バックテストでは年率は上がったが2つの期間ではどちらも少し下回ったため、記録してから採用を決める。`バックテスト結果/テーマ全体の急落を検知して手じまう・買いを止める.md`）
- **グループごとの悪いニュースの流れ（記録だけ。売買のルールは変えない。2026-12-02〜2026-12-15）**: 会社の名前と悪い言葉（格下げ・目標株価の引き下げ・見通しの引き下げ・予想未達・急落・信用・訴訟・輸出規制など）の両方がある見出しの数（Googleニュース、`tools/news_headlines.py`）。10取引日の1銘柄あたりが一番多いグループに印。2026年7〜11月の確かめでは、印のグループの合図は10月は成績が悪かった（1回平均 −10.6%、ほか −5.6%）が、7〜9月は逆に良かった（+11.6%、ほか +6.7%）（`バックテスト結果/実際の運用の期間の確認_2026-10-23/グループの悪いニュースの流れ.md`。2026-11-04）

| グループ | 悪いニュース 直近5取引日 | その前の5取引日 | 10取引日の1銘柄あたり | 良いニュース 10取引日（1銘柄あたり） | 印 |
|---|---|---|---|---|---|
| 半導体（16） | 29件 | 32件 | 3.8 | 39件（2.4） | **悪いニュースが続いている** |
| AIプラットフォーム・クラウド（11） | 21件 | 8件 | 2.6 | 3件（0.3） |  |
| AIサーバー・ストレージ・メモリ・端末（9） | 5件 | 8件 | 1.4 | 30件（3.3） | **良いニュースが多い** |
| 光・通信・ネットワーク（9） | 9件 | 2件 | 1.2 | 7件（0.8） |  |
| データセンターの電力・冷却・部品・受託製造・建設（19） | 3件 | 14件 | 0.9 | 13件（0.7） |  |
| AIソフト・セキュリティ・ITサービス（14） | 7件 | 3件 | 0.7 | 12件（0.9） |  |
| 半導体製造装置・材料・設計ソフト・計測（9） | 1件 | 3件 | 0.4 | 12件（1.3） |  |

印のグループ（半導体）の最近の見出し: 2026-12-15 Micron Made Its Bed Now: Investors Have To Sleep In It (Rating Downgrade) (NASDAQ:MU)（Seeking Alpha）／2026-12-15 AMD Stock: Why You Should Consider Put Options (Rating Downgrade) (NASDAQ:AMD)（Seeking Alpha）／2026-12-15 NVIDIA (NASDAQ:NVDA) Stock Price Down 3.6% on Analyst Downgrade（MarketBeat）

良いニュースが多いグループ（AIサーバー・ストレージ・メモリ・端末）の最近の見出し: 2026-12-15 Apple Hospitality REIT upgraded by KeyBanc Capital Markets with a new price target（Quantisnow）／2026-12-15 Apple to make its AI servers more powerful, new devices to benefit from the upgrade（India Today）

- **特殊な下げ（記録だけ。売買のルールは変えない）: あり（特殊な下げ）**（2026-10-16から）。SOX は直近60取引日の最高値から -33.1%（−15%以下が条件）、●A 前の1年の上げ +96.4%（+80%以上）、●B 雇用の伸び 47千人/月（2026-11まで。10万人未満）、●C 物価 4.1%（2026-10。3か月前 3.5%。3.5%以上で再加速）＝3つ（2つ以上が条件）。1995年〜でSOXが−15%以下かつ条件2つ以上の日は、120日後にSOXが下だったのが69%・250日後が70%（中央値 −33%）、AI以外の8業種の平均は250日後 −7%。ただし条件は過去を見て選んだもの（条件が2つ以上の局面は約5回）で、2026年7〜9月にこの間テーマを買わないと、その後の戻りを逃して2026年の成績は下がった（`バックテスト結果/実際の運用の期間の確認_2026-10-23/特殊な下げと過去の似た下げ.md`。2026-11-03）
- テーマ指数（監視銘柄の等金額平均）の30週線による局面: **横ばい**（上昇＝線より上かつ上向き、下落＝線より下かつ下向き、それ以外＝横ばい。ワインスタインのステージの近似）
- テーマ指数と50日線: 50日線より下（乖離 -8.4%）
- S&P500に対する相対的な強さ: 50日平均より下（S&P500より弱い）
- 監視銘柄のうち50日線より上の割合: 18%
- 警告（割合が40%未満かつテーマ指数が50日線より下）: **出ている**
- 参考（バックテスト）: 30週線の「下落」は高値から10〜33%下げた後に出る遅い判定。50日線・割合・相対的な強さは高値から2〜8%で出るが、誤報が年15回以上ある。警告中に新しい買いを止めると、押し目買い（ボリンジャーIII）の成績は大きく下がった（`バックテスト結果/テーマ監視銘柄・直近3年.md` 11・12節）。

## 3. ヒートマップ（Finviz、全米の業種別の騰落率）

3カ月の騰落率の上位15業種（テーマの外で強くなっている業種の確認用）:

| 順位 | 業種 | 1週 | 1カ月 | 3カ月 | 6カ月 | 1年 |
|---|---|---|---|---|---|---|
| 1 | Advertising Agencies | -1.9% | +3.7% | +25.4% | -9.1% | -28.7% |
| 2 | Lodging | -6.4% | -4.6% | +17.0% | +1.2% | +25.4% |
| 3 | Consulting Services | -4.5% | -0.4% | +14.4% | +17.3% | -6.9% |
| 4 | Medical Distribution | -3.0% | -4.5% | +13.9% | +25.2% | +20.5% |
| 5 | Mortgage Finance | +1.0% | +10.0% | +13.8% | +1.2% | -26.6% |
| 6 | Beverages - Wineries & Distilleries | -4.6% | -3.1% | +13.6% | +2.8% | -7.7% |
| 7 | Discount Stores | -5.4% | -5.5% | +13.0% | +2.9% | +9.2% |
| 8 | Furnishings, Fixtures & Appliances | -6.3% | -0.5% | +12.5% | +17.7% | +10.9% |
| 9 | Household & Personal Products | -3.6% | -1.2% | +12.3% | +10.8% | +13.6% |
| 10 | REIT - Hotel & Motel | -6.8% | -3.8% | +12.2% | +4.8% | +39.6% |
| 11 | Restaurants | -2.4% | +1.3% | +11.1% | +1.8% | +1.4% |
| 12 | Insurance Brokers | -5.4% | -2.6% | +10.3% | +17.6% | +0.9% |
| 13 | Home Improvement Retail | -5.4% | -5.2% | +9.7% | -2.5% | -9.6% |
| 14 | Leisure | -4.7% | -5.8% | +9.5% | -2.7% | -5.0% |
| 15 | Security & Protection Services | -3.0% | -1.2% | +9.5% | +19.4% | +15.1% |

テーマの業種の順位（3カ月、全144業種中）: Semiconductors 139位、Semiconductor Equipment & Materials 136位、Computer Hardware 142位、Communication Equipment 83位、Electronic Components 122位、Software - Infrastructure 101位、Software - Application 75位、Internet Content & Information 119位

## 4. 急騰・急落した銘柄（前日比±5%以上、または出来高が50日平均の2倍以上）

原因のニュースをサブエージェントが調べ、候補・保有銘柄の判定材料として著者に渡す。急騰・急落そのものは売買の合図にしない（後知恵のないS&P500全体のバックテストでは、急騰の翌日に買うルールは年率7%、急落の翌日に買うルールは年率9〜10%で、採用した3つのルールより優れていなかった）。

| 銘柄 | グループ | 前日比 | 出来高（50日平均の倍） | 終値 | 50日線 | RS | 局面 |
|---|---|---|---|---|---|---|---|
| ORCL | AIプラットフォーム・クラウド | +9.9% | 2.7倍 | 108.32 | 下 | 3 | 下げ |
| DDOG | AIソフト・セキュリティ・ITサービス | +6.3% | 1.5倍 | 187.03 | 下 | 54 | 下げ |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

## 4-2. 監視外の注目銘柄（S&P500・NASDAQ100のうち監視銘柄に入っていない銘柄）

条件: 流動性（株価5ドル以上・50日平均出来高25万株以上）があり、(a) 前日比+8%以上かつ出来高が50日平均の2倍以上、または (b) 終値が直前1年の最高値（終値）を上回り、RS≧90。RSの高い順に5銘柄（ニュースを調べる）。監視銘柄に入れるかはユーザーが決める。

該当なし

## 5. 保有銘柄の手じまい条件（`新分析ツール/保有銘柄.md`）

| 銘柄 | ルール | 買った日 | 買値 | 終値 | 損益 | 損切り価格（買値の15%下、逆指値） | ルールの手じまい条件 | 出来高2倍の大陰線（買った後の直近5日） | 次回決算予定日 |
|---|---|---|---|---|---|---|---|---|---|
| SNDK | ルール外（ユーザーの判断。この日はどのルールの合図もなし） | 2026-10-21 | 171.41（株式分割 1→8 に合わせて直した値。記録は 1371.30） | 82.25 | -52.0% | 145.70 | **損切り価格を下回った**（2026-10-30 の安値 139.40。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） ルールが不明（保有銘柄.md の「ルール」を確認） | なし | 2027-02-10 |
| AMD | ボリンジャーIII | 2026-10-21 | 549.97 | 415.79 | -24.4% | 467.47 | **損切り価格を下回った**（2026-11-02 の安値 466.07。逆指値なら約定済み。まだ持っていれば次の寄り付きで売る） **成立（出来高2倍の大陰線が 2026-11-05 に出た → まだ持っていれば次の寄り付きで全部売る）** 売りの指値: 上部バンド 513.11（今夜この値に置き直す。届いた日に売れる）（2倍ETF AMUU で持っている場合も、判定は元の株 AMD の値段） | なし | 2027-02-02 |

- 出来高2倍の大陰線: 実体（始値−終値）が前日までのATR(14)の1.5倍以上、終値がその日の値幅の下25%以内、出来高が前日までの50日平均の2倍以上の日。**押し目（ボリンジャーIII）・急落の底の保有では売りのルール**: 出たら翌日の寄り付きで全部売り、空いた枠で次の合図を買う（2026-10-02 ユーザー決定。`バックテスト結果/やり直し_売りの合図の組み合わせ.md`。乱数3組とも年率が約+2ポイント、最大下落率もやや下がった）。ミネルヴィニ・新高値V2の保有では事実の表示（順張りに足しても良くならなかった）。

- 半分売りの合図（ミネルヴィニ・新高値V2の保有だけ）: 反転のローソク足（かぶせ線・弱気の包み足・宵の明星・流れ星）＋出来高が50日平均の1.5倍以上＋RSI(14)が前日か当日に70以上。買った後に最初に出た日の翌日の寄り付きで半分売り、残り半分は50日線割れ・損切り15%まで持つ（2026-10-01 ユーザー決定。`バックテスト結果/半分だけ売るとオニールの空き枠.md`）。

- かぶせ線（ミネルヴィニ・新高値V2の保有だけ）: 上昇中の陽線の翌日に、前日の高値より上で寄り付き、前日の陽線の真ん中より下（前日の始値より上）で引けた日。翌日の寄り付きで全部売り、空いた枠で次の合図を買う。半分売りより優先する（2026-10-01 ユーザー決定。`バックテスト結果/2倍ETFで売って買い直す.md`。順張りの売買の25%で出て、1回平均+2.0%、年率 21.4%→26.4%）。

## 5-2. 前日（2026-12-14の引け）の【買い（予約）】の確認

前日の【買い（予約）】はなし。

## 6. 候補（採用したルールの条件が成立＝A。予約（B）は2026-10-25から注文せず、節6-3に参考の表示だけ）

建玉の目安: 同時保有4銘柄まで、1銘柄に資金の25%（資金÷4）、損切りは買値の15%下（ユーザー決定 2026-09-29）。

パターン: A＝最新の足で採用ルールの条件が成立（押し目・ミネルヴィニ・新高値V2は翌日の寄り付きで成行、急落の底は合図の日の終値の2%下に指値で3取引日待つ。2026-11-03 ユーザー採用）。条件の成立が目前の銘柄（B）は、予約の注文をやめたので節6-3に参考として出す（2026-10-25 ユーザー決定）。

| 銘柄 | グループ | パターン | 種類 | ルールの過去の成績 | 終値 | 前日比 | RS | 50日線の傾き | 局面 | 当てはまった条件 | 次回決算予定日 | 注文の目安 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DELL | AIサーバー・ストレージ・メモリ・端末 | A | 逆張り: 急落の底（担当: コナーズ）（指値の3日目） | 2位（勝率65%・1回平均+2.1%） | 298.30 | -0.1% | 91 | -18.3% | 下げ | 2026-12-11の合図: 直前5日の最高値（終値）から-15.3%下落（−15%以上）、RSI(2)=9.4（≦10）、急落の前は50日線＞200日線。市場全体の局面: S&P500 横ばい／NASDAQ100 下落。その後まだ指値に届かず、終値は5日線以下 | 2027-02-25（72日後） | 指値買い 294.78（合図の日 2026-12-11 の終値 300.80 の2%下。今日が最後の日。届かなければ見送り、途中で終値が5日線を上回ったら取り消す）。損切り: 約定した値段の15%下。手じまい: 終値が5日線（今日 316.34）を上回った翌日の寄り付き（コナーズ）。同じ銘柄の別の合図の指値もある: 292.33（2026-12-15の合図、今日から3取引日）。どちらか先に約定した方だけ買い、もう一方は取り消す（1銘柄1回・1枠）。同じ銘柄の別の合図の指値もある: 292.64（2026-12-14の合図、今日から2取引日）。どちらか先に約定した方だけ買い、もう一方は取り消す（1銘柄1回・1枠）。**元の株で買う**（2倍ETF DLLL のある銘柄だが、S&P500が20週線で「下落」の局面のため。案1）。**株数の目安: 8株**（2,384ドル÷294.78。注文の価格）、購入金額 約2,358ドル |

- 局面（判定式はClaudeが置いたもの）: **上昇相場**＝終値 > 50日線 > 200日線、50日線が20取引日前より2%以上高い、ADX(14) ≧ 20／**下落相場**＝終値 < 50日線 < 200日線、50日線が20取引日前より2%以上低い、ADX(14) ≧ 20／**上げ**＝それ以外で終値が50日線より上、かつ50日線が10取引日前より上か20日線が5取引日前より上／**下げ**＝それ以外で終値が50日線より下、かつ50日線が10取引日前より下か20日線が5取引日前より下（急な下げの初めは50日線がまだ上向きのため20日線でも見る）／**レンジ**＝どれにも当たらない（2026-11-05 から5つ。それまでは上昇相場とレンジの2つだけで、下げている銘柄もレンジと出ていた）。

- 2倍ETF: 2倍ETFがある銘柄（ユーザーがムームー証券で買えることを確認した38銘柄のうち、目減りが年15%未満のもの）は、株の代わりに2倍ETFを買う（2026-10-04 ユーザー決定。`バックテスト結果/2倍ETFを使う決まり.md`。年率 約27%→約33%、確定した損益だけの最大下落率 約30%→約31%、含み損込みは約33%→約45%）。買う金額は株と同じ（資金の25%）。合図・損切り（元の株の買値の15%下＝ETFでは約30%下）・手じまいはすべて元の株の値段で判定する。指値・逆指値はETFの値段に直して置く。どのETFかは `新分析ツール/2倍ETFの対応表.json`（売買代金が1日500万ドル以上で、直近1年の目減りが一番小さいもの）。**2倍ETFで買うのは、S&P500が20週線（100日線）で「上昇」の局面のときだけ。横ばい・下落の局面では元の株で買う**（案1、2026-10-13 ユーザー採用。買う日に決め、買った後は局面が変わってもそのまま持つ。`バックテスト結果/流れ（市場の局面）を使う形.md`）。

- ルールの過去の成績: 今の売りのルールで、後知恵なしの監視銘柄・2015年〜の全部の合図の1回ごとの成績（2026-10-02計算、`新分析ツール/バックテスト結果/ルールごとの成績.md`）。順位は1回平均（1回の売買で平均いくら増えるか）の順。表はパターン（A→B）ごとに、この順位の良い順に並べた（表示の順番だけ。買う順番・件数の上限は変えていない。候補の選び方を変えても成績は変わらなかったため。2026-10-02 ユーザーの指示）。著者には渡さない。

- 同じ銘柄に急落の底の指値が2本以上ある銘柄は1行にまとめた（値段の高い指値を残し、ほかは注文の目安の後ろに書いた。先に約定した方だけ買う。2026-12-15 ユーザーの指摘）: DELL

- 悪いニュースが続いているグループ（半導体）の候補（記録だけ。売買のルールは変えない。著者には渡さない）: なし

- 候補の数: 空き枠4（同時保有4銘柄まで。保有2、うち今日ルールの売りが成立2）＋予備2件まで表に出した（2026-10-25 ユーザー決定）。省いた候補はない。

- テーマの外の候補（グループが「テーマの外」）: 監視銘柄の候補で枠が埋まらないときに使う（監視銘柄の候補を先に買う）。S&P500の今の構成銘柄のうち監視銘柄でない銘柄から、RS≧90・30週線が上向きで終値がその上・業種の3カ月の強さが上位20%の17銘柄を調べ、空き枠2つ分まで出した。バックテストでは、テーマの外の強い銘柄で空き枠を埋めると、テーマが弱い時期の成績が支えられた（`バックテスト結果/半導体・AIに特化した場合.md`。2026-10-01 ユーザー決定）。

- RS≧80の押し目（ボリンジャーIII）は、バックテストで成績がより安定していた（PF3.27、最大下落20%）。

## 6-3. 参考: 条件の成立が目前の銘柄（予約は注文しない・著者には送らない）

2026-10-25 ユーザー決定: 予約（逆指値・指値）の注文はやめ、参考の表示だけにする。毎朝のツールと同じ条件・値段で予約の約定をバックテストに入れると、どの形も年率が下がった（後知恵なし 35.7%→30.7〜34.2%、87銘柄 45.6%→34.2〜42.6%。`バックテスト結果/点検_2026-10-25/`）。引けで条件がそろえば、翌朝の節6に買いの候補（A）として出る。各ルールでRSの高い順に2件まで。

| 参考の銘柄 | グループ | 種類 | 終値 | 前日比 | RS | 当てはまった条件 | 条件がそろう目安の価格（注文はしない） |
|---|---|---|---|---|---|---|---|
| JCI | データセンターの電力・冷却・部品・受託製造・建設 | ボリンジャー メソッドIII（%bが0.05未満に近い） | 132.22 | -1.2% | 44 | %b=0.168（0.05まであと少し）、21日II%=+0.069（>0） | 130.23（この値より下で引けると翌朝の買いの候補（A）。目安） |
| HUBB | データセンターの電力・冷却・部品・受託製造・建設 | ボリンジャー メソッドIII（%bが0.05未満に近い） | 411.92 | -2.8% | 24 | %b=0.142（0.05まであと少し）、21日II%=+0.012（>0） | 407.11（この値より下で引けると翌朝の買いの候補（A）。目安） |



# ニュース（サブエージェントの調査）

# ニュース調査（2026-12-15の引け時点、書いた日 2026-12-16 JST）
出典は headlines.md の見出し（媒体・日付）。WebSearch は見出しで分からない点だけ（結果は日付が合わないものが多く、確認できたものだけ記載）。

## テーマ全体の下げの原因（S2あり・1週-5%以下のグループあり→追加調査）
- 見出し確認: 12/15 Motley Fool「Nvidiaが急落、AMD・Broadcomは半導体売りに逆行」／IBD「Dow・Nvidiaが新安値、Anthropic・SpaceX・Cloudflareは上げ」／Nasdaq「Chip Stocks Crumble」。市場全体は12/15 Reuters「Oracleは急伸も米株は下落、エネルギー株が重し」、MarketWatch「Dow・Nasdaqが2026年の年初来でマイナス転落」、沖縄タイムス「NY株786ドル安、約8カ月ぶり安値」。
- 12/10〜11: NvidiaがAIシステムの一部を自社保有（リース型）にする方針（Huang氏の下院情報委員会向け証言）でDell -8〜9%、Super Micro・HPEなどAIサーバー株が下落（24/7 Wall St. 12/11、Beinsure 12/12）。台湾が米当局と中国向けAIサーバーの迂回輸出を調査（24/7 Wall St. 12/11、Webull）。
- 信用: 12/15 Moneycontrol「CoreWeaveのCDSが34bp拡大し1,293bp。OracleとBroadcomのスプレッドは縮小」、TradingKey「Oracle決算でAI債務への懸念が和らぐ」。格付け・増資の新規見出しは確認できず。
- 同日下げた別業界: ソフト（AIソフト・セキュリティ・ITサービス 1週-7.5%）。Adobeは12/9決算後に2027年売上見通し未達で下落、CRM・NOWも下落（Benzinga・MarketWatch 12/9-10。「SaaSpocalypse」への懸念 SiliconANGLE 12/9）。HPQは12/14 JPMorgan格下げ（Investing.com・TradingView）。
- 経済指標・金利・要人: 12/15 Yahoo!ファイナンス(フィスコ)「インフレ高止まりで過剰な利上げを警戒」、Seeking Alpha「Inflation, Fed Uncertainty, And AI Volatility」。個別の数値は見出しのみで未確認。
- 「〇〇ショック」: AI関連の名前が付いた報道は見つからなかった（検索語「ショック 株」の結果は日本株・国債の話題のみ）。
- 12/15 NVDAは格下げで-3.6%（MarketBeat）。BofAは半導体売りが続くと見て2027年の回復銘柄5つを挙げた（BeInCrypto 12/15）。

## 引け後・時間外の材料
- SNDK: 時間外 -0.6%。原因の見出しは見つからなかった。
- AMD: 時間外 +0.3%。原因の見出しは見つからなかった。
- DELL: 時間外 -0.0%。原因の見出しは見つからなかった。
- ±5%以上の時間外の監視銘柄: なし（headlines.md 0節）。Oracleは12/14引け後決算で時間外+5%（株探・Moomoo 12/15）、翌12/15の通常取引は+9.9%。Datadog時間外+1.0%（Benzinga）。

## SNDK（保有）
- 12/9 Benzinga「Why Is Sandisk Stock Falling Wednesday?」、12/10 Motley Fool「Why Sandisk Stock Just Dropped」、12/14 Investing.com「surging today?」（中身は未確認）。
- 12/15 24/7 Wall St.: Micronが350億ドルの自社株買いを発表、12/17に決算（同業のメモリ関連）。
- 12/11 24/7 Wall St.: AIサーバー株がNvidiaの証言と台湾の輸出調査で下落（SNDK固有の記述なし）。
- 前日比-4.6%の原因となる固有のニュースは見つからなかった（見出し・検索とも）。
- 悪材料: 確認できず（固有のもの）。次回決算 2027-02-10（scan.md）。

## AMD（保有）
- 12/15 Yahoo Finance: BofAは格下げ（目標株価引き下げ）後も Buy を維持。12/15 Seeking Alpha: 「AMD: プットオプションを検討する理由 (Rating Downgrade)」。12/15 24/7 Wall St.: 年初来+97%だが過去1カ月で-21%。
- 12/15 AMDはNvidia急落・半導体売りに逆行して+1.8%（Motley Fool）。
- 12/15 24/7 Wall St.「Trump Makes His Case for Selling AI Chips to China」（輸出規制に関する報道。中身は未確認）。11/16 Motley Fool: Megaspeed経由のNvidiaチップ中国流入が報じられ、AMDにも規制強化の見方（検索結果）。
- 悪材料: あり（アナリストの格下げ・目標株価引き下げの見出し、輸出規制の不透明感。いずれも出典は上記）。

## DELL（候補）
- 12/11 Benzinga・Investing.com・Barron's「The 2 Threats That Are Dragging Dell Stock Down」、12/12 Beinsure「Nvidiaが AI サーバーのリースへ移行、Dell -9%」。
- 内容: Nvidiaが一部のAIシステムの所有を保持し、サーバーメーカー経由で売らない方針（検索結果 cryptobriefing 等）。Taiwan・米当局のAIサーバー迂回輸出調査（Webull）。影響の大きさは出典間で食い違い（-5.6〜9%）。
- 12/15 24/7 Wall St.: 「Dellは収益性の高い局面に入る可能性」という予想記事。
- 悪材料: あり（Nvidiaの供給モデル変更、輸出調査）。次回決算日: 2027-02-25（scan.md。会社の公式発表は未確認）。

## ORCL（前日比 +9.9%）
- 12/15 IBD「売上+38%でOracle急伸」、Reuters「米株序盤、オラクルが8％高」、Kalkine「38%増収」、朝鮮日報「クラウド売上高が1年で2倍」。時間外 +5%（株探 12/15）。
- 12/15 TradingKey: 決算でAI債務への懸念が和らいだ。12/15 Barron's「2027年のAIトレードの手がかり」。
- ガイダンス・設備投資の数字は見出しだけでは不明（検索でも2026年12月分は取得不可）。

## DDOG（前日比 +6.3%）
- 12/15 Benzinga: 時間外 +1.02%。ORCL決算を受けたソフト・クラウド株の反発の中の動き（Yahoo Finance 12/15「Chip stocks attempt comeback as Oracle earnings beat lifts AI trade」）。
- DDOG固有の決算・格上げ・提携などの見出しは見つからなかった。原因は確認できず（検索でも12月分は取得不可）。
- 悪材料: 確認できず。

## テーマ全体の大きなニュース（直近1週間）
- Nvidiaの供給モデル変更・台湾の輸出調査・中国向けチップ販売をめぐる報道（上記）。12/15 Nvidia株は新安値圏（IBD）。
- Micronが12/17決算を前に350億ドルの自社株買い（24/7 Wall St. 12/15）。
- Renesasがシャープ亀山工場を850億円で取得（12/15）。Nscale（英AI新興）が米Ionic Digitalとの合併を検討、その後米国での逆さ買収交渉を終了（Reuters・The Times 12/15、資金面の圧力）。
- 監視外の注目銘柄: 該当なし（scan.md 4-2節）。


# ニュースの見出し（プログラムが自動で取得）

- Googleニュース（日付を指定）とYahooファイナンスの見出しを `tools/news_headlines.py` が自動で並べたもの。日付は米国東部時間の配信日（引け後の記事は翌日付）。原因の判断・売買の判断はしていない。
- 調べた銘柄の選び方: ①保有 ②今日の候補 ③時間外に±5%以上動いた監視銘柄 は全部、④引けまでに大きく動いた銘柄（1週で±5%のグループの上位3・1日で±7%）は合計12銘柄まで。
- 1週で−5%以下のグループ: AIソフト・セキュリティ・ITサービス（-7.5%）、AIサーバー・ストレージ・メモリ・端末（-7.4%）
- 1週で+5%以上のグループ: なし

## 0. 時間外（引け後）の値動き（2026-12-15 の引けから、Yahoo。±3%以上の監視銘柄と、保有・候補は全部）

| 銘柄 | 区分 | 引け | 時間外 | 騰落率 |
|---|---|---|---|---|
| SNDK | 保有 | 82.23 | 81.74（17:18 ET） | -0.6% |
| AMD | 保有 | 415.59 | 416.90（17:18 ET） | +0.3% |
| DELL | 候補 | 298.29 | 298.20（17:17 ET） | -0.0% |

## 1. 市場全体（2026-12-15）

### 市場全体（英語のまとめ記事）
検索語: `stocks Wall Street close Nasdaq`
- 12/15 Reuters | Oracle jumps but US stocks close down as energy shares weigh
- 12/15 MarketWatch | Dow and Nasdaq turn negative for 2026 as sellers seize control of the stock market
- 12/15 Seeking Alpha | Stock Market Sleigh Ride: Inflation, Fed Uncertainty, And AI Volatility Close Out 2026
- 12/15 24/7 Wall St. | Stock Market Today: Oracle Dampens Stocks’ Inflation Fears Before the Opening Bell

### 市場全体（Stock Market Today）
検索語: `"stock market today"`
- 12/15 Benzinga | Stock Market Today: Dow Jones, S&P 500, Nasdaq 100 Futures Rise as Trump Mulls Sending American Crude to
- 12/15 The Motley Fool | Stock Market Today, Dec. 15: Why Nvidia Stock Plunged Today as AMD and Broadcom Bucked the Semiconductor Sell-Off
- 12/15 Yahoo Finance | The S&P 500 is having its fourth-worst start to December since 1950, but history says a Santa Claus rally could still be coming
- 12/15 Yahoo Finance | The stock market is pricing in an earnings collapse that may never come
- 12/15 24/7 Wall St. | S&P 500 Today: What Investors Need to Know as the Stock Market Opens

### 市場全体（日本語のまとめ記事）
検索語: `米国株式市場 OR NY株`
- 12/15 Reuters | 米国株式市場・序盤＝反発、オラクルが8％高
- 12/15 Yahoo!ファイナンス | 米国株式市場は続落、インフレ高止まりで過剰な利上げを警戒（15日）(フィスコ)
- 12/15 ニューズウィーク日本版 | 米国株式市場＝続落、オラクル急伸も買い広がらず エネルギー株が重し
- 12/15 沖縄タイムス社 | ＮＹ株７８６ドル安、約８カ月ぶり安値

### 半導体・AI株（英語）
検索語: `chip stocks OR semiconductor stocks OR AI stocks`
- 12/15 Yahoo Finance | Chip stocks attempt comeback as Oracle earnings beat lifts AI trade
- 12/15 Nasdaq | Stocks End Lower as Chip Stocks Crumble
- 12/15 Investing.com | Priced for pain or ready to rebound? 3 EU chip stocks BofA eyes for 2027
- 12/15 The Motley Fool | Not Nvidia. Not Broadcom. If I Could Buy and Hold Only 1 Artificial Intelligence (AI) Chip Stock Through 2030, It Would Be This One.
- 12/15 BeInCrypto | Bank of America Sees Deeper Chip Selloff, Names 5 Stocks for 2027 Recovery

### 信用（社債・借金）
検索語: `AI debt OR bonds OR credit spreads OR CDS`
- 12/15 DataDrivenInvestor | Can We See the Next Financial Crisis Coming? Warning Signs from 2008
- 12/15 Forbes | The Best CD Rates Of December 2026 (Up To 5.40% APY)
- 12/15 TradingKey | Oracle Earnings Ease Wall Street Concerns Over AI Debt
- 12/15 Businesskorea | [Insights] U.S. AI Debt Surges, Threatening South Korea Semiconductor Boom
- 12/15 Moneycontrol.com | CoreWeave CDS spread jumps 34 bps to 1,293 as AI debt concerns persist; Oracle, Broadcom spreads narrow

### 「〇〇ショック」の呼び名（日本語）
検索語: `ショック 株`
- 12/15 日本経済新聞 | カシオの高野社長「中計2年前倒し達成へ、ROE10%超に満足せず」
- 12/15 BeInCrypto | ゴールドマン株、歴史的買い場か再び2018年の下落か
- 12/15 SEVENTIE TWO | ムーンバットが6日続伸で上昇率トップ｜「SVT インデックス」12月15日
- 12/15 日本経済新聞 | 日本国債、海外投資家が買い 長期金利2.5%「骨太ショック」前に低下
- 12/15 PANews | Tom Lee最新インタビュー：米国株と暗号資産市場はすでに回復条件を備えている

### 引け後・時間外の動き（英語）
検索語: `"after hours" OR "after the bell" OR "extended trading" stocks`
- 12/15 Seeking Alpha | Worthington Enterprises advances 12% after hours, Q2 results top estimates (WOR)
- 12/15 Benzinga | Powell Max Stock Plunges After Hours: What's Happening?
- 12/15 Seeking Alpha | Annexon craters 31% after hours amid Phase 3 trial update (ANNX)
- 12/15 TipRanks | Chip Stocks Micron, Broadcom, and AMD Are Rebounding in After-Hours Trading on Monday, December 14. Here’s Why
- 12/15 Kalkine | Did Oracle (NYSE:ORCL) Shares Lift After Hours Following a 38% Revenue Surge?
- 12/15 Benzinga | Datadog Shares Rise 1.02% After Hours - Datadog (NASDAQ:DDOG)
- 12/15 TipRanks | Why Cloudflare Stock Surged After Hours on Monday

### 引け後・時間外の動き（日本語）
検索語: `時間外 決算 株`
- 12/15 Yahoo!ファイナンス | デイブ＆バスターズ、決算受け時間外で１９％高＝米国株個別(株探ニュース)
- 12/15 日本経済新聞 | ブロードコムなど半導体株上値重い、米時間外取引で オラクル決算で買い
- 12/15 株探 | ダウ先物、ナスダック１００とも上昇 オラクル決算で懸念が幾分緩む 米ＰＰＩはまちまち＝米国株
- 12/15 Yahoo!ファイナンス | オラクル、決算受け時間外で５％高＝米国株個別(株探ニュース)
- 12/15 Moomoo | オラクル、決算受け時間外で５％高＝米国株個別
- 12/15 Investing.com - FX | 株式市場 | ファイナンス | 金融ニュース | ノードソン、第4四半期決算がアナリスト予想を上回り時間外取引で株価上昇
- 12/15 조선일보 | オラクル「サプライズ決算」…クラウド売上高1年で2倍
- 12/15 Yahoo!ファイナンス | 今晩のＮＹ株の読み筋＝オラクル好決算も利上げ警戒続き上値の重い展開か(ウエルスアドバイザー)

### 買収・合併（英語）
検索語: `acquisition OR acquire OR merger OR takeover chip OR semiconductor OR AI OR optical`
- 12/15 Reuters | EXCLUSIVE: Nscale explored Ionic Digital merger in recent days as financial pressures mounted, sources say
- 12/15 PYMNTS.com | US Money Transmitter Licenses Become FinTech Acquisition Targets
- 12/15 Data Centre Solutions | Renesas to acquire Sharp's Kameyama Plant for ¥85 billion to boost power chip output
- 12/15 KED Global | AP Systems to acquire Samsung chip supplier Wooik with S.Korean buyout firm for $97 mn
- 12/15 OrangeSlices AI | Beyond the Elevator: What’s Next for VA Acquisition?
- 12/15 The Times | Britain’s AI start-up Nscale ends US reverse takeover talks
- 12/15 Qualcomm | Qualcomm Completes aiMotive Acquisition, Building on Snapdragon Ride's Comprehensive ADAS and Automated Driving Portfolio
- 12/15 THE ELEC, Korea Electronics Industry Media | Innotech to Acquire Aura Precision for 8 Billion Won

## 2. 保有・候補・時間外で大きく動いた銘柄（2026-12-09〜2026-12-15 の見出し）

### SNDK（Sandisk Corporation、保有、AIサーバー・ストレージ・メモリ・端末、前日比 -4.6%、1週 -8.2%、時間外 -0.6%）

#### Googleニュース
検索語: `Sandisk stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/9 Benzinga | Why Is Sandisk Stock Falling Wednesday?
- 12/10 The Motley Fool | Why Sandisk Stock Just Dropped
- 12/14 Investing.com | Why is SanDisk stock surging today?

#### Yahooファイナンス
検索語: `SNDK`
- 12/15 24/7 Wall St. | A 65-Year-Old Who Bought 1,000 Western Digital Shares at $172 Just Watched the Stock Rise 4%. Here’s How Much His Gain Has Grown
- 12/15 24/7 Wall St. | Micron Just Unlocked a $35 Billion Buyback Days Before December 17 Earnings
- 12/15 Barrons.com | Why It’s a Big Day for Anthropic Stock—and the AI Trade

### AMD（Advanced Micro Devices, Inc.、保有、半導体、前日比 +1.8%、1週 -0.8%、時間外 +0.3%）

#### Googleニュース
検索語: `Advanced Micro Devices stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/9 Investing.com | Why is Advanced Micro Devices stock rallying today?
- 12/12 Nasdaq | Why AMD Could Be a Top AI Stock for 2027
- 12/13 CNN | AMD Stock Quote Price and Forecast
- 12/15 Yahoo Finance | Advanced Micro Devices (AMD): Why BofA Kept Its Buy After a Cut

#### Yahooファイナンス
検索語: `AMD`
- 12/15 24/7 Wall St. | AMD Is Up 97% This Year but Has Tumbled 21% in the Past Month. Can AMD Stock Climb to $500 Before the End of 2027?
- 12/15 24/7 Wall St. | Intel Stock Could Have a Second Chance at Becoming a Wall Street Favorite
- 12/15 24/7 Wall St. | Trump Makes His Case for Selling AI Chips to China

### DELL（Dell Technologies Inc.、候補、AIサーバー・ストレージ・メモリ・端末、前日比 -0.1%、1週 -12.8%、時間外 -0.0%）

#### Googleニュース
検索語: `Dell stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/11 Benzinga | Why Is Dell Technologies Stock Falling Friday?
- 12/11 Investing.com | Why is Dell Technologies stock sliding today?
- 12/11 Barron's | The 2 Threats That Are Dragging Dell Stock Down
- 12/12 Beinsure | Dell stock falls 9% as Nvidia shifts to AI server leasing

#### Yahooファイナンス
検索語: `DELL`
- 12/15 24/7 Wall St. | Prediction: Dell Stock Could Be Entering a More Profitable Phase of Its Business Cycle
- 12/15 Barrons.com | Oracle, Nvidia, Anthropic, Cloudflare, Pfizer, Grail, and More Stocks That Explain Today’s Market
- 12/15 Barrons.com | Ted Cruz Wants Trump to Divest Government Stakes in Private Companies. Here’s Where He’d Put the Money.

## 3. 引けまでに大きく下げた銘柄（2026-12-09〜2026-12-15 の見出し）

### CRM（Salesforce, Inc.、AIソフト・セキュリティ・ITサービス、前日比 -2.1%、1週 -12.1%、時間外 -0.8%）

#### Googleニュース
検索語: `Salesforce stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/9 Moomoo | Dow Drops 511 Points On Losses For Shares Of Microsoft, Salesforce
- 12/11 Yahoo Finance | Why Salesforce, Inc. (CRM) Could Be One of the Best AI Stocks to Buy After the Selloff
- 12/11 Yahoo Finance | Salesforce Is Now the Cheapest Stock in Its Peer Group After a 21% Sell-Off
- 12/12 24/7 Wall St. | Oil Sinks and Exxon Mobil Falls 5%. A 68-Year-Old Who Bought 2,000 Shares the Day the Dow Replaced It With Salesforce Lost $17,000 and Is Still Up $225,000

#### Yahooファイナンス
検索語: `CRM`
- 12/15 GuruFocus.com | HubSpot Makes Radical AI Move as Growth Concerns Mount
- 12/15 Investing.com | Can U.S. software stocks shake off AI volatility for a steadier 2027?
- 12/15 Investing.com | What are AI’s top 11 stock picks across every U.S. sector for 2027?

### NOW（ServiceNow, Inc.、AIソフト・セキュリティ・ITサービス、前日比 -0.9%、1週 -10.3%、時間外 -0.0%）

#### Googleニュース
検索語: `ServiceNow stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/9 Benzinga | ServiceNow Stock Slides Into Oversold Territory: What's Going On?
- 12/9 Nasdaq | ServiceNow (NOW) Stock Dips While Market Gains: Key Facts
- 12/14 Yahoo Finance | What Just Happened To NOW Stock?
- 12/14 Trefis | Is It Too Early To Buy ServiceNow Stock?

#### Yahooファイナンス
検索語: `NOW`
- 12/14 Insider Monkey | ServiceNow (NOW) is One of the Notable Losers This Year Across the Large-Cap Space
- 12/15 24/7 Wall St. | Salesforce Has 41 Buy Ratings and Only One Sell. Is the Selloff Overdone?
- 12/15 GlobeNewswire | AI-Enabled Managed Service Desk Market Forecast to Grow from $8.17 Billion (2027) to $18.62 Billion by 2032, Profiling ServiceNow, Microsoft, Freshworks & 26 Other Key Players

### ADBE（Adobe Inc.、AIソフト・セキュリティ・ITサービス、前日比 -3.3%、1週 -10.2%、時間外 +0.5%）

#### Googleニュース
検索語: `Adobe stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/9 Benzinga | Adobe Stock Drops Despite Q4 Earnings, Revenue Beats
- 12/9 SiliconANGLE | Adobe’s stock tumbles on rising concerns it’ll become the first victim of the ‘SaaSpocalypse’
- 12/10 Yahoo Finance | Adobe stock sinks as 2027 revenue forecast disappoints
- 12/10 MarketWatch | Is AI finally catching up to Photoshop? Adobe’s weak 2027 revenue outlook sends the stock lower.

#### Yahooファイナンス
検索語: `ADBE`
- 12/14 24/7 Wall St. | Salesforce Is Now the Cheapest Stock in Its Peer Group. Is It Time to Buy?
- 12/14 Business Wire | Stensul Advances Email Governance With Final Proofing and QA Audit Trails
- 12/14 MarketBeat | 2 Cybersecurity Stocks to Buy and 1 AI Software Stock to Avoid as Chip Stocks Slide

### HPQ（HP Inc.、AIサーバー・ストレージ・メモリ・端末、前日比 -0.7%、1週 -11.5%、時間外 -1.1%）

#### Googleニュース
検索語: `HP stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/11 Yahoo Finance | Is HP Stock Outperforming the Nasdaq?
- 12/14 Investing.com | HP stock falls as JPMorgan warns of tougher PC, print markets
- 12/14 TradingView | HP stock falls as JPMorgan downgrade flags tougher outlook for 2027
- 12/14 Barron's | HP Stock’s Run as an Anti-AI Safe Haven Is Fading Fast

#### Yahooファイナンス
検索語: `HPQ`
- 12/11 Yahoo Finance | Soaring prices of smartphones, laptops, and game consoles hit holiday shoppers' wallets thanks to AI

### HPE（Hewlett Packard Enterprise Company、AIサーバー・ストレージ・メモリ・端末、前日比 +2.9%、1週 -9.3%、時間外 -0.0%）

#### Googleニュース
検索語: `Hewlett Packard Enterprise stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/10 Yahoo Finance | HPE Plunges 36% From Its 52-Week High: Hold or Fold the Stock?
- 12/11 24/7 Wall St. | Super Micro Is Down 22% in a Month as Dell Sinks 8% Today and AI Server Stocks Reel From NVIDIA's Testimony and a Taiwan Export Probe
- 12/14 www.marketscreener.com | Hewlett Packard Enterprise Insider Sold Shares Worth $614,126, According to a Recent SEC Filing

#### Yahooファイナンス
検索語: `HPE`
- 12/15 24/7 Wall St. | 6 HPE Executives Just Sold $21.5 Million of Stock
- 12/15 Business Wire | IQM Selected to Lead GBP 14 Million Quantum Computing Consortium as Part of UK Government’s ProQure Program, Announces Plans to Open a New R&D Hub in Edinburgh to Support the Project
- 12/15 InvestorsHub | IQM Quantum Computers Secures £14 Million UK Quantum Computing Contract and Plans Edinburgh R&D Hub

## 4. 引けまでに大きく上げた銘柄（2026-12-09〜2026-12-15 の見出し）

### ORCL（Oracle Corporation、AIプラットフォーム・クラウド、前日比 +9.9%、1週 +11.5%、時間外 -0.6%）

#### Googleニュース
検索語: `Oracle stock (falls OR drops OR slides OR plunges OR sinks OR tumbles OR jumps OR soars OR why)`
- 12/14 Yahoo Finance | Why Oracle Stock Is Up Today
- 12/15 Investor's Business Daily | Oracle Stock Rallies As Tech Giant's Revenue Jumps 38%

#### Yahooファイナンス
検索語: `ORCL`
- 12/15 Barrons.com | What Will the AI Trade Look Like in 2027? Oracle Offers Clues
- 12/15 Investor's Business Daily | Dow Jones Futures: Dow, Nvidia Hit New Lows; Anthropic, SpaceX, Cloudflare Rise
- 12/15 MT Newswires | US Equity Markets End Lower Amid Broad Declines Led by Interest-Rate Sensitive Sectors
