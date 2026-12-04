# HedgeBench資料字典

同一任意教學貨幣、乘數1，價格與金額非實際台幣或美元；波動及利率採小數年化，時間以年。`step`為月觀察點1至12，不是每日。

|檔案|列數|內容|
|---|---:|---|
|prices.csv|30|五現價、三波動、買權賣權的BSM今日價|
|parity.csv|5|買賣權及平價殘差|
|greeks.csv|5|原始及每百分點、每日敏感度|
|binomial.csv|18|六步數、歐式買權賣權與美式賣權|
|implied.csv|6|已知合成波動產價再反解|
|margin.csv|36|三現金緩衝、12步、獨立假設期貨補款及平倉|
|var_es.csv|12|三損失樣本、四水準、左分位數與部分邊界尾端|
|shocks.csv|15|五價格變動、三波動變動的完整與局部估值|
|ledger.csv|288|24案、每案12筆自籌避險更新|
|results.csv|24|24案的初始、最終、費用、利息及假設借款|

## 關鍵欄位與記帳規格

`spot`、`strike`、`price`是每單位價格，`kind`是call或put，`volatility`、`source_vol`、`recovered_vol`採小數波動。`residual`為平價誤差。`steps`為CRR格點數，`american`為可提前履約旗標；BSM比較值仍是歐式。

Greeks的`delta`、`gamma`、`vega`、`theta`、`rho`為原始導數，`vega_pp`和`rho_pp`乘0.01，`theta_day`除365。壓力表`spot_change`為絕對價格差，`vol_change`為小數差，`exact`為完整買權價變，`approx`只含Delta、Gamma與Vega，未含交叉與高階。

風險表`sample`為合成損失組名，`alpha`為水準，`var`採左分位數，`es`取足最差尾端質量；全部情境獲利時負值保留。

案例`case`唯一識別路徑、政策與費率，`path`是合成路徑，`policy`為unhedged、static_delta或scheduled_delta，`fee_rate`為股票比例成交費。`premium`為收取初始權利金，`initial_delta`為初始股數，`initial_cash`可負並代表假設借款，`initial_wealth`等於負初始費，`initial_fee`計一次。

帳簿`opening_cash`、`opening_shares`、`opening_wealth`為期初；`interest`由期初現金按同率計息，負值為借款成本；`stock_pnl`由期初股數乘現價變動。`option_previous`與`option_mark`是前後買權標記，終點標記為付款；`trade`為期末買賣股數，`fee`為該筆股票交易費，`settlement`僅終點支付買權。

`cash`、`shares`、`liability`是期末現金、股數與尚未結清義務，`wealth`為現金加股票減義務；終點股數及義務都零。`identity_residual`是逐期淨值與會計分解差，不是損益。`final_pnl`為結清現金，`total_fees`含初始與清股，`total_interest`為累計融資或存款利息。`max_assumed_borrowing`與`max_observed_deficit`僅取離散觀察峰值，不代表真實授信或盤中最大值。

獨立保證金表`buffer`為額外現金，`variation`為本期一口多頭結算價差，`cumulative_variation`為累計損益；`requested`是補回假設初始10的要求，`paid`為可用現金實付，`unmet`保留不足。`active`是期末是否仍持有，`closed`表示本步因不足或最後一期關閉。`margin`為期末保證金，平倉釋回現金，`payable_gap`保留負現金應付款；`wealth`等於初始資金加累計變動損益，追繳不是第二次損失。維持7、嚴格低於觸發，費用、利息與衝擊省略。

摘要另記實際Python、來源雜湊、結果與配對Monte Carlo的`price`、`se`、`lower`、`upper`及`pairs`。這些區間只近似抽樣誤差，不是市場信賴或獲利保證。沒有任何真實機率、行情或交易輸入。
