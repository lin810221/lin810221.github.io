# 解碼器把索引展成one-hot

解碼器的每一條輸出代表一個索引相等條件。

## 由最小項構成

二到四解碼器的兩個輸入為A1、A0，啟用位為E：

$$Y_0=E\overline{A_1}\overline{A_0},\quad Y_1=E\overline{A_1}A_0,\quad Y_2=EA_1\overline{A_0},\quad Y_3=EA_1A_0.$$

啟用時恰有一路為一；關閉時全部為零。若採低有效輸出，真值和啟用條件要重新標示，不能只沿用高有效的one-hot讀法。

## 用途與大小

解碼器可用於選暫存器、產生寫入使能，或將小型函數的最小項輸出再OR起來。輸入位數增加時輸出數指數成長，因此很寬的地址通常使用階層解碼，而非直接展成一張無限大的表。高扇出和電氣驅動仍是另一層問題。

## 解碼不等於保證無毛刺

地址由多位同時改變，實體到達時間可能不同，輸出會出現暫態多選或短暫關閉。若下游是寫入控制，必須搭配正確時脈和穩定時序；不能因穩定表中只有一路為一，就把解碼輸出直接當安全時脈。規格應說明什麼時候允許使用解碼結果。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/14.svg" target="_blank" rel="noopener" aria-label="放大解碼器把索引展成one-hot圖解"><img src="assets/figures/14.svg" alt="二到四解碼輸出one-hot，四輸入優先編碼需同時給出valid。" loading="lazy"></a><figcaption>解碼與優先編碼的方向不同。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「解碼器把索引展成one-hot」讀圖：比較一對多與多對一，說明沒有valid會出現哪種歧義。本節再檢查：解碼器啟用但地址變動時，能否由穩定one-hot表推論整個切換期間都只有一路有效？</p></div>

**練習：**解碼器啟用但地址變動時，能否由穩定one-hot表推論整個切換期間都只有一路有效？

<details><summary>展開解析</summary>

不能。地址位與內部路徑有不同延遲，切換期間可能有毛刺，使用時機仍要管理。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
