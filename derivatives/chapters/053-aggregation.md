# 組合聚合、共變異與完整重估

逐腿風險不能隨便相加當組合風險。

## 先理解這個問題

方向相反的部位可能抵銷一階因子風險，但非線性、基差與相關改變仍會留下損失。線性近似可由因子共變異聚合，對含選擇權部位則應在同一組聯合情境下逐腿重估再相加。分別挑各腿最好情境會創造不存在的組合。

## 定義、單位與條件

$$
\sigma_{\Pi}^2=\mathbf a^\top\Sigma\mathbf a,\quad L^{(s)}=-\sum_j[V_j(\mathbf x^{(s)})-V_j(\mathbf x^{(0)})]
$$

$\mathbf a$ 為相容單位的一階因子曝險，$\Sigma$ 為同期間正半定共變異矩陣；第二式為忽略期間現金的瞬時聯合重估損失。$s$ 是同一情境索引，不可逐腿任意更換。

## 手算與情境判讀

兩個相同單位曝險各10、因子標準差1、相關0時，組合標準差約14.1421；相關升到1時變20。估計出的分散效果依相關與單位成立，不是永遠存在的免費緩衝。

## 使用邊界與檢查

共變異矩陣不合法會產生負變異等不合理結果。選擇權還應同時改變標的、波動與時間，將完整重估和Taylor近似差列出，不能把零Delta當成零風險。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/40.svg" target="_blank" rel="noopener"><img src="assets/figures/40.svg" alt="相關性改變分散效果；兩曝險各10、因子標準差各1；不包含選擇權曲率。" loading="lazy"></a><figcaption>兩曝險各10、因子標準差各1；不包含選擇權曲率。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「相關性改變分散效果」：比較相關0與1，並保持相同單位。 再回答本單元問題：可以把兩腿各自的VaR直接相加宣稱組合VaR嗎？</p></div>

**練習：**可以把兩腿各自的VaR直接相加宣稱組合VaR嗎？

<details><summary>展開解析</summary>

一般不能。VaR不是線性可加量，需要相同聯合情境與相關假設；相加最多是另一種保守或限制口徑，必須明示。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py stress`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[BIS：Basel Framework, Market Risk](https://www.bis.org/committees/bcbs/basel-framework/standard/mar)。2026-12-04核對官方框架入口；監理ES包含流動性期間、壓力校準與核准條件，簡化教學ES不能宣稱監理合規，各地實施時間另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
