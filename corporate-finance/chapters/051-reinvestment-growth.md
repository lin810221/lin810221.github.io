# ROIC、再投資與成長

高成長需要資本及足夠的新投資報酬。

## 資本報酬的口徑

以期初營運投入資本 $IC_{t-1}>0$為分母，定義本課案例口徑：

$$ROIC_t=\frac{NOPAT_t}{IC_{t-1}}.$$

NOPAT120、期初資本1000，為12%。其他分析可用平均資本，須明示差異；分母為零或負時，普通ROIC百分比通常不具同樣意義。
## 成長與再投資

在穩態、報酬與時點相容的成長模型，若新增資本前瞻報酬為 $ROIC_{\mathrm{new}}>0$、再投資率為 $b$，則：

$$g=b\,ROIC_{\mathrm{new}}.$$

再投資40%、新增資本報酬15%，支持6%成長。歷史平均ROIC不是自動等於新投資報酬；一次性改善、收購或資本定義變動也可能打破簡化關係。
## 創造與破壞價值

成長只有在新增投資報酬足以補償相關資金成本時才有利。即使收入和NOPAT上升，若投入資本過多仍可能毀損價值。終值中的成長也需要維持相應再投資，不能只提高成長率而固定自由現金流。
## 實作任務

把營運資金和淨固定資產組成投入資本，逐年核對增加額與再投資。對研發及其他無形投入要檢查會計費用化是否影響比較；重分類時現金流和資本需一起調整，不能只加回費用來美化報酬率。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/39.svg" target="_blank" rel="noopener" aria-label="放大成長、再投資與資本報酬"><img src="assets/figures/39.svg" alt="成長、再投資與資本報酬。歷史ROIC不自動等於新增ROIC；三表平衡不證明融資可得。" loading="lazy"></a><figcaption>歷史ROIC不自動等於新增ROIC；三表平衡不證明融資可得。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「成長、再投資與資本報酬」：比較同再投資40%下的6%與3.2%成長。再回答本單元問題：再投資率40%、前瞻新增ROIC15%，簡化可持續成長率？</p></div>

**練習：**再投資率40%、前瞻新增ROIC15%，簡化可持續成長率？

<details><summary>展開解析</summary>

6%；不能僅以歷史ROIC斷言未來一定達成。

</details>

## 來源與使用邊界

[NYU Damodaran：Growth Determinants](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/invfables/growthdeterminants.htm)。成長連結再投資及前瞻報酬，歷史ROIC不自動等於新增資本報酬。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
