# 多重圖案化、spacer與cut圖案

自對準減少部分位置誤差，但不等於整套圖案不再需要對準。

## 分拆與自對準是不同路線

多次曝光可把密集圖案分解成較疏子圖案，但增加相對overlay與流程。spacer方法先形成mandrel，保形沉積側牆材料，再方向性回蝕、移除核心，用兩側間隔層形成更密圖案。

側牆厚度可影響線寬，核心尺寸影響間距；線端還需cut或block圖案。不能只把重複線畫得更密，就說任意邏輯圖案都完成。

## 誤差如何傳遞

$$
\delta W_{final}\approx\delta t_{spacer}+\delta W_{transfer}.
$$

這只是把主要一階貢獻分開，不代表兩項永遠獨立或符號固定。若側牆厚度偏大、轉移又擴線，最終CD可能累積偏差；若有相關補償也需證據，不能假設自動抵消。

更多步驟同時增加材料、清洗、缺陷與熱歷史。評估先進曝光能否取代部分多重圖案化，要比較完整流程和產品需求，不能只數曝光次數。

讀圖時依序圈出核心、側牆、被移除區與cut用途，尤其檢查最後圖案是否連成不應連接的線。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/26.svg" target="_blank" rel="noopener" aria-label="放大多重圖案化與自對準間距"><img src="assets/figures/26.svg" alt="核心線兩側沉積間隔層並各向異性回蝕，移除核心後留下較密的側牆圖案。" loading="lazy"></a><figcaption>自對準改善部分相對位置，但不能消除所有CD、切線與邊緣誤差。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「多重圖案化、spacer與cut圖案」：逐步指出mandrel、間隔層與被移除材料，解釋間距減半仍需cut圖案。再檢查：SADP形成兩倍密度線，就代表所有線端與接點都自動完成嗎？</p></div>

**練習：**SADP形成兩倍密度線，就代表所有線端與接點都自動完成嗎？

<details><summary>展開解析</summary>

不代表。cut、block、接點、轉移及overlay仍需要另外設計和驗證。

</details>

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www2.eecs.berkeley.edu/Courses/EE143/)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
