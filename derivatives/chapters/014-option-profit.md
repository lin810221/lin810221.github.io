# 權利金、付款與損益平衡

淨損益需要共同日期的全部現金。

## 先理解這個問題

到期付款是契約帶來的收入，淨損益還要扣掉買權的取得成本。若初始權利金用現金支付，為了和到期收入比較，就要明確選擇是否計入放棄的利息或借款利息。畫圖時標明每單位、每口與到期貨幣，才不會把付款曲線誤認為獲利曲線。

## 定義、單位與條件

$$
\Pi_T^{\mathrm{long\ call}}=\max(S_T-K,0)-C_0e^{rT},\qquad S_T^{\mathrm{BE}}=K+C_0e^{rT}
$$

$C_0\ge0$ 是初始權利金，$r$ 為假設同一借貸連續率，$T$ 為年；未含費用、稅與信用。損益平衡式適用買權且到期有正履約付款，並非到期前的平倉價。

## 手算與情境判讀

設履約價100、權利金10、利率3%、一年期，到期成本約10.3045，損益平衡價約110.3045。終價110雖有10付款，含資金成本的淨損益仍約負0.3045。

## 使用邊界與檢查

若採不計融資的市場慣用簡圖，應明寫其口徑，不能和有融資的結果混在同一張表比較。權利金低也不代表風險低，空頭買權損失隨標的上漲可持續增加。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/11.svg" target="_blank" rel="noopener"><img src="assets/figures/11.svg" alt="付款不等於淨利：權利金要計息；履約100、初始權利金10、一年3%；損益平衡約110.3045。" loading="lazy"></a><figcaption>履約100、初始權利金10、一年3%；損益平衡約110.3045。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「付款不等於淨利：權利金要計息」：找出淨利線跨過零的位置。 再回答本單元問題：權利金10、一年3%，終價110能損益平衡嗎？</p></div>

**練習：**權利金10、一年3%，終價110能損益平衡嗎？

<details><summary>展開解析</summary>

在本單元含資金成本的口徑下不能，約虧0.3045；需約110.3045才平衡，費用另計。

</details>

## 來源與適用範圍

[OCC：Characteristics and Risks of Standardized Options](https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document)。2026-12-04核對官網當前列示的June 2024 ODD，未虛構2026新版；美國標準化選擇權制度不能直接套用其他市場。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
