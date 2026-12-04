# 備兌買權的上檔與下檔

權利金收入換來賣出上漲空間的義務。

## 先理解這個問題

備兌買權是持有標的並賣出對應買權。標的上漲時，空頭買權限制額外收益；標的下跌時，權利金只提供有限緩衝，並不形成賣權式的下檔地板。收到權利金是現金流，不能在尚有義務時直接視為完全賺到的利潤。

## 定義、單位與條件

$$
W_T=S_T-\max(S_T-K,0)=\min(S_T,K),\quad \Pi_T=W_T-(S_0-C_0)e^{rT}
$$

$C_0$ 是收到的權利金，假設無股利、同借貸率、持有一單位標的及賣出一單位歐式買權，未含費用。美式股票買權另有提前指派與除息考量。

## 手算與情境判讀

現價100、履約價110、收到5，不計利息：終價130時合併付款只有110，淨賺15；終價60時合併付款60，淨損35。權利金5不能把大跌風險變成固定收益。

## 使用邊界與檢查

實物交割需確認可交付標的、數量與限制。若為了賣權利金加大標的部位，整體風險可能反而提高；績效應比較同資金與同市場曝險的替代方案。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/14.svg" target="_blank" rel="noopener"><img src="assets/figures/14.svg" alt="備兌買權限制上檔，沒有下檔地板；標的一單位，空履約110買權；權利金另列，非保本。" loading="lazy"></a><figcaption>標的一單位，空履約110買權；權利金另列，非保本。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「備兌買權限制上檔，沒有下檔地板」：比較下跌區兩條線的斜率。 再回答本單元問題：備兌買權能像保護性賣權一樣建立地板嗎？</p></div>

**練習：**備兌買權能像保護性賣權一樣建立地板嗎？

<details><summary>展開解析</summary>

不能。它限制上檔並收取有限權利金，下跌時仍承擔標的損失。

</details>

## 來源與適用範圍

[OCC：Characteristics and Risks of Standardized Options](https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document)。2026-12-04核對官網當前列示的June 2024 ODD，未虛構2026新版；美國標準化選擇權制度不能直接套用其他市場。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
