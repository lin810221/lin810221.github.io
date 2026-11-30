# D鎖存器在enable有效期間保持透明

透明是整個電位區間的行為，並非只看一個時脈邊緣。

## 理想行為

用D和enable避免SR同時置位重設的外部組合。理想模型可寫成

$$Q^{+}=\begin{cases}D,&EN=1,\\Q,&EN=0.\end{cases}$$

enable為一時D改變，Q會在實際傳播延遲後跟隨；enable關閉後才保留最後狀態。因而一段高電位期間內可出現多次輸出變化，這和邊緣觸發DFF不同。

## 透明帶來的風險

若多個同相位鎖存器串接，資料可能在同一透明期間穿越多級，不能直接以一級一拍推理。時間借用是專門的時序設計議題，需要明確相位、最小／最大路徑和約束；不是不小心推導出鎖存器後的自動優點。

## HDL為何會意外生成它

若組合程序在某個分支沒有賦值，輸出必須保留舊值才能滿足描述，這就隱含記憶。`always_latch`用於有意設計的電位敏感行為；想要純組合時，應補完整的預設或分支。隨附storage案例刻意把D latch和DFF放一起，檢查關閉保持與邊緣取樣的不同。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/20.svg" target="_blank" rel="noopener" aria-label="放大D鎖存器在enable有效期間保持透明圖解"><img src="assets/figures/20.svg" alt="EN為一時輸出跟隨D，EN為零時保留關閉前的值。" loading="lazy"></a><figcaption>D鎖存器的透明期間。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「D鎖存器在enable有效期間保持透明」讀圖：指出輸出跟隨的區間，解釋為何不能把整個高電位期間當成單一邊緣。本節再檢查：enable為一期間D先零、再一、再零，Q一定只改變一次嗎？</p></div>

**練習：**enable為一期間D先零、再一、再零，Q一定只改變一次嗎？

<details><summary>展開解析</summary>

不一定。D鎖存器在透明期間可跟隨多次變化，之後enable關閉才保留最後狀態。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://steveicarus.github.io/iverilog/usage/getting_started.html)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
