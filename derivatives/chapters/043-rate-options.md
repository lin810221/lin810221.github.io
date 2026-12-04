# Cap、floor與swaption的權利結構

先辨識參考利率與行使後取得什麼。

## 先理解這個問題

Cap由多個caplet組成，限制浮動利率上升的付款；floor則保護利率下跌。Swaption給持有人在行使時進入或按規則現金結算交換的權利，並非普通股票買權。利率可能為負，直接以未平移的對數常態模型套入負遠期會遇到定義問題。

## 定義、單位與條件

$$
X_i^{\mathrm{caplet}}=N\alpha_i\max(L_i-K,0),\quad X_i^{\mathrm{floorlet}}=N\alpha_i\max(K-L_i,0)
$$

$N\ge0$、$\alpha_i>0$，$L_i$ 是該期契約利率，可依模型及市場條件為負；$K$ 是利率履約價。此處僅定義付款，今天價值另需重設與付款時點、分布及折現。

## 手算與情境判讀

名目100、半年、履約4%、期初重設5%，期末caplet付0.5，floorlet付0。付款0.5不能直接宣稱caplet今天值0.5，因為未來利率是否為5%尚有不確定性。

## 使用邊界與檢查

Black或Bachelier定價需要不同分布、波動單位及年金因子，不能混用。本課教結構、風險與模型選擇邊界，選讀程式不含校準後的利率選擇權或swaption報價引擎。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/33.svg" target="_blank" rel="noopener"><img src="assets/figures/33.svg" alt="Caplet付款和跨幣別估值分工；100名目、半年、履約4%；利率可負，本圖不提供今日選擇權價。" loading="lazy"></a><figcaption>100名目、半年、履約4%；利率可負，本圖不提供今日選擇權價。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「Caplet付款和跨幣別估值分工」：先定位付款時點，後選定價模型。 再回答本單元問題：Caplet到期付款式能取代今日定價嗎？</p></div>

**練習：**Caplet到期付款式能取代今日定價嗎？

<details><summary>展開解析</summary>

不能。它只告訴利率確定後的付款，今日定價還需分布、重設付款時間、折現與相容的模型。

</details>

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
