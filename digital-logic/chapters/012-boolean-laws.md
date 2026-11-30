# 布林代數化簡要保持全部真值

變少的式子只有在與原規格等價時才是改善。

## 幾個常用律

吸收律與分配律可把重複項去除：

$$A+AB=A,\qquad A(B+C)=AB+AC,\qquad A+A=A,\qquad AA=A.$$

布林OR中的重複一不會累加成二，因此不能照一般整數代數解讀係數。互補滿足 $A+\overline A=1$ 和 $A\overline A=0$；這是二值集合上的關係。

## 用逐列驗證補推導

例如 $A+\overline AB=A+B$。若A是一，兩邊都是一；若A是零，兩邊都等於B。這種對某變數分情況的證明，能避免只依圖形印象刪項。對三個輸入的小函數，完整八列窮舉也很容易執行。

## 化簡的工程目標

較少積項、較少literal、較淺邏輯層或較低扇出，是不同成本函數。代數上最短不保證映射到指定LUT或標準元件後最快。更不能因代數等價就推論暫態波形完全相同；不同路徑延遲仍可能產生危障。先證明功能，再比較時序與資源。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/07.svg" target="_blank" rel="noopener" aria-label="放大布林代數化簡要保持全部真值圖解"><img src="assets/figures/07.svg" alt="AND、OR、XOR三個雙輸入閘及真值表。" loading="lazy"></a><figcaption>基本邏輯閘有符號也有真值。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「布林代數化簡要保持全部真值」讀圖：由每一列輸入追輸出，並區分位元運算與邏輯判斷。本節再檢查：把A加AB化成A，能直接證明兩份實體電路的所有暫態都一樣嗎？</p></div>

**練習：**把A加AB化成A，能直接證明兩份實體電路的所有暫態都一樣嗎？

<details><summary>展開解析</summary>

不能。它證明穩定二值輸入下的布林函數等價，實體暫態還受路徑、元件與延遲影響。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
