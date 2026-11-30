# 加減法的Carry、借位與Overflow

分開追無號範圍與有號範圍，避免用一個旗標解釋所有錯誤。

## 加法與有號溢位

兩個 $n$ 位二補數相加，若輸入符號相同、結果符號卻改變，就發生有號溢位。令最高位分別為 $a_s,b_s,y_s$：

$$V_{add}=\overline{a_s\oplus b_s}\land(a_s\oplus y_s),\qquad V_{sub}=(a_s\oplus b_s)\land(a_s\oplus y_s).$$

四位七加一結果 `1000`，Carry為零卻有溢位。無號十五加一結果零，Carry為一，但以二補數解讀是負一加一，沒有有號溢位。

## 減法與借位

以反相第二運算元再加一可用同一加法器完成減法。本課減法Carry定義為「沒有借位」：無號被減數不小於減數時為一。有些CPU旗標定義相反，不能把本課規格搬去所有指令集。

## 其他旗標

Zero檢查截斷後結果是否全零，Negative取結果最高位；它們都不會自動處理Overflow。要實作有號小於，常需結合Negative和Overflow，或直接設計正確的有號比較器。測試應涵蓋最大正值、最小負值、零和跨符號運算。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/05.svg" target="_blank" rel="noopener" aria-label="放大加減法的Carry、借位與Overflow圖解"><img src="assets/figures/05.svg" alt="兩個四位元加法例子，一個有有號溢位但無進位，另一個相反。" loading="lazy"></a><figcaption>進位與有號溢位不能混用。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「加減法的Carry、借位與Overflow」讀圖：把每個運算分別解讀成無號與二補數，確認旗標意義。本節再檢查：四位七加一與十五加一，Carry和Overflow各是多少？</p></div>

**練習：**四位七加一與十五加一，Carry和Overflow各是多少？

<details><summary>展開解析</summary>

七加一是Carry零、Overflow一；十五加一是Carry一、Overflow零。必須先說明無號或二補數解讀。

</details>

## 選讀：參考模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py add`。這是獨立Python參考模型；真正HDL模擬用 `verify_hdl.py`，兩者在[LogicBench驗證](#078-run-logicbench)逐拍對照。核心讀圖與習題不要求寫程式。

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
