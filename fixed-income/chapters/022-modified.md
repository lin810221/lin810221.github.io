# Modified duration與價格近似

把時間權重轉成對所定殖利率的敏感度。

## 修正存續期間

規則固定息票，名目年YTM為 $y$、每年複利 $m$次，Macaulay期間 $D_M$，則：

$$D_{\mathrm{mod}}=\frac{D_M}{1+y/m}.$$

要求正每期累積因子。五年零息、年付口徑、YTM5%，修正期間約4.7619年，不是五年。不能將半年複利的率無說明代入一年頻率。
## 一階近似

對小幅相同YTM變動 $\Delta y$，且現金固定：

$$\frac{\Delta P}{P}\approx-D_{\mathrm{mod}}\Delta y.$$

修正期間5，利率上升20基點，小數變化0.002，價格約跌1%。這是局部近似，不是任何利率幅度都精確，也不是五年一定回本的陳述。
## 其他條件不變

公式暫不處理信用、選擇權、曲線不平行及現金改變。即使標示同樣五年期間，風險可能集中不同節點。期間較低也不等於總風險較低，高信用或流動性風險仍可能造成大損失。
## 驗證方法

先重算稍高與稍低YTM的價格，再和導數比較。選讀測試以中央差分核對解析DV01，避免只測同一公式的複製。報告同時列近似和精確重估誤差，讓使用者知道何時應改用更完整方法。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/17.svg" target="_blank" rel="noopener" aria-label="放大期間相同，金額風險不同"><img src="assets/figures/17.svg" alt="期間相同，金額風險不同。同幣別與同YTM方向，DV01是金額，不是百分比。" loading="lazy"></a><figcaption>同幣別與同YTM方向，DV01是金額，不是百分比。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「期間相同，金額風險不同」：以修正期間5核對每根柱。再回答本單元問題：修正期間5、YTM上升20基點，一階價格變動約多少？</p></div>

**練習：**修正期間5、YTM上升20基點，一階價格變動約多少？

<details><summary>展開解析</summary>

約跌1%；使用小數0.002且其他條件不變。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py duration`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
