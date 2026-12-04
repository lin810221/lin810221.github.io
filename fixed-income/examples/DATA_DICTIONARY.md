# BondBench資料字典

同一任意教學貨幣單位，年份1至5期末；不是台幣、美元或歐元真實資料。CSV利率通常小數，欄位註明的基點需另轉換；價格及風險依每100面額或策略整體欄位區分。

|檔案|列數|內容|
|---|---:|---|
|curves.csv|15|三條五節點連續零息率與折現因子|
|instruments.csv|15|每曲線五工具的價格、連續期間、凸性及DV01|
|cashflows.csv|45|每曲線三策略五期的資產與負債付款|
|scenarios.csv|36|資產、負債、剩餘、近似與誤差|
|keyrates.csv|45|資產、負債與淨節點DV01|
|bootstrap.csv|15|平價票息、反解因子、來源因子與重估價格|
|forwards.csv|15|各一年區間的單利及連續遠期|
|repo.csv|5|不同haircut的現金、初始自有、利息及償付|
|swaps.csv|9|單曲線年付五年交換，收固定價值|
|credit.csv|9|獨立風險中性零息模型，違約回收延到原到期|

`initial_assets`和`initial_liabilities`按各曲線相等；`surplus`是同日重估資產減負債，並非報酬。`net_dv01`是有限差分平移尺度，期間配對精確控制的是解析一階，因此有限值可能有極小非零。`key_linear_surplus`按各節點一階，`parallel_second_surplus`只對平移給值，扭轉空欄代表不適用，不能當零。`linear_error`保留精確剩餘減一階近似。

`duration_match`只控制現值及平行一階，`cashflow_match`逐期恰等。三曲線三策略四變化沒有機率、成本、融資、信用或選擇權。信用表的`expected_loss_fraction`屬風險中性模型，非實體樣本預測；`approx_cds_spread`僅粗略連續危險率關係，不是完整契約價。
