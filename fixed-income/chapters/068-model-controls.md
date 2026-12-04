# 模型控制與獨立驗證

算術正確、口徑相容和用途適合都要過關。

## 三層檢查

第一層看公式、符號和數值是否正確，第二層看利率、現金、日數和曲線口徑是否相容，第三層看是否適用該產品與用途。模型能輸出小數不代表三層都已驗證，綠色測試亦不補足缺少契約。
## 獨立對照

價格可對封閉式零息或平價特例，解析風險可對中央差分，bootstrap可重估來源，現金配對可逐期核對。這些比把同一程式邏輯再抄一遍更能發現錯誤。多個前端面板亦和Python獨立計算對照。
## 邊界與失效

分母為零、超出曲線、非正價格、非法年分數或不合回收條件時需清楚拒絕。不能將NaN、無限大、空白或任意零作正常結果；近似與精確重估差異要留下，而非在報告前刪除。
## 使用紀錄

記驗證日、版本、範圍及未實作項目，變更後同步教材和下載包。這門課已測規則現金、明示曲線及原創情境，沒有正式機構模型核准、交易連線或所有利率產品引擎。讀者能知道工具能做什麼，也是模型品質的一部分。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/51.svg" target="_blank" rel="noopener" aria-label="放大模型驗證分三層"><img src="assets/figures/51.svg" alt="模型驗證分三層。已執行測試、模型假設和未完成項目分開記錄。" loading="lazy"></a><figcaption>已執行測試、模型假設和未完成項目分開記錄。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「模型驗證分三層」：說明雜湊完整為何不等於原數據正確。再回答本單元問題：驗算風險導數時，為何加入中央差分對照？</p></div>

**練習：**驗算風險導數時，為何加入中央差分對照？

<details><summary>展開解析</summary>

提供不同計算路徑，比只複製相同解析公式更能抓出實作錯誤。

</details>

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
