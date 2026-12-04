# 關鍵利率與節點DV01

總期間相同，曲線風險位置仍可能不同。

## 單節點變動

只把第 $k$個連續零息節點上下移 $h=10^{-4}$，按原內插規則重建因子，得到 $P_{k,-},P_{k,+}$：

$$KDV01_k=\frac{P_{k,-}-P_{k,+}}2.$$

本課對應標準化關鍵期間為 $KRD_k=KDV01_k/(P_0h)$，要求 $P_0>0$。若節點DV01為500、部位100萬，關鍵期間5；這不是說其他節點或信用風險為零。
## 內插決定分配

付款剛好在三年節點的零息，在本課曲線下只對三年節點敏感；付款在兩節點間，曝險按logDF內插分配。不同節點網格與變動形狀可能得到不同KRD，報告要保存定義。
## 從平移到扭轉

對小幅節點變化 $\Delta b_k$基點，金額價格近似：

$$\Delta P\approx-\sum_kKDV01_k\Delta b_k.$$

兩節點金額風險100與200，各升10及降5基點，近似零，但不代表任意情境都零。有限變動、高階交叉項和現金變化仍可能留下殘差。
## 求和限制

本課節點定義對共同平移有相容的一階分解，有限差分求和與平行DV01僅在相應誤差內相符。不能把任何供應商的不同關鍵期間直接相加比較，也不能以總DV01配對就宣稱扭轉已避險。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/20.svg" target="_blank" rel="noopener" aria-label="放大每個節點的金額風險"><img src="assets/figures/20.svg" alt="每個節點的金額風險。上斜原創曲線、五年4%債，單節點上下1基點中央差分。" loading="lazy"></a><figcaption>上斜原創曲線、五年4%債，單節點上下1基點中央差分。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「每個節點的金額風險」：看長端本金如何集中風險。再回答本單元問題：兩節點DV01為100、200，各升10、降5基點，一階價格變動？</p></div>

**練習：**兩節點DV01為100、200，各升10、降5基點，一階價格變動？

<details><summary>展開解析</summary>

近似零；這是特定組合的局部結果，並非總風險消失。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py keyrates`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
