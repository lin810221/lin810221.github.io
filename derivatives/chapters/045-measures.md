# 實體機率與風險中性機率的分工

用定價分布估未來實際損失，可能回答錯問題。

## 先理解這個問題

估值問今天公平價值，風險預測問指定期間內實際可能發生什麼。前者常使用風險中性測度與市場校準，後者需要實體情境、歷史或其他可辯護預測。壓力情境則可以不附機率；不能把四條故事路徑當成各25%的經驗分布。

## 定義、單位與條件

$$
V_t=\mathbb E_t^{\mathbb Q}[D_{t,T}g(S_T)],\qquad L_h=V_t-V_{t+h}^{\mathrm{revalued}}
$$

$\mathbb Q$ 為定價測度，$D$ 為相容折現因子；$L_h$ 定義多頭在風險期間 $h>0$ 的損失，若需預測分位數，其情境機率另由實體模型決定。期間現金流還須另列。

## 手算與情境判讀

一個BSM模擬可用資金率3%生成風險中性終價來估買權；但要預測持有股票一年實際損失，不能因程式已有3%漂移就直接沿用。HedgeBench不賦予合成路徑真實機率。

## 使用邊界與檢查

市場校準參數可以支援估值，卻不自動是無偏的實際預測。每張風險報告需寫清測度、期間、現金處理、情境來源與是否有機率，避免看似相同的數字被錯用。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/34.svg" target="_blank" rel="noopener"><img src="assets/figures/34.svg" alt="實體、定價與壓力三種問題；不同用途不能因共用隨機數或模型名稱就混在一起。" loading="lazy"></a><figcaption>不同用途不能因共用隨機數或模型名稱就混在一起。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「實體、定價與壓力三種問題」：給每一欄配一個可以回答的問題。 再回答本單元問題：四條合成路徑可以用來宣稱策略勝率75%嗎？</p></div>

**練習：**四條合成路徑可以用來宣稱策略勝率75%嗎？

<details><summary>展開解析</summary>

不可以。它們是刻意設計的情境，沒有從具有代表性的實體分布抽樣，也沒有經驗機率。

</details>

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
