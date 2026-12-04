# Macaulay存續期間

它是現值權重的付款時間，不是到期日的別名。

## 現值加權時間

正固定現金 $CF_i$在 $t_i$年支付，按同頻率YTM得到現值 $PV_i$，全價 $P=\sum_iPV_i>0$，Macaulay期間為：

$$D_M=\frac{\sum_i t_iPV_i}{P}.$$

五年零息只有末期付款，因此期間五年。附息債有較早付款，在同樣正現金和價格條件下，現值加權時間一般早於到期；不能只看票息頻率或名義年期。
## 權重如何變

利率、票息、到期及本金攤還改變各期現值權重。兩張同到期債的期間不一定相同；高票息通常增加較早現金權重，但比較要固定其他條件，不能把一般方向當成所有複雜工具的定律。
## 與持有期風險

期間可協助理解價格風險和再投資風險的對照；特定假設下，持有期接近期間可對小幅利率變動提供局部抵銷。不是持有五年就保證任何五年期債無風險，更不涵蓋信用、流動性和不確定責任。
## 使用前先標口徑

本節用YTM現值權重，與後面連續零息曲線的平行敏感度不是無說明同一數字。選讀程式可算規則固定息票，沒有含贖回及提前還款的路徑模型。報告應同時列年期、期間種類、幣別和付款範圍。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/16.svg" target="_blank" rel="noopener" aria-label="放大年期、Macaulay及修正期間"><img src="assets/figures/16.svg" alt="年期、Macaulay及修正期間。年YTM5%；Macaulay與modified對應不同解釋及參數。" loading="lazy"></a><figcaption>年YTM5%；Macaulay與modified對應不同解釋及參數。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「年期、Macaulay及修正期間」：指出五年零息修正期間為何不是5。再回答本單元問題：五年零息的Macaulay期間為何？</p></div>

**練習：**五年零息的Macaulay期間為何？

<details><summary>展開解析</summary>

五年；這不代表它在到期前沒有價格風險。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py duration`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
