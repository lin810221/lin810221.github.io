# 把clock-to-Q、組合延遲與skew放進同一條時間線

本課明定正skew為擷取時脈比發射時脈晚到。

## 假設與符號

同一同步時脈，週期T，$s=t_{capture}-t_{launch}$，不確定量U取非負。最大與最小clock-to-Q分別為 $t_{cq,max}$、$t_{cq,min}$，組合路徑延遲同樣分max與min。本課為易讀，以同一個U演示兩種保守餘裕；真實STA可有不同設定。

$$Slack_{setup}=T+s-t_{cq,max}-t_{comb,max}-t_{setup}-U.$$

$$Slack_{hold}=t_{cq,min}+t_{comb,min}-t_{hold}-s-U.$$

正skew讓下一個擷取邊緣更晚，有助setup；卻也讓同拍hold窗口更晚，對hold不利。

## 手算例子

取T十奈秒、最大cq一、最大組合六、setup一、正skew零點二、U零點一，setup餘裕二點一奈秒。最小cq零點三、最小組合零點四、hold零點五時，hold餘裕負零點一奈秒。兩式單位全部是時間，不能和頻率直接相加。

## 使用限制

這是單一路徑的教學式，沒有自動含多時脈關係、不同PVT角、時脈路徑相關性或IO約束。實體分析需要完整時脈和技術庫資料，不能拿這兩個滑桿算例取代整顆設計的STA。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/26.svg" target="_blank" rel="noopener" aria-label="放大把clock-to-Q、組合延遲與skew放進同一條時間線圖解"><img src="assets/figures/26.svg" alt="發射暫存器經組合邏輯到擷取暫存器，時脈到達差另行計算。" loading="lazy"></a><figcaption>最長路徑檢查setup，最短路徑檢查hold。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「把clock-to-Q、組合延遲與skew放進同一條時間線」讀圖：把clock-to-Q、組合延遲、setup與hold放到正確的路徑式。本節再檢查：固定其他條件，正skew增加一奈秒，兩種slack各改變多少？</p></div>

**練習：**固定其他條件，正skew增加一奈秒，兩種slack各改變多少？

<details><summary>展開解析</summary>

setup增加一奈秒，hold減少一奈秒；此結論依本課capture減launch的符號定義。

</details>

## 選讀：參考模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py timing`。這是獨立Python參考模型；真正HDL模擬用 `verify_hdl.py`，兩者在[LogicBench驗證](#078-run-logicbench)逐拍對照。核心讀圖與習題不要求寫程式。

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
