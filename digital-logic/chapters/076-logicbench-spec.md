# LogicBench：八位GCD的完整介面規格

先用一張合約決定什麼時候接受資料、什麼時候保持結果。

## 輸入與輸出

輸入a、b各八位無號，valid表示來源資料可用；in_ready只在IDLE為一。輸出result八位，out_valid只在HOLD為一。交易以同一有效邊緣的valid與ready共同成立為準。採單一時脈、同步高有效reset，reset優先。

## 三個控制狀態

IDLE握手時保存a、b到X、Y並進入RUN。RUN處理零、相等或一側減法，完成後寫result並進入HOLD。HOLD保持result與out_valid，直到out_ready接收後回IDLE。這個版本不在接收結果的同一拍接受新輸入，因此存在明確氣泡。

## 邊界

任一輸入為零時結果是另一個值；兩者皆零定義為零。運算期間外部a、b可變，內部仍只能使用已保存資料。結果受阻期間不得提前清valid或覆蓋result。reset會中止目前交易並清除有效狀態，來源是否重送需由上層決定。

## 成果

完整RTL、十二個testbench、參考模型、實際CSV與VCD匯出、來源雜湊與離線說明一併提供。核心閱讀可先不安裝工具；真正重現時明確執行編譯器和vvp，不以瀏覽器參考模型代稱HDL已執行。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/48.svg" target="_blank" rel="noopener" aria-label="放大LogicBench：八位GCD的完整介面規格圖解"><img src="assets/figures/48.svg" alt="輸入只在IDLE可接收，RUN反覆減法，HOLD保存結果等待使用端。" loading="lazy"></a><figcaption>LogicBench的輸入與輸出握手。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「LogicBench：八位GCD的完整介面規格」讀圖：分開計算延遲與交易吞吐，說明來源和使用端各自的責任。本節再檢查：HOLD收到out_ready的那個邊緣，本版本能同時接受新一筆輸入嗎？</p></div>

**練習：**HOLD收到out_ready的那個邊緣，本版本能同時接受新一筆輸入嗎？

<details><summary>展開解析</summary>

不能。本版本in_ready只在IDLE成立；該邊緣先消耗結果回IDLE，下一個可握手邊緣才接受新交易。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
