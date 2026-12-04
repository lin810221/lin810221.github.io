# 凸性與二階價格修正

價格曲線不是直線，大幅變動需檢查近似誤差。

## 定義與規則債公式

對全價 $P>0$及同口徑YTM $y$，凸性是 $P$的二階導數除價格。規則每年 $m$次、固定現金 $CF_i$於 $t_i$年支付：

$$C_y=\frac1P\sum_i\frac{t_i(t_i+1/m)CF_i}{(1+y/m)^{mt_i+2}}.$$

五年零息、年複利5%，凸性約27.2109年平方。這個數字依利率口徑而變，不是幣值，也不是下一年一定賺的百分比。
## 二階近似

同一固定現金及小幅YTM變化下：

$$\frac{\Delta P}{P}\approx-D_{\mathrm{mod}}\Delta y+\frac12C_y(\Delta y)^2.$$

若期間5、凸性30、率升1個百分點，一階負5%，二階加0.15個百分點，合計約負4.85%。仍有高階誤差，不能將這個近似當精確價格。
## 正凸性與選擇權

一般正固定現金債對YTM有正凸性；可贖回或提前還款可能改變現金，不能直接套同一結論。利率下降時被贖回，可能限制價格上行，需用有效風險及合適路徑模型。
## 驗算策略

比較多種幅度下的精確重估、一階及二階結果。程式另以中央差分核對二階導數，沒有把相同實作重寫一次當唯一測試。不同曲線扭轉還需節點及交叉風險，而不是只加一個凸性數字就處理完。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/18.svg" target="_blank" rel="noopener" aria-label="放大一階、二階與精確價格"><img src="assets/figures/18.svg" alt="一階、二階與精確價格。固定現金五年4%年付；二階仍有高階誤差，不含選擇權。" loading="lazy"></a><figcaption>固定現金五年4%年付；二階仍有高階誤差，不含選擇權。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「一階、二階與精確價格」：比較離5%較遠時的近似誤差。再回答本單元問題：期間5、凸性30，率升1個百分點，二階價格近似？</p></div>

**練習：**期間5、凸性30，率升1個百分點，二階價格近似？

<details><summary>展開解析</summary>

約負4.85%；相對一階負5%有凸性修正，仍不是精確重估。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py duration`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
