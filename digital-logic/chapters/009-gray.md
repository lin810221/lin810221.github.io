# Gray碼適合相鄰狀態，不能代替跨域設計

相鄰只變一位有明確前提，任意跳碼與資料一致性仍要驗證。

## 反射Gray碼

對無號二進位整數 $b$，常用編碼為

$$g=b\oplus(b\gg1).$$

這裡右移是邏輯移位，最高端補零；XOR逐位運算。同寬度解碼可從最高位開始，將前面已解出的二進位位元與目前Gray位異或。連續計數時，相鄰兩個Gray碼的Hamming距離是一。

## 三到四的例子

三位二進位由 `011` 變 `100`，有三個位元改變。對應Gray由 `010` 變 `110`，只有最高位改變。若多位訊號的到達時間不一致，後者可降低相鄰轉換時同時出現多位混碼的問題。

## 工程邊界

Gray並不保證任意兩個數只差一位，也不是錯誤更正碼。把Gray指標跨域仍需要同步器、最大位元偏差等實體約束，以及對來源更新速率和取樣行為的推理。多位任意資料不可先改Gray就宣稱一致性成立。非同步FIFO的完整設計留在進階RTL課，但這裡先建立限制。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/06.svg" target="_blank" rel="noopener" aria-label="放大Gray碼適合相鄰狀態，不能代替跨域設計圖解"><img src="assets/figures/06.svg" alt="二進位與Gray的八個相鄰碼，標出跨邊界時的位元變化。" loading="lazy"></a><figcaption>Gray碼在相鄰碼字只改一位。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「Gray碼適合相鄰狀態，不能代替跨域設計」讀圖：比較二進位三到四與Gray相鄰切換，說明哪些風險仍存在。本節再檢查：Gray碼由一跳到六，還能保證只有一位改變嗎？</p></div>

**練習：**Gray碼由一跳到六，還能保證只有一位改變嗎？

<details><summary>展開解析</summary>

不能。相鄰一位是針對指定Gray序列的相鄰編碼；任意跳碼不享有相同保證。

</details>

## 選讀：參考模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py gray`。這是獨立Python參考模型；真正HDL模擬用 `verify_hdl.py`，兩者在[LogicBench驗證](#078-run-logicbench)逐拍對照。核心讀圖與習題不要求寫程式。

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
