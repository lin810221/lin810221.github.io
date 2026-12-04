# 模型驗證：界限、恆等式與獨立算法

通過一組預期答案不足以建立可信度。

## 先理解這個問題

驗證分成數學性質、獨立數值基準、邊界與帳目四層。公式輸出看似合理仍可能把單位、符號或到期處理弄錯。應使用無套利平價、單調性、齊次性、有限差分Greeks與會計守恆等能抓實質錯誤的性質，不只測函數回傳型別。

## 定義、單位與條件

$$
\varepsilon_{\mathrm{parity}}=C-P-Se^{-qT}+Ke^{-rT},\quad \varepsilon_{\mathrm{ledger}}=W_i-W_i^{\mathrm{identity}}
$$

兩殘差在各自理想模型及浮點容許誤差下應接近零。容許值需對齊數量尺度，不能用太寬門檻掩蓋單位錯誤；這些恆等式仍不能涵蓋所有模型風險。

## 手算與情境判讀

本課73項測試包含有限差分Delta、Gamma、Vega、Theta、Rho，CRR與BSM交叉、IV回解、ES邊界質量、自籌帳目與未滿足追繳。前端另與Python常態函數產生的數值核對。

## 使用邊界與檢查

獨立驗證要有不同方法或推導，若Python和JavaScript逐字照抄相同錯式，兩者一致仍可能錯。模型核准、程式測試與正式交易授權是不同層次。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/36.svg" target="_blank" rel="noopener"><img src="assets/figures/36.svg" alt="反向配對模擬與獨立誤差單位；正負亂數同對相關；近似區間僅反映抽樣誤差，不反映模型錯誤。" loading="lazy"></a><figcaption>正負亂數同對相關；近似區間僅反映抽樣誤差，不反映模型錯誤。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「反向配對模擬與獨立誤差單位」：辨識4000對和8000獨立樣本的差別。 再回答本單元問題：兩套程式結果一樣是否就證明模型正確？</p></div>

**練習：**兩套程式結果一樣是否就證明模型正確？

<details><summary>展開解析</summary>

不能。可能共用同一個錯誤假設或公式；還要核對獨立數學性質、條件、來源與實際適用性。

</details>

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
