# De Morgan同時改變運算與反相

由閘網路推泡泡時，每個反相都必須有來源和去向。

## 兩個定理

對二值變數：

$$\overline{AB}=\overline A+\overline B,\qquad \overline{A+B}=\overline A\,\overline B.$$

第一式把NAND改寫成兩個輸入先反相再OR。第二式把NOR改寫成兩個輸入先反相再AND。不能只把符號外形換掉而保留原輸入，否則函數已改變。

## 逐級處理

處理巢狀式時先對最外層反相作變換，再處理內部。兩個連續反相可抵消，但在某條支路抵消不表示其他支路也能刪掉。圖上加反相泡泡時，要同步標示訊號的有效高低，避免低有效控制線被當成一般高有效線。

## 閘的通用性

NAND將兩個輸入相接就能得到反相；由反相和NAND又能組成AND與OR，所以只用NAND也可表達任意有限布林函數。這是功能完備性，不代表所有電路都應只用同一種閘。實體設計仍需比較閘數、延遲、負載和可用元件。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/08.svg" target="_blank" rel="noopener" aria-label="放大De Morgan同時改變運算與反相圖解"><img src="assets/figures/08.svg" alt="NAND等價於兩輸入分別反相後接OR。" loading="lazy"></a><figcaption>De Morgan把反相沿網路推移。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「De Morgan同時改變運算與反相」讀圖：用真值表驗證等價，追每個反相泡泡的位置。本節再檢查：NAND的兩個輸入接同一個A，輸出是什麼？如何用布林式證明？</p></div>

**練習：**NAND的兩個輸入接同一個A，輸出是什麼？如何用布林式證明？

<details><summary>展開解析</summary>

輸出為 $\overline{AA}=\overline A$，因此同一個NAND可作反相器。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
