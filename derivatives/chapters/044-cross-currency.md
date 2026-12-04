# 跨幣別交換、匯率與結算風險

兩種幣別的現金不能未換算就相加。

## 先理解這個問題

跨幣別交換通常涉及不同幣別的利息，且可能交換或重設本金。估值需先在各幣別用相容曲線計現值，再轉到共同計價幣別；資金基差、擔保條件和本金交割方式都可能重要。即使淨市場價值很小，兩腿不同時交付仍會產生結算風險。

## 定義、單位與條件

$$
V_d=\operatorname{PV}_d(\mathrm{domestic\ receipts})-S^{d/f}\operatorname{PV}_f(\mathrm{foreign\ payments})
$$

$S^{d/f}>0$ 表本幣每外幣，兩個現值須依契約包含本金與利息；本式為已相容估得的兩腿價值轉換，不提供任意曲線都正確的校準方法。收付方向反轉則整體反號。

## 手算與情境判讀

若本幣收款腿現值1000，外幣付款腿現值30，匯率每外幣30本幣，淨值100。匯率改31而其餘暫固定，淨值變70，顯示即使利率不動仍有匯率曝險。

## 使用邊界與檢查

本課不把未擔保曲線、擔保曲線與外幣資金互相替代，也不提供實際結算或法律意見。交割對付可降低部分本金結算風險，卻不能據此消除市場、流動性或對手風險。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/33.svg" target="_blank" rel="noopener"><img src="assets/figures/33.svg" alt="Caplet付款和跨幣別估值分工；100名目、半年、履約4%；利率可負，本圖不提供今日選擇權價。" loading="lazy"></a><figcaption>100名目、半年、履約4%；利率可負，本圖不提供今日選擇權價。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「Caplet付款和跨幣別估值分工」：先定位付款時點，後選定價模型。 再回答本單元問題：外幣腿現值30可以直接從本幣1000扣30嗎？</p></div>

**練習：**外幣腿現值30可以直接從本幣1000扣30嗎？

<details><summary>展開解析</summary>

不可以。先按一致報價方向換成本幣，再處理契約本金、擔保與資金基差。

</details>

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
