# 利差包含什麼

利差不是只有違約損失，也需要比較基準。

## 基準差額

若企業債與基準的同口徑收益率分別為 $y_c,y_b$，簡化報價差為：

$$s=y_c-y_b.$$

企業債5%、可比基準3%，差200基點。到期、票息、流動性、幣別和日期不同時，這個差額可能混入很多影響，不應直接全部稱違約機率。
## 風險與流動性

利差可含預期損失、承擔不確定性補償、流動性、供需、稅及工具條款。市場壓力時這些可能共同變動。選不同基準，如公債或交換，會改變利差的意義；不能把兩種基準差混為同一信用訊號。
## 利差敏感度

固定基準曲線及現金，只改所定利差時，可定義spread duration或CS01。它與基準利率DV01是不同風險方向；兩者在某些簡化模型數字接近，仍不能因此省略信用或基差風險。
## 比較規則

先把價格、曲線、現金和選擇權配對，再看差額。較高利差可能合理補償較差回收、流動性或贖回權；較低利差也不代表一定高估。課程不提供即時相對價值交易建議，重點是把可觀察價格與待估機制分開。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/24.svg" target="_blank" rel="noopener" aria-label="放大Z-spread與固定承諾現金"><img src="assets/figures/24.svg" alt="Z-spread與固定承諾現金。固定基準曲線及現金；含權工具需行使與波動模型。" loading="lazy"></a><figcaption>固定基準曲線及現金；含權工具需行使與波動模型。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「Z-spread與固定承諾現金」：說明這條線為何不能直接用於MBS的OAS。再回答本單元問題：5%企業債減3%基準，200基點是否全是違約損失？</p></div>

**練習：**5%企業債減3%基準，200基點是否全是違約損失？

<details><summary>展開解析</summary>

不能這樣解讀，還可能含風險補償、流動性及其他差異。

</details>

## 來源與使用邊界

[CFA Institute：Credit Default Swaps](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/credit-default-swaps)。正式2026公開參考頁；只介紹契約及受限信用模型，不宣稱完整CDS報價引擎。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
