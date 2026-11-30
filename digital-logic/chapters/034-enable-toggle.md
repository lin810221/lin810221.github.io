# 使能、T與JK可轉成下一狀態函數

先寫明何時保持與何時切換，再選實體儲存元件。

## 帶使能的DFF

若enable為一才接收D，否則保留Q，下一狀態可寫成MUX：

$$Q^{+}=EN\,D+\overline{EN}Q.$$

這是時脈邊緣所採樣的資料選擇，不需要用AND把enable硬接進時脈。實際元件可能有專用enable資源，也可能映射成輸入MUX，應以選定工具與器件結果為準。

## T與JK

T為一時翻轉、為零時保持，因此 $Q^{+}=Q\oplus T$。JK可用下一狀態式

$$Q^{+}=J\overline Q+\overline KQ$$

表達置位、重設、保持與翻轉；J、K同為一時翻轉，不是NOR型SR的禁用組合。這些是不同儲存行為的抽象，不能把相似字母輸入當成同一真值表。

## 優先序

若再加入reset，必須說清楚reset與enable同時有效時誰優先。本課同步reset優先於enable。測試應檢查保持期間資料怎麼變都不更新，以及reset能否在enable為零時仍生效。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/21.svg" target="_blank" rel="noopener" aria-label="放大使能、T與JK可轉成下一狀態函數圖解"><img src="assets/figures/21.svg" alt="帶使能DFF的資料與時脈分開，重設與資料優先序由規格決定。" loading="lazy"></a><figcaption>D正反器只在有效邊緣更新。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「使能、T與JK可轉成下一狀態函數」讀圖：預測同一有效邊緣上reset、enable與D同時改變時的優先序。本節再檢查：帶使能DFF要在enable為一時翻轉，D端可以接什麼？</p></div>

**練習：**帶使能DFF要在enable為一時翻轉，D端可以接什麼？

<details><summary>展開解析</summary>

可接 $\overline Q$；enable為零時保持。也可直接用下一狀態 $Q\oplus EN$ 表達相同翻轉規格。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
