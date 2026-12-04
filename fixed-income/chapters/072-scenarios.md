# 情境不是機率分布

有很多結果，也不能自動宣稱信心水準。

## 有條件的比較

平移、扭轉、利差和資金情境是為了問「如果如此會怎樣」。除非另有統計及經濟校準，不能把四個情境各給25%就當真實機率，也不能將最壞一列稱為某信心水準VaR。
## 有依據的加權

若同一估值日及範圍的損失 $L_s$、機率 $p_s\geq0$確有依據且總和1，期望損失才是：

$$\mathbb E[L]=\sum_sp_sL_s.$$

損失10、負5，機率40%、60%，期望1。負損失代表該情境獲利，不能刪掉以符合期待；期望也不是每次都實現1。
## 敏感度與不確定性

固定其他條件改單一輸入，是局部敏感度。真實風險可能聯動，分布、樣本與制度改變也重要。精確小數和熱圖不提升輸入可信度，應優先研究影響大而證據弱的假設。
## 本課實作範圍

完整案例只並列三條曲線和四個明示變化，未估市場機率、歷史PCA、VaR或蒙地卡羅分布。報告保留條件，不把合成樣本當觀測證據。若要擴充統計風險，先完成資料、時間邊界與校準，再接適合的模型。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/54.svg" target="_blank" rel="noopener" aria-label="放大聯合壓力要同時看價格和現金"><img src="assets/figures/54.svg" alt="聯合壓力要同時看價格和現金。情境未校準機率，不當成VaR、ES或真實信用資金壓力系統。" loading="lazy"></a><figcaption>情境未校準機率，不當成VaR、ES或真實信用資金壓力系統。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「聯合壓力要同時看價格和現金」：指出三十六組曲線情境沒有涵蓋哪幾列。再回答本單元問題：四個壓力情境能直接各給25%當市場機率嗎？</p></div>

**練習：**四個壓力情境能直接各給25%當市場機率嗎？

<details><summary>展開解析</summary>

不能，除非有額外支持；本課不宣稱情境機率已校準。

</details>

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
