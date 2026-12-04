# 以DV01配對一個風險方向

算出避險數量，還要補資金與殘差。

## 單工具局部避險

待避部位金額敏感度 $d_P$，每單位工具同定義敏感度 $d_H\ne0$，有符號數量為：

$$q_H=-\frac{d_P}{d_H}.$$

長債DV01為1500，每口工具75，需負20口，即依本課正長倉慣例做空20。這只是該風險方向的一階數量，不是最適策略或完整損益保證。
## 單位與方向

先核對幣別、每口或每面額倍率、變的是YTM還是基準曲線。付固定交換與長債風險符號不同；有些系統報價格導數而非正損失尺度，需轉換後再配對。分母為零時不能除，工具不適合避該方向。
## 近似殘差

曲線扭轉、凸性、信用、基差、現金變動及CTD改變都會留下損益。時間過去後風險也變，需按事前規則複查，而不是事後只挑有利日期重算。
## 資金與實作

短現券可能需借券和融資，期貨需保證金，交換需契約及擔保。計算器只算數量，不假裝免費取得工具或忽略初始交易款。完整案例改用同預算的正資產配置比較，避免未自籌的避險部位混入績效。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/43.svg" target="_blank" rel="noopener" aria-label="放大DV01避險只是局部方向"><img src="assets/figures/43.svg" alt="DV01避險只是局部方向。負數代表本課方向下短工具；還需資金、基差、節點及凸性。" loading="lazy"></a><figcaption>負數代表本課方向下短工具；還需資金、基差、節點及凸性。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「DV01避險只是局部方向」：找出1500對應負20，列出剩餘風險。再回答本單元問題：DV01為1500、每口工具75，局部避險有符號數量？</p></div>

**練習：**DV01為1500、每口工具75，局部避險有符號數量？

<details><summary>展開解析</summary>

負20口；仍需單位、方向、基差、資金及非平行風險檢查。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py hedge`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
