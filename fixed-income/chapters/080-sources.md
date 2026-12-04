# 正式來源、版本與跨課路線

保留查核日期，區分原理、實作與未來規劃。

## 正式來源的分工

TreasuryDirect核對現金、報價和TIPS，ECB與Federal Reserve協助理解估計曲線，New York Fed提供SOFR及複利方法，CME提供期貨和轉換因子概念。CFA Institute公開2026參考頁補曲線風險、CDS和MBS，本課不是其官方認證教材。
## 地區及查核

查核日2026-12-04；台灣制度以櫃買中心與個別正式文件為準。櫃買介紹全文開啟受限，僅以可見官方搜尋摘要定位應計和外幣條款，沒有宣稱完成所有交割或稅務核對。原創數值不冒充當期行情、官方利率或歷史樣本。
## 已執行實作

Python3.15.2為查核時最新穩定版且已實際執行，僅標準函式庫。66項測試、20入口、三曲線三策略四變化，10CSV及原始雜湊；網頁所有圖解和輸入可離線使用。完整限制與來源位於 `study/sources.md`及程式驗證說明。
## 跨課與未來

已完成的[投資學](../investing/index.html)、[公司理財](../corporate-finance/index.html)、[會計學](../accounting/index.html)、[應用統計](../applied-statistics/index.html)分別補配置、企業融資、報表及不確定性。完整利率模型、信用模型與衍生品定價是可另規劃方向，並非假裝本站已有獨立課程；本課必要定義與練習仍完整保留。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/60.svg" target="_blank" rel="noopener" aria-label="放大跨課閱讀各有決策對象"><img src="assets/figures/60.svg" alt="跨課閱讀各有決策對象。已完成課程有實際入口；完整信用及利率模型另列未來可規劃方向。" loading="lazy"></a><figcaption>已完成課程有實際入口；完整信用及利率模型另列未來可規劃方向。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「跨課閱讀各有決策對象」：說明本課如何補足既有債券概論。再回答本單元問題：本課提到完整信用模型，是否表示已另有完成的獨立課？</p></div>

**練習：**本課提到完整信用模型，是否表示已另有完成的獨立課？

<details><summary>展開解析</summary>

不是。它明示為可規劃方向；已完成跨課才附現有入口。

</details>

## 來源與使用邊界

[Python：Official Downloads](https://www.python.org/downloads/)。2026-12-04查核最新穩定版3.15.2，選讀程式採標準函式庫並實際執行。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
