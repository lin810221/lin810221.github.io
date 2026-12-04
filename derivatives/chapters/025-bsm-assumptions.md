# BSM的市場與價格假設

解析公式是條件模型，不是自然法則。

## 先理解這個問題

Black–Scholes–Merton模型將價格視為連續擴散，並假設可連續調整持倉、借貸與放空。它提供一套能推導、驗證和比較的基準，但真實市場存在跳空、成本、波動微笑及融資限制。先理解假設，才能判斷誤差應來自資料、模型還是執行。

## 定義、單位與條件

$$
dS_t=\mu S_t\,dt+\sigma S_t\,dW_t^{\mathbb P},\qquad dS_t=(r-q)S_t\,dt+\sigma S_t\,dW_t^{\mathbb Q}
$$

$S_t>0$，$\sigma>0$ 為固定年化波動，$W$ 為布朗運動；第一式是實體價格模型，第二式為風險中性測度。$\mu$ 是除息價格漂移，$q$ 是連續收益率，兩式不能當同一個預測分布。

## 手算與情境判讀

即使研究者假設股票實體漂移8%，在固定3%資金率、零收益的BSM歐式定價裡，定價漂移仍用3%。這不是預測股票只漲3%，而是與可複製價格相容的權重選擇。

## 使用邊界與檢查

模型另要求固定利率、固定收益與波動、無信用損失及無摩擦。用隱含波動匹配一張報價不會使這些假設全部成真；課程案例保留離散調倉及成本來呈現限制。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/19.svg" target="_blank" rel="noopener"><img src="assets/figures/19.svg" alt="定價與預測使用不同測度；假設與用途先寫清，不把定價漂移當未來預期報酬。" loading="lazy"></a><figcaption>假設與用途先寫清，不把定價漂移當未來預期報酬。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「定價與預測使用不同測度」：沿各支路說出問題與分布。 再回答本單元問題：BSM不用實體漂移是否代表預期報酬不重要？</p></div>

**練習：**BSM不用實體漂移是否代表預期報酬不重要？

<details><summary>展開解析</summary>

它對實際投資與損失預測仍重要；但在指定可複製BSM定價中，不直接用它取代風險中性漂移。

</details>

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
