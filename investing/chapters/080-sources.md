# 來源、版本、模型邊界與跨課閱讀

查核當日資料，保留經典理論與最新制度的差別。

## 正式來源與原創內容

本課以Investor.gov、FINRA、TWSE、MIT OCW及CFA Institute正式資料核對定義和風險。經典理論不是2026新發現；CFA已發布2027題綱供範圍比對，本課非官方考試教材，文字、圖與算例皆原創，不複製受限教材。
## 查核與環境

查核日期2026-12-03。選讀程式採當日確認的最新穩定Python3.15.2，只用標準函式庫；核心閱讀不需程式。市場制度、產品、費用及稅依地區、身分與適用日期核對，本課沒有把教學費率冒充法定標準。
## 已做與未做分開

已執行18個計算入口、52項測試、三規則四路徑24期的PortfolioBench，並提供10CSV及來源和輸出雜湊。未實作市場樣本外回測、高維最佳化、完整稅務、衍生品保證金、每日避險、真實成交及GIPS驗證；不能用概念介紹代替實作驗收。
## 下一步的獨立課程

資金與生活責任可讀[個人理財](../personal-finance/index.html)，企業資料可讀[會計與報表](../accounting/index.html)，風險估計可讀[應用統計](../applied-statistics/index.html)，時間資料可讀[時間序列](../time-series/index.html)。公司理財、固定收益、金融計量及量化回測是清單中的未來規劃，不提供失效閱讀入口。[完整來源表](study/sources.md)保存查核與範圍。

## 圖解與實作任務

<figure class="iv-figure"><a href="assets/figures/60.svg" target="_blank" rel="noopener" aria-label="放大交付報告要區分證據層次"><img src="assets/figures/60.svg" alt="表格：交付報告要區分證據層次。理論、定義與條件、市場保證；已執行、12組合成帳簿、真實樣本外策略；未實作、稅／交易／高維模型、正式認證或服務" loading="lazy"></a><figcaption>來源查核2026-12-03，Python3.15.2；來源、假設、結果及限制各自可查。</figcaption></figure>

<div class="iv-task"><strong>讀圖任務</strong><p>讀「交付報告要區分證據層次」：逐列辨識假設、定義與限制，說明哪些數字不能直接互換。再回答本單元問題：本課合成PortfolioBench是否等同已完成真實市場樣本外驗證？</p></div>

**練習：**本課合成PortfolioBench是否等同已完成真實市場樣本外驗證？

<details><summary>展開解析</summary>

不是；它驗算明示模型和流程，尚無真實市場策略優勢證據，來源、實作與限制已分開。

</details>

## 來源與使用邊界

[CFA Institute：2027 Level I Topic Outlines](https://www.cfainstitute.org/sites/default/files/2027levelitopicoutline_online.pdf)。2027題綱已發布；僅供範圍比對，本課非官方CFA教材，不複製內容。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定商品推薦或正式稅務計算。閱讀實際產品仍須核對當期公開說明書、交易限制與自身資金責任。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
