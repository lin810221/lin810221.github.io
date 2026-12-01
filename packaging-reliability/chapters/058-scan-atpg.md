# Scan、ATPG與Shift／Capture

把內部狀態變得可達，讓故障能被有目的地激活與觀察。

## Scan如何改變可測試性

Scan結構在測試模式下將部分暫存器串成鏈，透過shift載入狀態，在capture階段觀察邏輯反應，再shift讀回。ATPG依故障模型和設計限制產生向量。Scan不必覆蓋所有類比、時脈或非同步行為，測試模式也可能與功能模式有不同功率和切換條件。

最簡化、單鏈、無壓縮且忽略重疊時，時間尺度可寫：

$$
t_{shift}\approx\frac{N_{patterns}N_{bits}}{f_{shift}}.
$$

假設100個pattern、每次shift一千位元、shift頻率每秒一千萬次，尺度約0.01秒；真實還有capture、初始化、壓縮、資料傳輸和等待，不能用這個式子代替實際測試時間。

## 檢查向量與實機條件一致

設計約束、未知值、遮罩、時脈、供電與reset會影響向量可用性；壓縮可降低資料量，但可能改變診斷可觀察性。高切換測試也可能引起供電或熱問題，導致與功能使用不同的失敗，需要明確判定是否屬真實缺陷或測試條件問題。

本課只解釋scan與故障模型，不假裝已對某晶片執行ATPG。若讀到供應商coverage報告，應追問設計版本、模型、排除、測試模式及實機驗證狀態。

## 圖解練習與解析

<figure class="pk-figure"><a href="assets/figures/43.svg" target="_blank" rel="noopener" aria-label="放大Scan把內部狀態轉成可控制與可觀察的路徑"><img src="assets/figures/43.svg" alt="串列scan狀態進入組合邏輯後擷取，再由scan輸出觀察。" loading="lazy"></a><figcaption>Scan coverage對應指定故障模型，不能代表所有物理缺陷或類比行為。</figcaption></figure>

<div class="pk-task"><strong>讀圖任務</strong><p>「Scan、ATPG與Shift／Capture」：分辨shift、capture與功能模式，指出測試模式的額外限制。再用本節條件回答：Scan shift時間估計很短，就能把它當整個ATE測試時間嗎？</p></div>

**練習：**Scan shift時間估計很短，就能把它當整個ATE測試時間嗎？

<details><summary>展開解析</summary>

不能。還有capture、初始化、供電與溫度等待、資料傳輸、其他測項和機械index。

</details>

## 來源與適用範圍

[官方原理、平台或分析方法](https://www.uciexpress.org/_files/ugd/0c1418_970201e6ba294a0fa690ae864082fc46.pdf)。查核2026-12-01；出版、規範修訂與當日查核分開記錄於[來源與驗證](#088-sources)。剖面非比例，未標為實測的數值皆是教學假設。
