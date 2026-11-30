# XOR、XNOR與通用閘的不同角色

奇偶、相等與功能完備是三個不同問題。

## XOR與XNOR

XNOR是XOR的反相，兩個單一位元相同時為一：

$$A\odot B=\overline{A\oplus B},\qquad E=\bigwedge_{i=0}^{n-1}\overline{a_i\oplus b_i}.$$

第二式把每一位的相等條件以AND合起來，得到兩個向量的相等比較。若改成OR，只要某一位相同就通過，並不等於整個向量相同。

## XOR鏈與同位

多個位元XOR等於一的個數之奇偶，適合生成同位位元。XOR對交換和結合次序不敏感，但實體串接長鏈可能增加邏輯深度；樹狀結合在某些實作可縮短最長路徑，仍需看實際映射。

## 為何只用XOR不夠

XOR、常數和反相只能生成有限的仿射布林形式，無法單獨表達任意AND函數；NAND或NOR才具有通用閘的功能完備性。選擇組合元件時應從所需函數和技術庫出發，不因XOR能做一位加法，就誤以為它已足以建構所有運算。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/08.svg" target="_blank" rel="noopener" aria-label="放大XOR、XNOR與通用閘的不同角色圖解"><img src="assets/figures/08.svg" alt="NAND等價於兩輸入分別反相後接OR。" loading="lazy"></a><figcaption>De Morgan把反相沿網路推移。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「XOR、XNOR與通用閘的不同角色」讀圖：用真值表驗證等價，追每個反相泡泡的位置。本節再檢查：兩個四位向量各位XNOR後，應用AND還是OR才能判斷整體相等？</p></div>

**練習：**兩個四位向量各位XNOR後，應用AND還是OR才能判斷整體相等？

<details><summary>展開解析</summary>

用AND，要求每一位都相等。OR只表示至少有一位相同。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
