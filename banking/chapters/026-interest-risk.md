# 利率風險：淨利息與經濟價值

重新定價速度與期限曲率是不同視角。

## 先理解這個問題

升息可能提高新貸款收益，也可能提高存款成本並降低既有固定收益資產的市場價值。短期淨利息收入和長期經濟價值因此可能往不同方向變化。分析要指定觀察期間、重新定價、存款行為與會計分類，不能只說升息對銀行好或不好。

## 定義、單位與條件

$$
\Delta E_{\mathrm{economic}}\approx-(D_AA-D_LL)\Delta r
$$

$A,L$ 為同一時點市場價值，$D_A,D_L$ 是對同一連續利率平移的一階期間，$\Delta r$ 為小數變動。此近似固定現金流，未含存款選擇、提前還款、曲線扭轉與凸性。

## 手算與情境判讀

資產100、負債90、資產期間5、負債期間1，連續率平移升1個百分點，一階經濟權益變動約負4.1。這不是說當期會計淨利必定立刻減4.1。

## 使用邊界與檢查

固定收益課深入duration及曲線，本課用它辨識銀行結構。BankBench壓力損失是明示信用核銷與急售，沒有把這個市場價值近似靜默混成正式帳面評價。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/20.svg" target="_blank" rel="noopener"><img src="assets/figures/20.svg" alt="利率升高對經濟權益的一階影響；資產100期間5、負債90期間1；固定現金流，無凸性與行為選擇。" loading="lazy"></a><figcaption>資產100期間5、負債90期間1；固定現金流，無凸性與行為選擇。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「利率升高對經濟權益的一階影響」：說出為何不是當期會計淨利。 再回答本單元問題：升息使淨利息增加，能推論經濟價值也增加嗎？</p></div>

**練習：**升息使淨利息增加，能推論經濟價值也增加嗎？

<details><summary>展開解析</summary>

不能。短期重定價收益與長期固定現金折現不同，資產負債期限錯配仍可能降低經濟價值。

</details>

## 來源與適用範圍

[Federal Reserve：SVB Review, Key Takeaways](https://www.federalreserve.gov/publications/2023-April-SVB-Key-Takeaways.htm)。2023官方事後檢討，區分管理、存款集中、利率與監督；不用本課合成案例重現或歸因實際銀行。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
