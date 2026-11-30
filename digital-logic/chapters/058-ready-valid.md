# ready與valid把資料有效與使用端能力分開

一次移轉只在同一個有效邊緣兩者皆一時發生。

## 交易條件

每個有效邊緣以邊緣前的訊號判斷：

$$transfer=valid\land ready.$$

來源在有資料時提出valid，使用端在能接收時提出ready。若valid為一而ready為零，來源必須維持該筆資料與valid，直到一次成功移轉；沒有握手不能自行丟棄或換成下一筆。

## 一級彈性緩衝

本課單槽緩衝在槽內無有效資料，或這拍原資料會被接走時，才可接受新資料：

$$in\_ready=\overline{out\_valid}+out\_ready.$$

因此可在同一邊緣送出舊資料並換入新資料，持續流動時每拍一筆。受阻時則保持輸出。這個組合ready路徑在長鏈可能成為時序瓶頸，進階設計可另用skid buffer或分段控制。

## 不要形成互等死鎖

來源若永遠等ready才提出valid，而使用端也等valid才提出ready，可能誰都不動。協定需要明訂各方責任和允許的組合依賴。隨附案例檢查受阻穩定和同拍替換，不宣稱已實作AXI等完整外部協定。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/35.svg" target="_blank" rel="noopener" aria-label="放大ready與valid把資料有效與使用端能力分開圖解"><img src="assets/figures/35.svg" alt="輸出受阻時，valid與data必須保持；可接收時同拍換入新資料。" loading="lazy"></a><figcaption>ready與valid同為一才移轉。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「ready與valid把資料有效與使用端能力分開」讀圖：找出A被接收的邊緣，以及C受阻時資料必須維持多久。本節再檢查：valid為一、ready連續三拍為零時，來源可以每拍換一筆data嗎？</p></div>

**練習：**valid為一、ready連續三拍為零時，來源可以每拍換一筆data嗎？

<details><summary>展開解析</summary>

不能。原資料與valid須保持直到成功移轉，否則使用端可能讀到未被承諾的另一筆資料。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
