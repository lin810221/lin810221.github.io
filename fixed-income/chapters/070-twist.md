# 曲線扭轉：總duration看不到的部分

比較相同初始資金下，不同期限現金的反應。

## 明示五節點變化

本課用一年至五年的連續零息曲線，扭轉情境依次下降100、下降50、不變、上升50、上升100基點。它讓短長端朝不同方向移動，不是把整條曲線只加一個平均率。
## 曝險位置

一年與五年零息可配負債的現值和總一階期間，但中段付款不同。即使平行DV01接近零，扭轉仍會留下資產減負債的變化。這正是KDV01向量比單一duration更具體的用途。
## 一階與精確

先以各節點金額風險乘所定基點變化作近似，再直接改曲線逐筆折現。不同節點同時變動有交叉及高階項，本課不把平行凸性直接套到扭轉，二階平行情境欄在此明示不適用。
## 如何解讀案例

上斜曲線下期間配對策略，扭轉剩餘約負1.040344，雖初始資產與負債期間相同。現金配對則在所有已定曲線情境內保持零剩餘。這只比較原創固定責任及無成本信用條件，不能轉稱某配置在真實市場永遠最好。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/53.svg" target="_blank" rel="noopener" aria-label="放大扭轉不能用平均率替代"><img src="assets/figures/53.svg" alt="扭轉不能用平均率替代。扭轉需逐節點重建與重估；不把平行凸性直接套入非平行。" loading="lazy"></a><figcaption>扭轉需逐節點重建與重估；不把平行凸性直接套入非平行。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「扭轉不能用平均率替代」：指出總DV01相同為何仍可能損益不同。再回答本單元問題：初始期間相同，為何扭轉情境還可出現負剩餘？</p></div>

**練習：**初始期間相同，為何扭轉情境還可出現負剩餘？

<details><summary>展開解析</summary>

因不同期限現金及節點曝險未配對，單一平行導數不涵蓋扭轉。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py scenario`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
