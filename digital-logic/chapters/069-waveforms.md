# VCD與CSV要對齊到同一個有效邊緣

先讀控制與狀態，再解讀中間資料，避免只盯最後結果。

## 兩種觀察資料

VCD保存事件時間、訊號標識、位寬和變值，適合波形工具交叉檢視；CSV可保留每個有效邊緣後的精選欄位，適合逐拍對比。它們是同一次事件模擬的不同觀察形式，既不是示波器量測，也不自動含器件的完整傳播延遲。

## 看一筆交易

先找reset邊緣，再找輸入valid與ready同時有效的邊緣，確認X、Y被載入。接著逐拍看RUN中的比較與減法，最後看HOLD結果是否維持直到out_ready。若只看結尾GCD正確，可能漏掉資料曾在valid受阻時跳動的介面錯誤。

## 格式與取樣

十六進位和有號十進位是顯示方式，先核對位寬和型別。CSV中的edge是測試定義的邊緣索引，不必直接等於奈秒；VCD的timescale才定義事件時間單位。本課明寫CSV為邊緣後，不能拿它與另一份邊緣前表格不加對齊就逐列比較。

## 真實記錄

LogicBench的六組CSV軌跡確實由Icarus產生，逐拍和Python參考模型比對。瀏覽器可重播這些已記錄資料；修改其他參考模型滑桿不會在瀏覽器執行Icarus，兩種來源在介面分開標示。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/42.svg" target="_blank" rel="noopener" aria-label="放大VCD與CSV要對齊到同一個有效邊緣圖解"><img src="assets/figures/42.svg" alt="時脈、輸入、狀態和輸出共同定位錯誤，時脈刻度與取樣點需一致。" loading="lazy"></a><figcaption>波形記錄的是模擬事件時間。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「VCD與CSV要對齊到同一個有效邊緣」讀圖：先找失敗邊緣，再回查前一拍狀態與控制，而不是只看最後結果。本節再檢查：CSV中的edge為三，能直接判定事件發生在三奈秒嗎？</p></div>

**練習：**CSV中的edge為三，能直接判定事件發生在三奈秒嗎？

<details><summary>展開解析</summary>

不能。edge是有效邊緣索引，實際時間取決於testbench時脈與VCD timescale。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://steveicarus.github.io/iverilog/usage/getting_started.html)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
