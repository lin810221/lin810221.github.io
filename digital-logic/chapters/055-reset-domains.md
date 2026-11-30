# 多時脈系統的重設解除也需要協調

每個時脈域恢復正常的時間可能不同，介面不能忽略中間狀態。

## 每域管理解除

共用重設來源不代表各個時脈域會在同一邊緣解除。不同時脈可能正在停止、分頻或尚未鎖定，因此常需要各域自己的同步解除架構。非同步assert的即時性和同步release的可控性是不同設計目標，仍須依器件和系統需求評估。

## 介面何時可用

若一個域已開始送valid，另一個域仍在重設，交易可能被丟棄；若FIFO指標兩側重設策略不一致，也可能把舊資料或錯誤佔用量當成有效。需要明確規定雙方ready、初始化完成或清空握手後才能啟動傳輸，不能只在模擬第一拍把所有reset一起拉低。

## 脈衝與狀態

重設可清控制器、valid和計數，但外部請求是否需要保留或重送，是更上層協定。復位期間的輸出、退出復位後第一筆可接受資料、再次重設正在運算的專題時如何處理，都應納入測試情境。

## 本課的明確範圍

LogicBench採單時脈同步重設，測試每筆交易前都有重設邊緣。它驗證該規格，不宣稱已完成多域reset網路或非同步FIFO啟動驗收。跨域章的作用是建立設計問題與選擇依據，讓後續RTL工程能把責任寫完整。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/33.svg" target="_blank" rel="noopener" aria-label="放大多時脈系統的重設解除也需要協調圖解"><img src="assets/figures/33.svg" alt="機械輸入先同步，再要求連續穩定，最後形成單一事件脈衝。" loading="lazy"></a><figcaption>同步、去彈跳與邊緣偵測各解不同問題。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「多時脈系統的重設解除也需要協調」讀圖：為每一步指出輸入、保存的狀態與解決的問題。本節再檢查：兩個時脈域共用一條reset來源，能保證它們同時恢復接收交易嗎？</p></div>

**練習：**兩個時脈域共用一條reset來源，能保證它們同時恢復接收交易嗎？

<details><summary>展開解析</summary>

不能。各域時脈和解除採樣不同，需明確的初始化完成與介面啟動合約。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://docs.altera.com/r/docs/683082/25.1/quartus-prime-pro-edition-user-guide/metastability-analysis-in-the-quartus-prime-software?contentId=3CBUkHSAI_WP06VDKqCqNQ)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
