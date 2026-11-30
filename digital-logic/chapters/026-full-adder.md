# 半加器與全加器要保留兩種權重

和位與進位位分開，才能組成正確的多位算術。

## 一位加法

半加器處理A與B；全加器再接受前一位進位Cin。其定義為

$$S=A\oplus B\oplus C_{in},\qquad C_{out}=AB+AC_{in}+BC_{in}.$$

用整數權重檢查：

$$A+B+C_{in}=S+2C_{out},\qquad A,B,C_{in}\in\{0,1\}.$$

當三個輸入全為一，結果是二進位十一，和位一、進位一。這裡權重檢查式中的加法是整數加法；第一個邏輯式中的加號是OR，記號語境不能混淆。

## 由兩個半加器構成

第一個半加器求A與B的部分和及進位；第二個將部分和與Cin相加，兩個進位再OR。它提供可理解的建構方式，但綜合器可能採不同的等價閘網路，不能據此假定實體總延遲一定是某個固定閘數乘常數。

## 自我驗證

一位全加器只有八種輸入，應全部列出，再檢查每列權重守恆。接成四位後還要驗證進位的方向、最高位是否被保留，以及有號溢位是否用不同旗標表示。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/16.svg" target="_blank" rel="noopener" aria-label="放大半加器與全加器要保留兩種權重圖解"><img src="assets/figures/16.svg" alt="兩個半加器加OR形成全加器，sum與carry是不同權重。" loading="lazy"></a><figcaption>全加器把三個一位輸入壓成和與進位。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「半加器與全加器要保留兩種權重」讀圖：用三個輸入全為一的情況驗證權重守恆。本節再檢查：A、B與Cin皆為一時，為何Sum和Carry都必須為一？</p></div>

**練習：**A、B與Cin皆為一時，為何Sum和Carry都必須為一？

<details><summary>展開解析</summary>

三個輸入的整數和為三，需 $S+2C_{out}=3$，因此兩者都為一。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
