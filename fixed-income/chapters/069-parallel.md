# 平行衝擊：一階、二階與精確重估

壓力幅度越大，越需要直接重算現金現值。

## 連續曲線的二階

固定現金、連續零息全曲線平移 $\Delta z$，價格 $P$、期間 $D_z$和連續凸性 $C_z$給：

$$\Delta P\approx-PD_z\Delta z+\frac12PC_z(\Delta z)^2.$$

五年零息在原曲線價格100，率升1%，精確新價約95.12294；一階95，二階95.125，仍有高階誤差。這個100是所定初始價值，不是任意原始面額。
## 較大的移動

小幅中央差分有局部解釋，100或300基點壓力可能讓近似誤差顯著。正固定現金的凸性常修正一階過度悲觀的方向，但不能因此把二階當精確結果；含權與信用現金又需另一層重估。
## 資產減負債

資產與負債都會隨利率改價，應比較剩餘而不是只看資產漲跌。初始期間配對可減少平行一階變動，有限平移仍可能產生凸性殘差。負債若不確定或幣別不同，需另建模型。
## 案例規則

BondBench上下100基點，保留精確剩餘、節點一階及平行二階。沒有經過持有時間，不能再加一年的票息稱總報酬。這是檢查近似和配置機制的情境，不是利率預測或投資保證。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/52.svg" target="_blank" rel="noopener" aria-label="放大連續平移：一階與二階的誤差"><img src="assets/figures/52.svg" alt="連續平移：一階與二階的誤差。初始價格100而非任意面額；二階仍非精確重估。" loading="lazy"></a><figcaption>初始價格100而非任意面額；二階仍非精確重估。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「連續平移：一階與二階的誤差」：找出上100基點的三種價格。再回答本單元問題：五年零息初始價100、連續率上升1%，精確新價約多少？</p></div>

**練習：**五年零息初始價100、連續率上升1%，精確新價約多少？

<details><summary>展開解析</summary>

95.12294，一階95、二階95.125；仍需標明不同近似。

</details>

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
