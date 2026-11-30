# 窄脈衝可能被目的時脈完全錯過

同步level與保留每一個事件，是不同的傳遞合約。

## 兩級FF不會延長未看見的脈衝

若脈衝高電位完全位於兩個目的採樣邊緣之間，第一級可能一直取到零。再多一級也不能把根本沒取到的事件救回來。脈衝寬度、目的週期、相位以及setup／hold邊界都會影響至少能否看見一次。

## 常見選擇

可以在來源端展寬並限制事件速率；也可每次事件翻轉一個toggle位，目的端同步後用前後值差異偵測；若每件事件都必須可靠接收，應考慮請求／回覆握手。toggle若在目的看見前翻轉兩次，仍會抵消，因此它也需要速率或回覆合約。

## 將吞吐寫入需求

來源事件最快多久一個？目的可能停鐘嗎？允許合併事件還是必須逐一計數？這些條件決定展寬或toggle是否足夠。多個事件不能只因線上有一個位元就默認「一定不丟」。

## 本課互動的範圍

脈衝實驗用理想目的採樣點展示相位造成的漏看，不模擬亞穩態，也不提供器件級MTBF。它回答的是資訊有沒有被取樣到，和前節的類比解析風險應分開理解。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/32.svg" target="_blank" rel="noopener" aria-label="放大窄脈衝可能被目的時脈完全錯過圖解"><img src="assets/figures/32.svg" alt="來源脈衝高電位只出現在兩個目的取樣邊緣之間，目的端可能一直讀零。" loading="lazy"></a><figcaption>窄脈衝可能完全落在取樣間隙。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「窄脈衝可能被目的時脈完全錯過」讀圖：找出目的端的有效取樣邊緣，判斷事件是否至少被看見一次。本節再檢查：來源toggle在目的同步器看見前翻轉兩次，目的一定能辨識兩個事件嗎？</p></div>

**練習：**來源toggle在目的同步器看見前翻轉兩次，目的一定能辨識兩個事件嗎？

<details><summary>展開解析</summary>

不一定。兩次翻轉可能回到原值，因此仍需事件速率限制或握手，不能當成無限速事件通道。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://docs.altera.com/r/docs/683082/25.1/quartus-prime-pro-edition-user-guide/metastability-analysis-in-the-quartus-prime-software?contentId=3CBUkHSAI_WP06VDKqCqNQ)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
