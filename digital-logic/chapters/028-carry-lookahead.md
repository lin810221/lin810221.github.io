# Generate與Propagate把進位相依展開

用布林結構交換面積、扇入與邏輯深度，不能只看式子的字數。

## 明定Propagate的版本

本節取 $g_i=a_ib_i$、$p_i=a_i\oplus b_i$。某些教材使用OR定義propagate，代式前須核對，不能混用。進位可遞迴展開為

$$c_1=g_0+p_0c_0,\qquad c_2=g_1+p_1g_0+p_1p_0c_0.$$

同理可建立群組generate和propagate，再以階層網路組成更寬加法器。這讓某些進位不必逐級等候每一個全加器輸出。

## 代價不是零

直接展開很寬的式子會提高扇入、扇出和連線負擔；實際閘庫也不一定有任意輸入數的AND或OR。前綴加法器以不同樹形在邏輯層、節點數與配線間取捨，不是一份完全沒有成本的代數捷徑。

## 如何公平比較

同一位寬、同一功能、同一輸入輸出負載與約束下，先確認兩份電路完全等價，再看映射後面積和最壞路徑。只比較零延遲RTL模擬的執行秒數沒有意義：那是模擬器工作量，不是實體電路的時脈上限。小型課堂手推可幫助理解結構，不能取代後端驗收。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/17.svg" target="_blank" rel="noopener" aria-label="放大Generate與Propagate把進位相依展開圖解"><img src="assets/figures/17.svg" alt="四個全加器串接進位，低位輸出的carry供下一級使用。" loading="lazy"></a><figcaption>進位漣波形成跨位元相依路徑。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「Generate與Propagate把進位相依展開」讀圖：追最低位進位到最高位的相依，說明超前進位改善什麼與代價。本節再檢查：本課propagate定義為XOR時，g與p能不核對就套用採OR定義教材的所有中間公式嗎？</p></div>

**練習：**本課propagate定義為XOR時，g與p能不核對就套用採OR定義教材的所有中間公式嗎？

<details><summary>展開解析</summary>

不能。須先核對各符號定義與展開式；相同名稱不保證中間式可混用。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
