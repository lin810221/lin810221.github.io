# 展期、提前解約與再定價

展期通常包含關閉舊約與開新約兩件事。

## 先理解這個問題

收款延期時，把遠期交割日往後移並不會抹掉舊約損益。銀行可能用交易組合完成，但分析時仍應辨認舊約以當前可成交價格關閉、相關現金何時支付，再按新的遠期價格建立新約。只保留舊鎖價容易隱藏補款或融資。

## 定義、單位與條件

$$
V_{\mathrm{close,short}}=H(K-F_{\mathrm{ask,new}})D_D(\tau)
$$

$H\ge0$ 是外幣本金，$K$ 舊約價格，$F_{\mathrm{ask,new}}>0$ 是同到期日用來反向買回外幣的可成交遠期賣價；$D_D>0$ 為一致本幣折現因子。此式是簡化可複製平倉價，不含另外信用、解約費與法律條款。

## 手算與情境判讀

舊約賣 $100$ 外幣、鎖 $30$，同到期新遠期賣價 $33$，若折現因子 $0.98$，平倉價約 $-294$ 本幣。再開晚一季的新約可能初始近零市值，但舊約這筆支付不會憑空消失。

## 使用邊界與檢查

實務可能將舊損益嵌入新價格或另行融資，需拆回經濟成本與付款時間。保持單位、名目本金與舊新日期清楚；重新避險須檢查延期後應收是否仍可信。

## 圖解與讀圖任務

<figure class="fx-figure"><a href="assets/figures/18.svg" target="_blank" rel="noopener"><img src="assets/figures/18.svg" alt="實物、差額與展期的資金不同；差額式依報價、名目與結算幣別而異，不是所有NDF的通則。" loading="lazy"></a><figcaption>差額式依報價、名目與結算幣別而異，不是所有NDF的通則。</figcaption></figure>

<div class="fx-task"><strong>讀圖任務</strong><p>讀圖「實物、差額與展期的資金不同」：列出實物交割與現金差額，指出舊約不能消失。 再回答本單元問題：銀行提供看似沿用舊價格的展期，應追問什麼？</p></div>

**練習：**銀行提供看似沿用舊價格的展期，應追問什麼？

<details><summary>展開解析</summary>

追問舊約市值如何結清、是否嵌入融資或新鎖價、何時付款、費用與額度如何變動，不能只看新確認書的一個價格。

</details>

## 來源與適用範圍

[BIS：Basic mechanics of FX swaps and cross-currency basis swaps](https://www.bis.org/publications/basic-mechanics-fx-swaps-and-cross-currency-basis-swaps)。2008機制說明，非新版契約規範；浮動基準、日數、折現、抵押與基差符號須依實際條款。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
