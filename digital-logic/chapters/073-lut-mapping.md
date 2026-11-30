# LUT與FF讓同一邏輯映射成不同實體資源

了解映射原理，才能正確閱讀資源數和工具報告。

## LUT的真值容量

k輸入LUT可由輸入選出一個配置位來實現任意k變數二值函數，其真值表需要

$$N_{config}=2^k$$

個配置位。三輸入LUT有八列，不表示每拍都要寫入八筆資料；配置通常在裝置設定時建立，運作中輸入只是選取對應輸出。

## FF與記憶分工

LUT本身描述組合函數，FF提供明確的取樣與狀態邊界。某些平台可讓LUT支援特殊記憶或移位用途，但具體功能不是所有FPGA共同保證。大型乘法或RAM也可能映射到專用DSP或記憶資源，不能只把每個算符都折成一般LUT數估計。

## 與ASIC比較

標準元件ASIC以技術庫內的閘、FF與巨集映射，成本和配線結構不同。代數最短式在LUT架構未必最省資源，在ASIC也可能受負載和閘型影響。要談面積或頻率，需指定平台、約束與工具版本。

## 本課交付

本課確實執行Icarus功能事件模擬，LUT圖是映射原理；沒有FPGA開發板與佈局繞線驗收。未來平台課再接腳位、時脈、燒錄與實體除錯，這裡不以示意流程冒充已接板測試。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/45.svg" target="_blank" rel="noopener" aria-label="放大LUT與FF讓同一邏輯映射成不同實體資源圖解"><img src="assets/figures/45.svg" alt="三輸入LUT由八個配置位定義函數，FF另提供記憶與時序邊界。" loading="lazy"></a><figcaption>LUT可以實作小型真值表。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「LUT與FF讓同一邏輯映射成不同實體資源」讀圖：由真值表填配置位，再說明為何LUT後仍需要FF。本節再檢查：三輸入LUT需要多少個真值配置位？這代表它自動具有三拍記憶嗎？</p></div>

**練習：**三輸入LUT需要多少個真值配置位？這代表它自動具有三拍記憶嗎？

<details><summary>展開解析</summary>

需八個配置位；不代表資料有三拍記憶，組合LUT與狀態FF是不同資源。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
