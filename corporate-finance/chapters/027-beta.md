# 去槓桿、再槓桿與業務可比

先分離融資影響，再討論目標資本結構。

## 簡化Hamada關係

$$\beta_U=\frac{\beta_L}{1+(1-\tau)D/E},\qquad \beta_L=\beta_U[1+(1-\tau)D/E].$$

此簡式假設債務beta近零及相應稅盾、融資條件，$D/E\ge0$且權益市值正。槓桿beta1.2、$D/E=0.5$、稅20%，去槓桿約0.8571；改目標$D/E=1$，再槓桿約1.5429。不是所有企業與稅務制度都能無條件照套。
## 比較公司先查業務

產業名稱相同不代表產品、固定成本、客戶與地區風險相同。通常先檢查樣本、處理融資，再用合理統計摘要，不能只挑支持想要率的公司。極端負權益或危機樣本需另處理，不能用分母負號算出看似安全beta。
## 目標與目前

估值假設的目標市場槓桿未必等於目前帳面負債比。目標應有資金政策、可比或可持續能力支持，而非拿低成本債無限降低折現率。再槓桿改變股東風險，也可能連動債務成本。
## 模型限制

債務本身有顯著風險、稅盾不確定或槓桿快速變動時，簡式可能不合適。保留原始及調整後資料，並對不同假設做敏感度。程式驗算此明示關係，不提供一般有風險債務beta及所有資本結構的完整解。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/21.svg" target="_blank" rel="noopener" aria-label="放大票息、利差與邊際成本"><img src="assets/figures/21.svg" alt="票息、利差與邊際成本。成本估計核對估值日、期間、幣別、信用及費用。" loading="lazy"></a><figcaption>成本估計核對估值日、期間、幣別、信用及費用。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「票息、利差與邊際成本」：說明為何歷史票息不是當期WACC輸入的充分依據。再回答本單元問題：beta1.2、$D/E=0.5$、稅20%，再改$D/E=1$後約多少？</p></div>

**練習：**beta1.2、$D/E=0.5$、稅20%，再改$D/E=1$後約多少？

<details><summary>展開解析</summary>

先去槓桿約0.8571，再槓桿約1.5429，前提包含簡化債務beta及稅盾條件。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py beta`。只驗算明示假設，不連企業帳務、不把虛構預測當正式估值報告。

## 來源與使用邊界

[CFA Institute：Cost of Capital, Advanced Topics](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/cost-capital-advanced-topics)。正式2026參考頁；本課非官方CFA教材，必要報酬仍依估值日及個體假設。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
