# 最小項、最大項與標準式

固定變數順序，才能讓表格列號和公式的項目一致。

## 由輸出為一的列建構

三變數以ABC為從高到低位。最小項包含每個變數一次，該位為零就取反相，為一就取原變數。列五是 `101`，對應 $A\overline BC$。指定輸出為一的列做OR，得到標準積之和。

$$F(A,B,C)=\sum m(1,3,5,7)=\overline A\,\overline BC+\overline ABC+A\overline BC+ABC=C.$$

求和記號在這裡是最小項集合的慣例，實際運算為布林OR，不是把輸出值做整數相加。

## 由輸出為零的列建構

最大項是一個OR項，只有對應列會得到零；全部零列的最大項再作AND，得到標準和之積。構造最大項時，該列為零的變數取原值、為一的變數取反相，正好和最小項的寫法不同。

## 表達法與最小化分開

標準式容易由表格建立，也方便核對完整規格，但通常不是閘數最少的實作。先把所有必要列寫完整，再用代數或卡諾圖合併；不要在規格還不完整時就任意將不方便的列改成不在乎。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/09.svg" target="_blank" rel="noopener" aria-label="放大最小項、最大項與標準式圖解"><img src="assets/figures/09.svg" alt="三變數奇數最小項對應C為一，四個積項可以合併成C。" loading="lazy"></a><figcaption>由真值表組出積之和。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「最小項、最大項與標準式」讀圖：依固定的ABC位元順序列最小項，再找可消去的變數。本節再檢查：ABC為101的最小項和最大項各是什麼？</p></div>

**練習：**ABC為101的最小項和最大項各是什麼？

<details><summary>展開解析</summary>

最小項為 $A\overline BC$；最大項為 $\overline A+B+\overline C$，它們分別只在該列為一與只在該列為零。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
