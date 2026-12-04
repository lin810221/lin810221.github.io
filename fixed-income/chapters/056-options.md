# Cap、floor與swaption

到期損益和今天的選擇權價格是不同問題。

## 一期caplet現金

若支付日按名目 $N$、年分數 $\alpha$、已重設率 $L$及履約率 $K$給付，簡化caplet到期付款為：

$$Payoff=N\alpha\max(L-K,0).$$

100名目、半年、利率5%、履約4%，到期付款0.5。這還沒扣買入權利金，也沒有折回今天；floorlet則對應利率低於履約率的方向。
## 交換選擇權

Payer swaption讓持有人有權付固定，若行使時市場平價交換率高於履約率，可能有正價值。其給付還受實物或現金結算、年金及曲線影響，不能僅用「利率差乘本金」概括所有契約。
## 價格需要更多輸入

權利金取決於到期、波動、曲線、年金、行使與支付規則。Black或normal模型有不同分布和適用範圍，負利率下也需檢查模型條件。只知道到期損益公式，不能宣稱已算出今天公平權利金。
## 學習界線

本課以圖解和手算介紹工具及非線性，未校準選擇權波動面或建立正式cap與swaption定價器。避險時要把權利金、時間價值、delta及壓力一起看，不能把付費保護當作免費消除所有風險。這是完整領域框架的一部分，已執行功能仍依資料字典列示。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/42.svg" target="_blank" rel="noopener" aria-label="放大CTD、轉換因子與每口風險"><img src="assets/figures/42.svg" alt="CTD、轉換因子與每口風險。假想同倍率且CTD固定；未建真實交割籃子或成交模型。" loading="lazy"></a><figcaption>假想同倍率且CTD固定；未建真實交割籃子或成交模型。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「CTD、轉換因子與每口風險」：指出每100面額和每口不可直接混加。再回答本單元問題：100名目、半年、L5%、K4%，caplet到期付款0.5等於今天價格嗎？</p></div>

**練習：**100名目、半年、L5%、K4%，caplet到期付款0.5等於今天價格嗎？

<details><summary>展開解析</summary>

不等於。今天價格還需機率、波動、折現、契約及權利金模型。

</details>

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
