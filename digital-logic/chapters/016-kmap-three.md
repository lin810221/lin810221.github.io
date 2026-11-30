# 三變數卡諾圖把可合併項排成相鄰

相鄰是只差一個變數，不能直接使用一般二進位排序。

## Gray排列

以A作列、BC作欄，欄順序為 `00`、`01`、`11`、`10`。首尾欄也相鄰。每一格對應一個最小項，合併包含相鄰格的二次冪大小矩形，保留組內不變的變數。

$$\overline A\,\overline BC+\overline ABC=\overline AC.$$

兩格只差B，B可被消去。若上下兩列的對應四格都可納入，A也可消去，最後只剩C。

## 先看圖上的X

本圖第一列兩格為一、第二列對應兩格為X。若X確實是規格允許的任意輸出，可視需要納入四格形成C；若第二列必須為零，則只能形成含A反相的項。相同圖形操作，因規格前提不同會有不同答案。

## 分組不是貪心塗色

每個必須為一的格至少被覆蓋一次，必須為零的格不能被覆蓋。組可以重疊，且有時要先找只有某一組能覆蓋的必要格。目標是完整覆蓋且滿足所選成本，不是讓畫面每個區域互不重疊。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/10.svg" target="_blank" rel="noopener" aria-label="放大三變數卡諾圖把可合併項排成相鄰圖解"><img src="assets/figures/10.svg" alt="橫向BC用Gray順序，X是規格允許的輸出選擇，非未知電壓。" loading="lazy"></a><figcaption>三變數卡諾圖與不在乎條件。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「三變數卡諾圖把可合併項排成相鄰」讀圖：確認相鄰格只差一個變數，說明使用X前必須先有規格依據。本節再檢查：為何BC欄不能排00、01、10、11，再把相鄰欄直接合併？</p></div>

**練習：**為何BC欄不能排00、01、10、11，再把相鄰欄直接合併？

<details><summary>展開解析</summary>

因為01與10同時改變兩位，並不是可消去一個變數的相鄰最小項；應採Gray順序。

</details>

## 選讀：參考模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py kmap`。這是獨立Python參考模型；真正HDL模擬用 `verify_hdl.py`，兩者在[LogicBench驗證](#078-run-logicbench)逐拍對照。核心讀圖與習題不要求寫程式。

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
