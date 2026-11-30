# setup與hold分別限制最晚到達和最早改變

同一個擷取邊緣前後都要有穩定空間，並非只有資料越快越好。

## 擷取窗口

setup要求資料在擷取邊緣之前已穩定足夠時間；hold要求邊緣之後仍維持足夠時間。它們是元件的電氣時間需求，會受指定條件影響。用離散DFF模型說「在正緣讀D」，不表示可以忽略這段穩定窗口。

## 最長與最短

發射FF輸出經clock-to-Q與組合路徑到擷取FF。最長延遲可能讓新資料趕不上下一個邊緣，造成setup風險；最短延遲則可能讓同一拍的新資料太早抵達，破壞hold。加快所有路徑並不一定同時改善兩者。

## 違反不是確定的數位規則

違反窗口後可能讀舊值、新值，或進入亞穩態，不能保證某個固定結果。一般零延遲RTL不會自然模擬這個類比過程，測試沒有出現X也不表示硬體安全。若要判斷時間合格，需要相應延遲模型、約束與工具分析；本課圖例只先建立時間方向。

## 先畫邊緣再代式

把發射邊緣、此次擷取邊緣與下一次擷取邊緣分開畫。setup通常看下一個擷取邊緣，hold看同一拍的邊緣。許多正負號錯誤來自把兩個問題畫在同一條未標號的直線上。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/25.svg" target="_blank" rel="noopener" aria-label="放大setup與hold分別限制最晚到達和最早改變圖解"><img src="assets/figures/25.svg" alt="擷取前後的資料穩定窗口，正反器輸出還有clock-to-Q延遲。" loading="lazy"></a><figcaption>setup與hold包住同一個擷取邊緣。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「setup與hold分別限制最晚到達和最早改變」讀圖：指出最晚到達與最早改變各由哪一個窗口限制。本節再檢查：某條資料路徑變得更快，能保證setup與hold同時改善嗎？</p></div>

**練習：**某條資料路徑變得更快，能保證setup與hold同時改善嗎？

<details><summary>展開解析</summary>

不能。較短最大延遲有助setup，但最短延遲若變短，可能壓縮hold餘裕。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
