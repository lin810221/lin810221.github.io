# ValuationBench資料字典

金額皆相容的任意教學貨幣單位，股份採相容單位，沒有真實公司。所有率在CSV為小數；年份1至5均期末，期初是估值日。

|檔案|列數|內容|
|---|---:|---|
|forecast.csv|45|三家公司三情境五年損益、資產負債、現金及FCF|
|valuation.csv|9|WACC、成長、利潤、終值假設、DCF、EP與股權橋接|
|terminal.csv|9|下一年NOPAT、再投資、FCFF及期末營運終值|
|sensitivity.csv|25|製造基準的成本與成長網格，維持終值再投資|
|project.csv|3|期初負100、兩年末各60與10%折現|
|wacc.csv|9|固定Ke10%、Kd5%、稅20%，僅權重算術，非最適槓桿|
|beta.csv|9|無槓桿beta0.8、稅20%、不同市場D/E的受限簡例|
|reverse.csv|5|目標為期末終值，非今天EV或股權市值|
|multiples.csv|3|同指標100、8/10/12倍的原創可比算例|
|checks.csv|45|資產、現金、FCFF資本與FCFE實際稅盾殘差|

`ar`應收、`inventory`存貨、`ap`應付；NWC為三者按營運定義相減，投入資本為NWC加淨PPE。`roic_beginning`採期初投入資本，非平均分母。`current_tax`按稅前利益下限零，`operating_tax`按EBIT下限零。`new_borrowing`是未驗證無上限年末補款，`actual_interest_shield`是兩稅差額。`claim_gap`保留負橋接缺口，`per_share`非負股權下才定義。終值比率限正EV。

摘要包含來源雜湊、規則及限制；manifest列10CSV和摘要的原始SHA256。終值利潤率可能不同於第5年，需額外證據和過渡說明，不能把指定值當成自然恢復事實。
